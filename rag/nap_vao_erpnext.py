"""Nạp kho đoạn (rag/du_lieu/kho_doan.json) và tài liệu vào DocType của ERPNext qua REST.

Chạy lại được, không nhân đôi:
- `Tai Lieu Xuong`: một bản ghi cho mỗi dòng danh mục có file; đã có thì chỉ cập nhật siêu dữ liệu, không tải tệp lại.
- `Doan Tai Lieu`: mã đoạn (`ma_doan`) là tên bản ghi; nội dung không đổi (dấu vân tay) thì bỏ qua; đoạn không còn
  trong kho thì xóa. Chỉ đụng tới đoạn của các tài liệu có trong danh mục.

Cần: site đã `bench migrate` (có DocType), kho đoạn đã nạp bằng `python -m rag_core.nap`.
Tài khoản: Administrator, mật khẩu lấy từ ERP_ADMIN_PASSWORD hoặc ADMIN_PASSWORD trong dev/.env (không in ra).

    python -X utf8 nap_vao_erpnext.py [--chi-kiem]
"""

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rag_core import cau_hinh  # noqa: E402
from rag_core.nap import doc_danh_muc  # noqa: E402

GOC = cau_hinh.GOC_DU_AN


def doc_env_dev() -> dict:
    d = {}
    file_env = GOC / "dev" / ".env"
    if file_env.exists():
        for dong in file_env.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\s*([A-Z_]+)=(.*)", dong)
            if m:
                d[m[1]] = m[2].strip()
    return d


class ERPNext:
    def __init__(self):
        env = doc_env_dev()
        self.goc = os.getenv("ERP_URL", f"http://127.0.0.1:{env.get('WEB_PORT', '8100')}")
        self.s = requests.Session()
        self.s.headers["Host"] = f"{env.get('SITE_NAME', 'ckklt.localhost')}:{env.get('WEB_PORT', '8100')}"
        mat_khau = os.getenv("ERP_ADMIN_PASSWORD") or env.get("ADMIN_PASSWORD")
        if not mat_khau:
            sys.exit("Thiếu mật khẩu Administrator (ERP_ADMIN_PASSWORD hoặc ADMIN_PASSWORD trong dev/.env)")
        r = self.s.post(f"{self.goc}/api/method/login", data={"usr": "Administrator", "pwd": mat_khau}, timeout=60)
        r.raise_for_status()

    def lay(self, doctype, **tham_so):
        r = self.s.get(f"{self.goc}/api/resource/{doctype}", params=tham_so, timeout=120)
        r.raise_for_status()
        return r.json()["data"]

    def lay_mot(self, doctype, ten):
        r = self.s.get(f"{self.goc}/api/resource/{doctype}/{requests.utils.quote(ten, safe='')}", timeout=120)
        return r.json()["data"] if r.status_code == 200 else None

    def tao(self, doctype, d):
        r = self.s.post(f"{self.goc}/api/resource/{doctype}", json=d, timeout=300)
        if r.status_code >= 400:
            sys.exit(f"Tạo {doctype} lỗi {r.status_code}: {r.text[:300]}")

    def sua(self, doctype, ten, d):
        r = self.s.put(f"{self.goc}/api/resource/{doctype}/{requests.utils.quote(ten, safe='')}", json=d, timeout=300)
        if r.status_code >= 400:
            sys.exit(f"Sửa {doctype} lỗi {r.status_code}: {r.text[:300]}")

    def xoa(self, doctype, ten):
        self.s.delete(f"{self.goc}/api/resource/{doctype}/{requests.utils.quote(ten, safe='')}", timeout=120).raise_for_status()

    def tai_tep_len(self, duong_dan: Path) -> str:
        with open(duong_dan, "rb") as f:
            r = self.s.post(
                f"{self.goc}/api/method/upload_file",
                files={"file": (duong_dan.name, f)},
                data={"is_private": 1, "folder": "Home/Attachments"},
                timeout=600,
            )
        r.raise_for_status()
        return r.json()["message"]["file_url"]


def dau_van_tay(d: dict) -> str:
    chuoi = json.dumps([d["tai_lieu"], d["trang"], d["khau"], d["vai_tro_duoc_xem"], d["van_ban"], d.get("khoa_cache")], ensure_ascii=False)
    return hashlib.sha1(chuoi.encode("utf-8")).hexdigest()


def nap(chi_kiem: bool) -> None:
    kho = json.loads(cau_hinh.FILE_KHO_DOAN.read_text(encoding="utf-8")) if cau_hinh.FILE_KHO_DOAN.exists() else []
    if not kho:
        sys.exit("Chưa có kho đoạn: chạy trước `python -X utf8 -m rag_core.nap`")
    erp = ERPNext()

    tieu_de_theo_file = {}
    for r in doc_danh_muc():
        duong_dan = cau_hinh.tim_file(r["ten_file"].strip())
        if not duong_dan:
            print(f"[BỎ QUA] chưa có file: {r['ten_file']}")
            continue
        tieu_de = r["tieu_de"].strip()
        tieu_de_theo_file[r["ten_file"].strip()] = tieu_de
        thong_tin = {
            "tieu_de": tieu_de, "ten_file": r["ten_file"].strip(), "loai": r["loai"].strip(), "khau": r["khau"].strip(),
            "vai_tro_duoc_xem": r["vai_tro_duoc_xem"].strip() or "Tat ca", "so_hieu": r["so_hieu"].strip(),
            "ngay_ban_hanh": r["ngay_ban_hanh"].strip(), "ngon_ngu": r["ngon_ngu"].strip(),
            "trong_repo": 1 if r["trong_repo"].strip() == "co" else 0, "nguon": r["nguon"].strip(), "ghi_chu": r.get("ghi_chu", "").strip(),
        }
        hien_co = erp.lay_mot("Tai Lieu Xuong", tieu_de)
        if chi_kiem:
            print(f"[KIỂM] Tai Lieu Xuong {'đã có' if hien_co else 'sẽ tạo'}: {tieu_de[:60]}")
            continue
        if hien_co:
            erp.sua("Tai Lieu Xuong", tieu_de, {k: v for k, v in thong_tin.items() if k != "tieu_de"})
            print(f"[CẬP NHẬT] {r['ten_file']}")
        else:
            thong_tin["tep_tai_lieu"] = erp.tai_tep_len(duong_dan)
            erp.tao("Tai Lieu Xuong", thong_tin)
            print(f"[TẠO] {r['ten_file']}")

    hien_co = {d["name"]: d.get("dau_van_tay") for d in erp.lay("Doan Tai Lieu", fields='["name","dau_van_tay"]', limit_page_length=0)} if not chi_kiem else {}
    ma_moi = set()
    tao = sua = giu = 0
    for d in kho:
        ten_tai_lieu = tieu_de_theo_file.get(d["tai_lieu"])
        if not ten_tai_lieu:
            continue
        ma_moi.add(d["id"])
        van_tay = dau_van_tay(d)
        if chi_kiem:
            continue
        ban_ghi = {
            "ma_doan": d["id"], "tai_lieu": ten_tai_lieu, "trang": d["trang"], "khau": d["khau"],
            "vai_tro_duoc_xem": ";".join(d["vai_tro_duoc_xem"]), "van_ban": d["van_ban"],
            "vector_json": json.dumps([round(x, 6) for x in d["vector"]]), "dau_van_tay": van_tay,
        }
        if d["id"] not in hien_co:
            erp.tao("Doan Tai Lieu", ban_ghi)
            tao += 1
        elif hien_co[d["id"]] != van_tay:
            erp.sua("Doan Tai Lieu", d["id"], ban_ghi)
            sua += 1
        else:
            giu += 1
    xoa = 0
    if not chi_kiem:
        cac_tai_lieu = set(tieu_de_theo_file.values())
        for ten, _ in hien_co.items():
            if ten not in ma_moi:
                doan = erp.lay_mot("Doan Tai Lieu", ten)
                if doan and doan["tai_lieu"] in cac_tai_lieu:
                    erp.xoa("Doan Tai Lieu", ten)
                    xoa += 1
    print(f"Đoạn: tạo {tao}, sửa {sua}, giữ nguyên {giu}, xóa {xoa}; kho có {len(ma_moi)} đoạn thuộc tài liệu trong danh mục.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--chi-kiem", action="store_true", help="chỉ in việc sẽ làm, không ghi")
    nap(ap.parse_args().chi_kiem)

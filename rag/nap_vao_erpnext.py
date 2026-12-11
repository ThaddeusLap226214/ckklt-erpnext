"""Đồng bộ danh mục tài liệu (danh_muc_tai_lieu.csv) lên DocType `Tai Lieu Xuong` của ERPNext qua REST.

Từ 10/12/2026 việc NẠP (trích chữ, chia đoạn, embedding, ghi `Doan Tai Lieu`) do ERPNext tự làm trong job nền khi
`Tai Lieu Xuong` được lưu: DocType là nguồn chuẩn duy nhất, không còn đọc / ghi rag/du_lieu/kho_doan.json.
Lệnh này chỉ đưa danh mục lên; chạy lại an toàn, không nhân đôi:
- chưa có bản ghi → tải tệp lên (private) và tạo; đã có → cập nhật siêu dữ liệu, `trang_nap`, `doan_nap`;
- tệp trong repo / thư mục ngoài repo khác bản trên site (so băm md5) → tải tệp mới lên; ERPNext tự nạp lại.
ERPNext chỉ nạp lại khi trường liên quan đổi, nên chạy lần 2 không tốn lần gọi Gemini nào.

Tài khoản: Administrator, mật khẩu lấy từ ERP_ADMIN_PASSWORD hoặc ADMIN_PASSWORD trong dev/.env (không in ra).

    python -X utf8 nap_vao_erpnext.py [--chi-kiem] [--cho]     (--cho: đợi job nạp xong rồi in trạng thái)
"""

import argparse
import hashlib
import json
import os
import re
import sys
import time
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


def _chuan(x) -> str:
    return "" if x in (None, 0) else str(x)


def md5(duong_dan: Path) -> str:
    return hashlib.md5(duong_dan.read_bytes()).hexdigest()


def trang_thai_nap(erp: ERPNext) -> list:
    return erp.lay("Tai Lieu Xuong", fields='["name","ten_file","trang_thai_nap","so_doan","thong_bao_nap"]', limit_page_length=0)


def cho_nap_xong(erp: ERPNext, toi_da_giay: int = 3600) -> None:
    han = time.time() + toi_da_giay
    while time.time() < han:
        ds = trang_thai_nap(erp)
        dang = [d for d in ds if d["trang_thai_nap"] == "Đang nạp"]
        print(f"  đang nạp: {len(dang)}", flush=True)
        if not dang:
            break
        time.sleep(15)
    for d in trang_thai_nap(erp):
        print(f"[{d['trang_thai_nap']}] {d['ten_file']}: {d['so_doan'] or 0} đoạn {d['thong_bao_nap'] or ''}"[:200])


def dong_bo(chi_kiem: bool, cho: bool) -> None:
    erp = ERPNext()
    for r in doc_danh_muc():
        ten_file = r["ten_file"].strip()
        duong_dan = cau_hinh.tim_file(ten_file)
        if not duong_dan:
            print(f"[BỎ QUA] chưa có file: {ten_file}")
            continue
        tieu_de = r["tieu_de"].strip()
        thong_tin = {
            "ten_file": ten_file, "loai": r["loai"].strip(), "khau": r["khau"].strip(),
            "vai_tro_duoc_xem": r["vai_tro_duoc_xem"].strip() or "Tat ca", "so_hieu": r["so_hieu"].strip(),
            "ngay_ban_hanh": r["ngay_ban_hanh"].strip(), "ngon_ngu": r["ngon_ngu"].strip(),
            "trong_repo": 1 if r["trong_repo"].strip() == "co" else 0, "nguon": r["nguon"].strip(),
            "ghi_chu": r.get("ghi_chu", "").strip(), "trang_nap": (r.get("trang_nap") or "").strip(),
            "doan_nap": (r.get("doan_nap") or "").strip(),
        }
        hien_co = erp.lay_mot("Tai Lieu Xuong", tieu_de)
        if hien_co:
            f = erp.lay("File", filters=json.dumps([["file_url", "=", hien_co.get("tep_tai_lieu")]]), fields='["content_hash"]')
            if not f or f[0].get("content_hash") != md5(duong_dan):
                if chi_kiem:
                    print(f"[KIỂM] tệp khác bản trên site: {ten_file}")
                else:
                    thong_tin["tep_tai_lieu"] = erp.tai_tep_len(duong_dan)
            doi = {k: v for k, v in thong_tin.items() if k == "tep_tai_lieu" or _chuan(hien_co.get(k)) != _chuan(v)}
            if chi_kiem:
                print(f"[KIỂM] {ten_file}: sẽ sửa {sorted(doi)}" if doi else f"[KIỂM] {ten_file}: giữ nguyên")
                continue
            if doi:
                erp.sua("Tai Lieu Xuong", tieu_de, doi)
                print(f"[CẬP NHẬT] {ten_file}: {sorted(doi)}")
            else:
                print(f"[GIỮ] {ten_file}")
        else:
            if chi_kiem:
                print(f"[KIỂM] sẽ tạo: {ten_file}")
                continue
            thong_tin["tieu_de"] = tieu_de
            thong_tin["tep_tai_lieu"] = erp.tai_tep_len(duong_dan)
            erp.tao("Tai Lieu Xuong", thong_tin)
            print(f"[TẠO] {ten_file}")
    if not chi_kiem:
        # bản ghi có sẵn mà chưa từng nạp (hoặc nạp lỗi, vd. hết hạn mức ngày) thì yêu cầu nạp: nút "Nạp lại" qua REST
        for d in trang_thai_nap(erp):
            co_chu = (d["ten_file"] or "").lower().endswith((".pdf", ".docx"))
            if co_chu and d["trang_thai_nap"] in ("Chưa nạp", "Lỗi"):
                erp.s.post(f"{erp.goc}/api/method/ckklt.rag_nap.nap_lai", json={"tai_lieu": d["name"]}, timeout=60).raise_for_status()
                print(f"[YÊU CẦU NẠP] {d['ten_file']} (đang {d['trang_thai_nap']})")
    if cho and not chi_kiem:
        cho_nap_xong(erp)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--chi-kiem", action="store_true", help="chỉ in việc sẽ làm, không ghi")
    ap.add_argument("--cho", action="store_true", help="đợi job nạp trong ERPNext xong rồi in trạng thái")
    a = ap.parse_args()
    dong_bo(a.chi_kiem, a.cho)

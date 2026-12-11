"""Bước 6: Nạp tài liệu từ danh mục, tạo embedding và lưu kho đoạn ra JSON.

Chạy lại được toàn bộ: đoạn nào đã có vector (cùng văn bản, cùng model, cùng số chiều) thì lấy từ kho cũ,
không gọi API lại — nên bị giới hạn 429 giữa chừng thì chạy lại là tiếp tục được.

    python -m rag_core.nap              nạp đầy đủ (cần GEMINI_API_KEY)
    python -m rag_core.nap --chi-doc    chỉ đọc + chia đoạn, in thống kê, không gọi API
"""

import argparse
import csv
import hashlib
import json
import time
from pathlib import Path
from typing import Dict, List

from rag_core import cau_hinh, gemini
from rag_core.chia_doan import chia_doan_van_ban
from rag_core.trich import trich_tai_lieu

DINH_DANG_DOC_DUOC = {".pdf", ".docx"}


def van_ban_de_embedding(doan: Dict) -> str:
    """Văn bản đem embedding = tiêu đề tài liệu + trang + nội dung (đoạn không bị mất ngữ cảnh)."""
    if doan["tai_lieu"].lower().endswith(".docx"):
        dau = doan["tieu_de"]
    else:
        dau = f"{doan['tieu_de']} (trang {doan['trang']})"
    return f"{dau}\n{doan['van_ban']}"


def _khoa_cache(van_ban: str) -> str:
    chuoi = f"{cau_hinh.MODEL_EMBEDDING}|{cau_hinh.SO_CHIEU_VECTOR}|{van_ban}"
    return hashlib.sha1(chuoi.encode("utf-8")).hexdigest()


def doc_danh_muc() -> List[Dict]:
    if not cau_hinh.FILE_DANH_MUC.exists():
        raise FileNotFoundError(f"Không tìm thấy {cau_hinh.FILE_DANH_MUC}")
    with open(cau_hinh.FILE_DANH_MUC, mode="r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def tach_vai_tro(chuoi: str) -> List[str]:
    return [v.strip() for v in chuoi.split(";") if v.strip()]


def tach_trang_nap(chuoi: str) -> set:
    """"16-18,23" -> {16, 17, 18, 23}; rỗng = nạp mọi trang."""
    ket_qua = set()
    for phan in (chuoi or "").split(","):
        phan = phan.strip()
        if not phan:
            continue
        if "-" in phan:
            a, b = phan.split("-", 1)
            ket_qua.update(range(int(a), int(b) + 1))
        else:
            ket_qua.add(int(phan))
    return ket_qua


def doan_tu_tep(duong_dan: Path, ten_file: str, khau: str, vai_tro: List[str], tieu_de: str,
                trang_nap: str = "", doan_nap: str = "") -> List[Dict]:
    """Trích chữ, chọn trang / đoạn, chia đoạn cho MỘT tệp. Dùng chung cho nạp dòng lệnh và job nạp trong ERPNext."""
    cac_trang, trang_rong = trich_tai_lieu(duong_dan)
    if trang_rong:
        print(f"[CẢNH BÁO] {ten_file} có trang rỗng: {trang_rong}")
    chon_trang = tach_trang_nap(trang_nap)
    if chon_trang:
        cac_trang = [(n, vb) for n, vb in cac_trang if n in chon_trang]
        print(f"[CHỌN TRANG] {ten_file}: chỉ nạp trang {trang_nap} ({len(cac_trang)} trang có chữ)")
    doan_file = chia_doan_van_ban(cac_trang=cac_trang, ten_file=ten_file, khau=khau, vai_tro_duoc_xem=vai_tro, tieu_de=tieu_de)
    chon_doan = tach_trang_nap(doan_nap)
    if chon_doan:
        # tệp không có số trang (docx): chọn theo số thứ tự đoạn, là số cuối của mã đoạn
        doan_file = [d for d in doan_file if int(d["id"].rsplit("_", 1)[1]) in chon_doan]
    return doan_file


def gan_khoa_cache(cac_doan: List[Dict]) -> List[str]:
    """Gán `khoa_cache` (băm văn bản đem embedding + model + số chiều) cho từng đoạn; trả về danh sách văn bản đem embedding."""
    van_ban_nhung = [van_ban_de_embedding(d) for d in cac_doan]
    for d, vb in zip(cac_doan, van_ban_nhung):
        d["khoa_cache"] = _khoa_cache(vb)
    return van_ban_nhung


def tao_vector_con_thieu(can_tao: Dict[str, str], khoa: str, luu, so_lan_thu: int = 1, nghi_giua_lan: float = 0) -> Dict[str, List[float]]:
    """Tạo embedding cho {khoa_cache: văn bản}, theo lô; mỗi lô xong gọi luu({khoa_cache: vector}) NGAY.

    Lỗi giữa chừng (429, mạng) thì các lô trước đã được lưu; thử lại chỉ gọi phần chưa có. Hết hạn mức ngày thì không thử lại.
    """
    da_co: Dict[str, List[float]] = {}
    for lan in range(max(1, so_lan_thu)):
        con = [k for k in can_tao if k not in da_co]
        if not con:
            break

        def khi_xong_lo(vi_tri: int, vectors: List[List[float]], con=con) -> None:
            moi = dict(zip(con[vi_tri : vi_tri + len(vectors)], vectors))
            luu(moi)
            da_co.update(moi)

        try:
            gemini.tao_embedding([can_tao[k] for k in con], khoa=khoa, loai="RETRIEVAL_DOCUMENT", khi_xong_lo=khi_xong_lo)
            break
        except gemini.LoiGemini as e:
            if lan == so_lan_thu - 1 or "hết hạn mức" in str(e):
                raise
            time.sleep(nghi_giua_lan)
    return da_co


def doc_va_chia_doan() -> List[Dict]:
    tat_ca_doan: List[Dict] = []
    for row in doc_danh_muc():
        ten_file = row["ten_file"].strip()
        duong_dan = cau_hinh.tim_file(ten_file)
        if not duong_dan:
            print(f"[BỎ QUA] Không tìm thấy file: {ten_file} (trong_repo={row.get('trong_repo', '?')})")
            continue
        if duong_dan.suffix.lower() not in DINH_DANG_DOC_DUOC:
            print(f"[BỎ QUA] {ten_file}: định dạng {duong_dan.suffix} không trích chữ được — {row.get('ghi_chu', '')[:100]}")
            continue
        doan_file = doan_tu_tep(
            duong_dan, ten_file, row["khau"].strip(), tach_vai_tro(row["vai_tro_duoc_xem"]), row["tieu_de"].strip(),
            row.get("trang_nap") or "", row.get("doan_nap") or "",
        )
        tat_ca_doan.extend(doan_file)
        print(f"[ĐÃ ĐỌC] {ten_file}: {len(doan_file)} đoạn")
    return tat_ca_doan


def nap_tat_ca(chi_doc: bool = False) -> None:
    tat_ca_doan = doc_va_chia_doan()
    if not tat_ca_doan:
        print("Không có đoạn văn bản nào để nạp.")
        return
    if chi_doc:
        tu = [len(d["van_ban"].split()) for d in tat_ca_doan]
        print(f"Tổng {len(tat_ca_doan)} đoạn, trung bình {sum(tu) / len(tu):.0f} từ/đoạn (chưa gọi API).")
        return

    file_cache = cau_hinh.FILE_KHO_DOAN.parent / "cache_vector.json"
    cu: Dict[str, List[float]] = {}
    if file_cache.exists():
        cu.update(json.loads(file_cache.read_text(encoding="utf-8")))
    if cau_hinh.FILE_KHO_DOAN.exists():
        for d in json.loads(cau_hinh.FILE_KHO_DOAN.read_text(encoding="utf-8")):
            if d.get("khoa_cache"):
                cu[d["khoa_cache"]] = d["vector"]

    van_ban_nhung = gan_khoa_cache(tat_ca_doan)
    can_tao = [i for i, d in enumerate(tat_ca_doan) if d["khoa_cache"] not in cu]
    print(f"{len(tat_ca_doan)} đoạn: {len(tat_ca_doan) - len(can_tao)} dùng lại vector cũ, {len(can_tao)} cần tạo mới.")

    if can_tao:
        khoa = gemini.lay_khoa()
        cau_hinh.FILE_KHO_DOAN.parent.mkdir(parents=True, exist_ok=True)
        # lưu cache sau mỗi lô embedding (20 đoạn): bị 429 / lỗi mạng giữa chừng thì chạy lại là tiếp tục từ chỗ dừng
        def luu(moi: Dict[str, List[float]]) -> None:
            cu.update(moi)
            file_cache.write_text(json.dumps(cu), encoding="utf-8")
            print(f"  đã lưu {len(moi)} vector (429: {gemini.so_lan_429} lần)", flush=True)

        tao_vector_con_thieu({tat_ca_doan[i]["khoa_cache"]: van_ban_nhung[i] for i in can_tao}, khoa, luu)
    for d in tat_ca_doan:
        d["vector"] = cu[d["khoa_cache"]]

    cau_hinh.FILE_KHO_DOAN.parent.mkdir(parents=True, exist_ok=True)
    with open(cau_hinh.FILE_KHO_DOAN, mode="w", encoding="utf-8") as f:
        json.dump(tat_ca_doan, f, ensure_ascii=False)
    print(f"Hoàn tất! Đã lưu {len(tat_ca_doan)} đoạn vào {cau_hinh.FILE_KHO_DOAN} (429: {gemini.so_lan_429} lần)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Nạp tài liệu xưởng vào kho đoạn")
    ap.add_argument("--chi-doc", action="store_true", help="chỉ đọc và chia đoạn, không gọi API")
    nap_tat_ca(chi_doc=ap.parse_args().chi_doc)

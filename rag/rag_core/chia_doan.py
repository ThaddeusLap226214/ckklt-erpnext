"""Bước 5: Chia văn bản theo trang thành các đoạn có chồng lấn, không cắt giữa câu.

Bổ sung 10/12/2026: (1) không tách "2.3.8." ra khỏi câu của nó; (2) tài liệu DOCX (SOP) chia theo mục
"1. Mục đích … 10. Tài liệu tham chiếu" thay vì một đoạn cả tài liệu; (3) mỗi đoạn có `tieu_de` để
ghép vào văn bản đem embedding (nap.py), giúp đoạn QCVN / SOP khỏi bị "mất ngữ cảnh".
"""

import re
from typing import Dict, List, Tuple

from rag_core import cau_hinh

SO_TU_TOI_DA_MOT_CAU = 250
MAU_SO_MUC = re.compile(r"^\d+(\.\d+)*\.$")
MAU_TIEU_DE_MUC = re.compile(r"^(\d{1,2})\.\s+([^.]{3,70})$")


def tach_cau(van_ban: str) -> List[str]:
    """Tách văn bản thành danh sách câu hoàn chỉnh (số điều khoản như 2.3.8. đi cùng câu sau nó)."""
    van_ban_sach = re.sub(r"\s+", " ", van_ban).strip()
    if not van_ban_sach:
        return []
    manh = [c.strip() for c in re.split(r"(?<=[.!?])\s+", van_ban_sach) if c.strip()]
    cac_cau: List[str] = []
    cho_ghep = ""
    for m in manh:
        if MAU_SO_MUC.match(m):
            cho_ghep = (cho_ghep + " " + m).strip()
            continue
        cac_cau.append((cho_ghep + " " + m).strip())
        cho_ghep = ""
    if cho_ghep:
        cac_cau.append(cho_ghep)
    # câu quá dài (văn bản pháp quy liệt kê bằng dấu chấm phẩy, bảng không có dấu chấm): cắt theo số từ
    ket_qua: List[str] = []
    for cau in cac_cau:
        tu = cau.split()
        if len(tu) <= SO_TU_TOI_DA_MOT_CAU:
            ket_qua.append(cau)
        else:
            ket_qua.extend(" ".join(tu[i:i + 150]) for i in range(0, len(tu), 150))
    return ket_qua


def _doan(ten_file: str, tieu_de: str, so_trang: int, thu_tu: int, noi_dung: str, vai_tro, khau) -> Dict:
    return {
        "id": f"{ten_file}_p{so_trang}_{thu_tu}",
        "tai_lieu": ten_file,
        "tieu_de": tieu_de,
        "trang": so_trang,
        "van_ban": noi_dung,
        "vai_tro_duoc_xem": vai_tro,
        "khau": khau,
    }


def _chia_theo_cau(
    cac_trang: List[Tuple[int, str]], ten_file, tieu_de, khau, vai_tro, so_tu_toi_da, so_tu_chong_lan
) -> List[Dict]:
    ket_qua: List[Dict] = []
    dem = 0
    for so_trang, noi_dung in cac_trang:
        cac_cau = tach_cau(noi_dung)
        if not cac_cau:
            continue
        doan_hien_tai: List[str] = []
        so_tu_hien_tai = 0
        for cau in cac_cau:
            tu_cua_cau = len(cau.split())
            if doan_hien_tai and so_tu_hien_tai + tu_cua_cau > so_tu_toi_da:
                dem += 1
                ket_qua.append(_doan(ten_file, tieu_de, so_trang, dem, " ".join(doan_hien_tai), vai_tro, khau))
                phan_chong_lan: List[str] = []
                tu_chong_lan = 0
                for c_cu in reversed(doan_hien_tai):
                    tu_c = len(c_cu.split())
                    if tu_chong_lan + tu_c > so_tu_chong_lan and phan_chong_lan:
                        break
                    phan_chong_lan.insert(0, c_cu)
                    tu_chong_lan += tu_c
                doan_hien_tai = phan_chong_lan
                so_tu_hien_tai = tu_chong_lan
            doan_hien_tai.append(cau)
            so_tu_hien_tai += tu_cua_cau
        if doan_hien_tai:
            dem += 1
            ket_qua.append(_doan(ten_file, tieu_de, so_trang, dem, " ".join(doan_hien_tai), vai_tro, khau))
    return ket_qua


def _chia_theo_muc(
    so_trang: int, noi_dung: str, ten_file, tieu_de, khau, vai_tro, toi_thieu, toi_da
) -> List[Dict] | None:
    """Chia tài liệu có các mục đánh số "N. Tiêu đề" (SOP). Trả None nếu không phải dạng đó."""
    cac_muc: List[Tuple[str, List[str]]] = []
    dau = []
    for dong in noi_dung.split("\n"):
        dong = dong.strip()
        if not dong:
            continue
        m = MAU_TIEU_DE_MUC.match(dong)
        if m and not dong.endswith((".", ",", ";", ":")):
            cac_muc.append((dong, []))
        elif cac_muc:
            cac_muc[-1][1].append(dong)
        else:
            dau.append(dong)
    if len(cac_muc) < 5:
        return None

    nhom: List[List[str]] = []
    hien_tai: List[str] = list(dau)
    for tieu_muc, dong_muc in cac_muc:
        hien_tai.append(tieu_muc)
        hien_tai.extend(dong_muc)
        if len(" ".join(hien_tai).split()) >= toi_thieu:
            nhom.append(hien_tai)
            hien_tai = []
    if hien_tai:
        if nhom:
            nhom[-1].extend(hien_tai)
        else:
            nhom.append(hien_tai)
    ket_qua: List[Dict] = []
    for n in nhom:
        van_ban = "\n".join(n)
        if len(van_ban.split()) > toi_da * 1.5:
            # mục quá dài (vd. mục "Các bước" của SOP nhiều kịch bản, hoặc quy chuẩn): chia tiếp theo câu
            con = _chia_theo_cau([(so_trang, van_ban)], ten_file, tieu_de, khau, vai_tro, toi_da, cau_hinh.SO_TU_CHONG_LAN)
            for d in con:
                d["id"] = f"{ten_file}_p{so_trang}_{len(ket_qua) + 1}"
                ket_qua.append(d)
        else:
            ket_qua.append(_doan(ten_file, tieu_de, so_trang, len(ket_qua) + 1, van_ban, vai_tro, khau))
    return ket_qua


def chia_doan_van_ban(
    cac_trang: List[Tuple[int, str]],
    ten_file: str,
    khau: str,
    vai_tro_duoc_xem: List[str],
    so_tu_toi_da: int | None = None,
    so_tu_chong_lan: int | None = None,
    tieu_de: str = "",
) -> List[Dict]:
    """Chia danh sách (trang, văn_bản) thành các đoạn có chồng lấn và giữ số trang."""
    so_tu_toi_da = so_tu_toi_da or cau_hinh.SO_TU_TOI_DA
    so_tu_chong_lan = so_tu_chong_lan if so_tu_chong_lan is not None else cau_hinh.SO_TU_CHONG_LAN

    if ten_file.lower().endswith(".docx") and len(cac_trang) == 1:
        so_trang, noi_dung = cac_trang[0]
        theo_muc = _chia_theo_muc(
            so_trang, noi_dung, ten_file, tieu_de, khau, vai_tro_duoc_xem,
            cau_hinh.SO_TU_TOI_THIEU_MUC, so_tu_toi_da,
        )
        if theo_muc:
            return theo_muc
    return _chia_theo_cau(cac_trang, ten_file, tieu_de, khau, vai_tro_duoc_xem, so_tu_toi_da, so_tu_chong_lan)

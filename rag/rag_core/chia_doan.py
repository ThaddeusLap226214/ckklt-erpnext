"""Bước 5: Chia văn bản theo trang thành các đoạn có chồng lấn, không cắt giữa câu."""

import re
from typing import Dict, List, Tuple


def tach_cau(van_ban: str) -> List[str]:
    """Tách văn bản thành danh sách câu hoàn chỉnh."""
    van_ban_sach = re.sub(r"\s+", " ", van_ban).strip()
    if not van_ban_sach:
        return []
    # Tách theo dấu kết thúc câu (. ! ?) theo sau bởi khoảng trắng hoặc cuối chuỗi
    cac_cau = re.split(r"(?<=[.!?])\s+", van_ban_sach)
    return [c.strip() for c in cac_cau if c.strip()]


def chia_doan_van_ban(
    cac_trang: List[Tuple[int, str]],
    ten_file: str,
    khau: str,
    vai_tro_duoc_xem: List[str],
    so_tu_toi_da: int = 350,
    so_tu_chong_lan: int = 50,
) -> List[Dict]:
    """Chia danh sách (trang, văn_bản) thành các đoạn có chồng lấn và giữ số trang."""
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
                ket_qua.append(
                    {
                        "id": f"{ten_file}_p{so_trang}_{dem}",
                        "tai_lieu": ten_file,
                        "trang": so_trang,
                        "van_ban": " ".join(doan_hien_tai),
                        "vai_tro_duoc_xem": vai_tro_duoc_xem,
                        "khau": khau,
                    }
                )

                # Giữ lại một số câu cuối làm phần chồng lấn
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
            ket_qua.append(
                {
                    "id": f"{ten_file}_p{so_trang}_{dem}",
                    "tai_lieu": ten_file,
                    "trang": so_trang,
                    "van_ban": " ".join(doan_hien_tai),
                    "vai_tro_duoc_xem": vai_tro_duoc_xem,
                    "khau": khau,
                }
            )

    return ket_qua

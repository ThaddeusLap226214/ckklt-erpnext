"""Bước 10: Chấm điểm bộ 30 câu hỏi kiểm định và xuất báo cáo KET-QUA.md."""

import csv
from pathlib import Path
from typing import Dict, List

from rag_core.hoi import tra_loi

THU_MUC_DANH_GIA = Path(__file__).resolve().parent
FILE_CAU_HOI = THU_MUC_DANH_GIA / "bo_cau_hoi.csv"
FILE_KET_QUA = THU_MUC_DANH_GIA / "KET-QUA.md"


def cham_bo_cau_hoi() -> None:
    """Chạy lần lượt 30 câu hỏi qua hàm tra_loi và ghi kết quả đánh giá."""
    if not FILE_CAU_HOI.exists():
        raise FileNotFoundError(f"Không tìm thấy {FILE_CAU_HOI}")

    with open(FILE_CAU_HOI, mode="r", encoding="utf-8") as f:
        danh_sach = list(csv.DictReader(f))

    tong = len(danh_sach)
    dung_truy_hoi = 0
    dung_khong_tim_thay = 0
    chi_tiet: List[Dict] = []

    for item in danh_sach:
        cid = item["id"]
        cau_hoi = item["cau_hoi"]
        vai_tro = [v.strip() for v in item["vai_tro_hoi"].split(";") if v.strip()]
        tai_lieu_nguon = item["tai_lieu_nguon"].strip()
        loai = item["loai_kiem_tra"].strip()

        kq = tra_loi(cau_hoi=cau_hoi, vai_tro=vai_tro, k=5)
        nguon_tra_ve = [n["tai_lieu"] for n in kq["nguon"]]

        if loai == "co_thong_tin":
            dat_truy_hoi = tai_lieu_nguon in nguon_tra_ve
            if dat_truy_hoi:
                dung_truy_hoi += 1
            trang_thai = "Đạt truy hồi" if dat_truy_hoi else "Lệch nguồn"
        else:
            dat_chan = kq["khong_tim_thay"] is True
            if dat_chan:
                dung_khong_tim_thay += 1
            trang_thai = "Đạt (từ chối đúng)" if dat_chan else "Lỗi (bịa/lộ thông tin)"

        chi_tiet.append(
            {
                "id": cid,
                "loai": loai,
                "cau_hoi": cau_hoi,
                "trang_thai": trang_thai,
                "tra_loi": kq["tra_loi"].replace("\n", " "),
            }
        )
        print(f"[{cid}/{tong}] {trang_thai} | {cau_hoi[:50]}...")

    so_co_tt = sum(1 for x in danh_sach if x["loai_kiem_tra"] == "co_thong_tin")
    so_chan = tong - so_co_tt

    lines = [
        "# Kết quả đánh giá phân hệ RAG (K10)",
        "",
        f"- Tổng số câu hỏi: **{tong}**",
        f"- Truy hồi đúng tài liệu nguồn (nhóm có thông tin): **{dung_truy_hoi}/{so_co_tt}**",
        f"- Chặn hallucination / phân quyền đúng (nhóm không có thông tin & ngoài quyền): **{dung_khong_tim_thay}/{so_chan}**",
        "",
        "## Chi tiết từng câu",
        "",
        "| ID | Loại | Trạng thái | Câu hỏi | Trả lời tóm tắt |",
        "|---|---|---|---|---|",
    ]
    for c in chi_tiet:
        tl_ngan = c["tra_loi"][:120].replace("|", "/") + ("..." if len(c["tra_loi"]) > 120 else "")
        lines.append(f"| {c['id']} | {c['loai']} | {c['trang_thai']} | {c['cau_hoi']} | {tl_ngan} |")

    FILE_KET_QUA.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nĐã xuất báo cáo đánh giá tại: {FILE_KET_QUA}")


if __name__ == "__main__":
    cham_bo_cau_hoi()

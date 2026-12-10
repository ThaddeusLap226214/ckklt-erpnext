"""Tạo ThongSo_<MẪU>_KhaiTrien.docx cho 6 mẫu tủ còn lại (4N, 3N, 6V, 1T, 2K, 1K), theo khuôn ThongSo_LOCKER-6N_KhaiTrien.docx.

Số liệu chép từ docs/1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/DinhMuc_CongDoan_7Mau.md (mục 2 danh sách chi tiết, mục 3 phút
công đoạn, mục 4 giả định G33-G51). Không đo lại, không bóc thêm.

    python -X utf8 tao_thong_so_mau.py            tạo cả 6 file
    python -X utf8 tao_thong_so_mau.py 1K 1T      chỉ các mẫu nêu tên
"""

import sys
from pathlib import Path

from docx import Document

THU_MUC = Path(__file__).resolve().parents[1] / "TaiLieu_MRP_Locker" / "02_SanPham"

# phôi: (tên, rộng, dài, số lượng, kg/cái)
MAU = {
    "4N": {
        "ten": "Tủ locker 4 ngăn", "W": 378, "D": 450, "H": 1830, "cao_than": 1815, "nguon_kt": "Nguồn [2]",
        "canh_tp": "350 × 449 mm", "n_canh": 4, "khay": 5, "ngan": "4 ngăn, 3 vách ngăn giữa",
        "hong": ("492,6", "1815", 2, "4,211"), "lung": ("414,4", "1815", 1, "3,543"),
        "khay_phoi": ("409,6", "495,4", 5, "0,956"), "canh_phoi": ("377,6", "476,6", 4, "0,848"),
        "tong": "12 chi tiết, 20,134 kg, diện tích 4,275 m²", "nep": "47 (khay 5 × 5 + hông/lưng 6 + cánh 4 × 4)", "may_chan": "110 t",
        "ban_le": 2, "dinh_rut": 6, "suot_treo": 0, "bot_son": "1,09",
        "phut": ("1,5", "13,5", "18,5", "11,0", "15,9", "15,5", "25,0", "100,8", "5,7"),
        "khac": ["Cùng thân với 6N (hông, lưng, khay cùng cỡ); khác ở số khay (5 thay vì 7) và cánh cao hơn (350 × 449 thay vì 350 × 298).",
                 "Chỉ có 4 cánh: 4 khóa, 8 bản lề, 24 đinh rút."],
    },
    "3N": {
        "ten": "Tủ locker 3 ngăn", "W": 378, "D": 450, "H": 1830, "cao_than": 1815, "nguon_kt": "Nguồn [3]",
        "canh_tp": "350 × 600 mm", "n_canh": 3, "khay": 4, "ngan": "3 ngăn, vách ngăn 2 tấm",
        "hong": ("492,6", "1815", 2, "4,211"), "lung": ("414,4", "1815", 1, "3,543"),
        "khay_phoi": ("409,6", "495,4", 4, "0,956"), "canh_phoi": ("377,6", "627,6", 3, "1,116"),
        "tong": "10 chi tiết, 19,136 kg, diện tích 4,063 m²", "nep": "38 (khay 5 × 4 + hông/lưng 6 + cánh 4 × 3)", "may_chan": "110 t",
        "ban_le": 2, "dinh_rut": 6, "suot_treo": 0, "bot_son": "1,04",
        "phut": ("1,2", "12,2", "15,7", "10,0", "13,3", "14,7", "23,5", "90,7", "4,6"),
        "khac": ["Cùng thân với 6N; số khay 4, cánh 350 × 600 (cao hơn cánh 4N).",
                 "Chỉ có 3 cánh: 3 khóa, 6 bản lề, 18 đinh rút."],
    },
    "6V": {
        "ten": "Tủ locker 6 ngăn cánh thoáng", "W": 378, "D": 450, "H": 1830, "cao_than": 1815, "nguon_kt": "Nguồn [1], G27, Lyon [7]",
        "canh_tp": "350 × 298 mm", "n_canh": 6, "khay": 7, "ngan": "6 ngăn, 5 vách ngăn giữa",
        "hong": ("492,6", "1815", 2, "4,211"), "lung": ("414,4", "1815", 1, "3,543"),
        "khay_phoi": ("409,6", "495,4", 7, "0,956"), "canh_phoi": ("377,6", "325,6", 6, "0,579"),
        "tong": "16 chi tiết, 22,129 kg, diện tích 4,698 m²", "nep": "65 (khay 5 × 7 + hông/lưng 6 + cánh 4 × 6)", "may_chan": "110 t",
        "ban_le": 2, "dinh_rut": 6, "suot_treo": 0, "bot_son": "1,20",
        "phut": ("2,0", "28,7", "24,0", "13,0", "21,0", "17,0", "28,0", "133,7", "8,0"),
        "khac": ["Cùng kích thước và phôi với 6N. Khác ở lỗ thoáng: cánh và hông có lỗ thoi 10 × 20 mm, bước 20 × 20 mm; vùng đột trên cánh 290 × 238 mm, trên hông 370 × 1615 mm (G49).",
                 "Vì đột lỗ thoi nên phút đột tăng từ 16 lên 28,7 phút/tủ (3.804 nhát, hiệu dụng 300 lần/phút; G49). Thép mua vẫn tính theo phôi nguyên (G50)."],
    },
    "1T": {
        "ten": "Tủ thấp 1 khoang", "W": 300, "D": 600, "H": 1200, "cao_than": 1185, "nguon_kt": "Nguồn [4]",
        "canh_tp": "270 × 1180 mm", "n_canh": 1, "khay": 3, "ngan": "1 khoang, 1 đợt",
        "hong": ("642,6", "1185", 2, "3,587"), "lung": ("336,4", "1185", 1, "1,878"),
        "khay_phoi": ("331,6", "645,4", 3, "1,008"), "canh_phoi": ("307,6", "1217,6", 1, "1,764"),
        "tong": "7 chi tiết, 13,839 kg, diện tích 2,938 m²", "nep": "25 (khay 5 × 3 + hông/lưng 6 + cánh 4 × 1)", "may_chan": "30 t (mọi chi tiết không dài quá 1250 mm)",
        "ban_le": 3, "dinh_rut": 8, "suot_treo": 1, "bot_son": "0,75",
        "phut": ("0,9", "9,8", "11,7", "9,0", "11,4", "10,6", "20,5", "73,9", "3,7"),
        "khac": ["Thấp và sâu hơn 6N: rộng 300, sâu 600, cao 1200 (thân 1185 + chân 15). Chỉ có 1 cánh cao 1180 mm.",
                 "Lắp 1T khác lắp 6N ở chỗ: 1 cánh thay vì 6; 3 bản lề mỗi cánh thay vì 2; 8 đinh rút mỗi cánh thay vì 6; thêm 1 suốt treo áo; phút lắp 20,5 thay vì 28.",
                 "Chấn trên máy 30 t (6N chấn hông, lưng trên máy 110 t)."],
    },
    "2K": {
        "ten": "Tủ quần áo 2 khoang", "W": 378, "D": 457, "H": 1830, "cao_than": 1815, "nguon_kt": "Nguồn [5]",
        "canh_tp": "350 × 903 mm", "n_canh": 2, "khay": 5, "ngan": "2 khoang",
        "hong": ("499,6", "1815", 2, "4,271"), "lung": ("414,4", "1815", 1, "3,543"),
        "khay_phoi": ("409,6", "502,4", 5, "0,969"), "canh_phoi": ("387,6", "940,6", 2, "1,717"),
        "tong": "10 chi tiết, 20,365 kg, diện tích 4,324 m²", "nep": "39 (khay 5 × 5 + hông/lưng 6 + cánh 4 × 2)", "may_chan": "110 t",
        "ban_le": 3, "dinh_rut": 8, "suot_treo": 2, "bot_son": "1,10",
        "phut": ("1,3", "11,0", "16,0", "11,0", "16,0", "16,0", "22,0", "92,9", "6,0"),
        "khac": ["Sâu 457 (6N: 450) nên hông rộng 499,6 và khay 409,6 × 502,4; lưng 414,4 × 1815 trùng cỡ lưng 6N.",
                 "Mỗi khoang có 1 cánh cao, 3 bản lề mỗi cánh, 8 đinh rút mỗi cánh, 2 suốt treo áo."],
    },
    "1K": {
        "ten": "Tủ quần áo 1 khoang", "W": 378, "D": 457, "H": 1830, "cao_than": 1815, "nguon_kt": "Nguồn [6]",
        "canh_tp": "350 × 1810 mm", "n_canh": 1, "khay": 4, "ngan": "1 khoang, 2 đợt",
        "hong": ("499,6", "1815", 2, "4,271"), "lung": ("414,4", "1815", 1, "3,543"),
        "khay_phoi": ("409,6", "502,4", 4, "0,969"), "canh_phoi": ("387,6", "1847,6", 1, "3,373"),
        "tong": "8 chi tiết, 19,334 kg, diện tích 4,105 m²", "nep": "30 (khay 5 × 4 + hông/lưng 6 + cánh 4 × 1)", "may_chan": "110 t (hông, lưng dài 1815 > 1250; cánh 1847,6 mm cũng chấn trên 110 t)",
        "ban_le": 3, "dinh_rut": 8, "suot_treo": 1, "bot_son": "1,05",
        "phut": ("1,0", "9,8", "13,2", "10,0", "13,4", "14,9", "20,5", "82,8", "4,6"),
        "khac": ["Cánh duy nhất cao 1810 mm (phôi 387,6 × 1847,6): đây là chi tiết dài nhất của cả bảy mẫu; chưa kiểm khoảng hở trụ máy chấn 110 t.",
                 "Chỉ 1 cánh: 1 khóa, 3 bản lề, 8 đinh rút, 1 suốt treo áo."],
    },
}

GIA_DINH = ("Cỡ phôi theo quy tắc G33 (hông = (D + 42,6) × thân cao; lưng = (W + 36,4) × thân cao; khay = (W + 31,6) × (D + 45,4); "
            "cánh = cỡ thành phẩm + 27,6 nếu cánh không quá 600 mm, + 37,6 nếu cánh từ 900 mm); số khay G35; cỡ cánh G34; bản lề G36; đinh rút G37; "
            "bột sơn G39; phút công đoạn G41 đến G48 (hồi quy hai điểm 6N và 2K).")


def tao(ma: str) -> Path:
    m = MAU[ma]
    ten = f"LOCKER-{ma}"
    doc = Document()
    doc.add_heading(f"THÔNG SỐ {ten}: KÍCH THƯỚC VÀ KHAI TRIỂN PHÔI", level=1)
    doc.add_paragraph("Tài liệu nội bộ do nhóm soạn | Phiên bản: v1.0 | Ngày soạn: 10/12/2026")
    doc.add_paragraph(f"Bản chữ về {ten} theo khuôn ThongSo_LOCKER-6N_KhaiTrien.docx. Số chép từ DinhMuc_CongDoan_7Mau.md (09/12/2026), mục 2 và mục 3.")

    doc.add_heading("1. Kích thước tổng thể", level=2)
    doc.add_paragraph(
        f"{m['ten']} {ten}: rộng W {m['W']} mm, sâu D {m['D']} mm, cao H {m['H']} mm (thân cao {m['cao_than']} mm cộng chân 15 mm; {m['nguon_kt']}).")
    doc.add_paragraph("Vật liệu: thép tấm cán nguội SPCC dày 0,6 mm, sơn tĩnh điện ghi sáng.")
    doc.add_paragraph(f"Cánh thành phẩm {m['canh_tp']}, số cánh {m['n_canh']}; {m['ngan']}. Chân cao su M6: 4 cái.")

    doc.add_heading("2. Khai triển phôi phẳng (thép SPCC 0,6 mm)", level=2)
    for ten_ct, k in (("HÔNG", "hong"), ("LƯNG", "lung"), ("KHAY (nóc, đáy, vách hoặc đợt)", "khay_phoi"), ("CÁNH", "canh_phoi")):
        r, d, sl, kg = m[k]
        doc.add_paragraph(f"{ten_ct}, số lượng {sl}: phôi {r} × {d} mm, {kg} kg mỗi cái.")
    doc.add_paragraph(f"Cộng phôi một tủ: {m['tong']}. Khối lượng riêng thép 4,71 kg/m² cho tấm dày 0,6 mm; thép mua = phôi × 1,02 hao hụt (G7).")
    doc.add_paragraph(f"Số nếp chấn: {m['nep']}. Máy chấn: {m['may_chan']}.")

    doc.add_heading("3. Cánh, phụ kiện và lỗ trên cánh", level=2)
    doc.add_paragraph(
        f"Phụ kiện một tủ: khóa locker {m['n_canh']} bộ; bản lề âm {m['ban_le']} cái mỗi cánh, tổng {m['ban_le'] * m['n_canh']} cái; "
        f"tai khóa móc {m['n_canh']} cặp; đinh tán rút {m['dinh_rut']} cái mỗi cánh, tổng {m['dinh_rut'] * m['n_canh']} cái; "
        f"nhãn tên cánh {m['n_canh']} cái"
        + (f"; suốt treo áo {m['suot_treo']} cái" if m["suot_treo"] else "") + f"; bột sơn ghi sáng {m['bot_son']} kg.")
    lo_ban_le = m["ban_le"] * 2
    doc.add_paragraph(
        f"Số lỗ Ø4,2 trên mỗi cánh để bắn đinh rút: {m['dinh_rut']} lỗ, gồm {lo_ban_le} lỗ cho {m['ban_le']} bản lề (2 đinh mỗi bản lề) và 2 lỗ cho tai khóa. "
        "Mỗi cánh có 1 lỗ khóa 22 × 82 mm như cánh LOCKER-6N. Số khe gió trên cánh chưa có số riêng cho mẫu này.")

    doc.add_heading("4. Phút công đoạn (phút máy mỗi tủ)", level=2)
    c, d, ch, hd, mig, son, lap, tong7, mai = m["phut"]
    doc.add_paragraph(f"Cắt {c}; đột {d}; chấn {ch}; hàn điểm {hd}; hàn MIG {mig}; sơn {son}; lắp {lap}; tổng bảy công đoạn chính {tong7} phút.")
    doc.add_paragraph(f"Công đoạn phụ: mài {mai}; phosphat 5,0; lò sấy 7,5 phút (G48).")

    doc.add_heading("5. Khác với LOCKER-6N", level=2)
    for dong in m["khac"]:
        doc.add_paragraph(dong)

    doc.add_heading("6. Nguồn", level=2)
    doc.add_paragraph(GIA_DINH)

    doc.add_heading("7. Tài liệu tham chiếu", level=2)
    doc.add_paragraph(
        "Tài liệu nội bộ do nhóm soạn (v1.0, 10/12/2026). Tham chiếu: docs/1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/DinhMuc_CongDoan_7Mau.md "
        f"(mục 2 {ten}, mục 3 phút công đoạn, mục 4 giả định G33 đến G51); docs/1-ho-so-doanh-nghiep/BoChungTu/KichBan_Thang11.md (ND3).")
    duong_dan = THU_MUC / f"ThongSo_{ten}_KhaiTrien.docx"
    doc.save(str(duong_dan))
    return duong_dan


if __name__ == "__main__":
    THU_MUC.mkdir(parents=True, exist_ok=True)
    for ma in (sys.argv[1:] or list(MAU)):
        print("Đã tạo:", tao(ma).name)

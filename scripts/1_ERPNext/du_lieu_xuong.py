"""Dữ liệu nền (master data) của xưởng tủ locker CKKLT — SỐ MỚI (bản 04/12/2026).

Nguồn từng số (mỗi số chỉ một trong hai nhãn):
  [SP]  docs/KienTrucHeThong/1_KhaoSat/BucTranh_DoanhNghiep/SanPham_ChiTiet.md   (7 mẫu, giá, 22,57 kg thép)
  [NL]  docs/KienTrucHeThong/1_KhaoSat/BucTranh_DoanhNghiep/NguonLuc_ChiTiet.md  (19 máy, khấu hao, phút/tủ, lương)
  [K7]  docs/KienTrucHeThong/6_Module/K7_SanPham_GiaThanh_Lai.md (mục 2 C2: chi phí tháng 1.148,9 tr; mục 6: H1 phương án C)
  [VT]  scripts/2_MoHinh_DoanhNghiep/ketqua/kq_80-20_6N-2K.md (bảng vật tư 6N, đơn giá từng món)
  [CT]  docs/KienTrucHeThong/_cu/1_HienTrang_truoc-26-10/ChiTiet/02_SanPham_LOCKER-6N.md (khối lượng từng chi tiết: cánh 0,558 kg, 65 nếp)
Nhãn: "Giả định Gn" = nhóm tự đặt (căn cứ ở NguonThamKhao.md mục B). "Giả định D1…" = giả định MỚI của bước dựng 04/12
(ghi ở docs/BAO-CAO-MoiTruong-DuLieuNen-04-12.md mục "Giả định mới").
"""

CONG_TY = {"ten": "Cơ khí Kim loại tấm", "viet_tat": "CKKLT", "tien_te": "VND", "quoc_gia": "Vietnam"}

# ---------------------------------------------------------------- đơn vị tính
DON_VI_TINH = [  # (tên, cho phép số lẻ)
    ("Kg", 1), ("Cái", 0), ("Bộ", 0), ("Cặp", 0), ("Thùng", 0),
]

# ---------------------------------------------------------------- nhóm vật tư
# (tên, nhóm cha, là nhóm?)
NHOM_VAT_TU = [
    ("Nguyên vật liệu", "All Item Groups", 1),
    ("Thép tấm", "Nguyên vật liệu", 0),
    ("Phụ kiện", "Nguyên vật liệu", 0),
    ("Sơn và hóa chất", "Nguyên vật liệu", 0),
    ("Bao bì", "Nguyên vật liệu", 0),
    ("Bán thành phẩm", "All Item Groups", 0),
    ("Thành phẩm", "All Item Groups", 0),
]

# ---------------------------------------------------------------- cây kho (NVL → BTP → WIP → TP → phế phẩm)
KHO = [
    "Kho nguyên vật liệu",
    "Kho bán thành phẩm",
    "Kho sản phẩm dở dang",
    "Kho thành phẩm",
    "Kho phế phẩm",
]

# ---------------------------------------------------------------- vật tư (đơn giá = [VT]; đều là Giả định G7, G8 trừ khi ghi khác)
# ma, ten, nhom, uom, don_gia, ghi_chu
VAT_TU = [
    ("NVL-THEP-06", "Thép tấm SPCC 0,6 mm (cắt đúng khổ từ cuộn)", "Thép tấm", "Kg", 22900,
     "Giá 22.900 đ/kg: Giả định G8 (cuộn + xẻ băng + cắt + chở, [VT])"),
    ("NVL-KHOA", "Khóa locker liền núm tay nắm", "Phụ kiện", "Bộ", 45000, "Nguồn [N27] theo [VT]"),
    ("NVL-BANLE", "Bản lề âm", "Phụ kiện", "Cái", 3500, "Giả định: bản lề lá Vinahardware 2.640–4.200 đ"),
    ("NVL-TAIKHOA", "Tai khóa móc (cặp lá thân + lá cánh)", "Phụ kiện", "Cặp", 3000, "Giả định, chưa có nguồn"),
    ("NVL-CHANDE", "Chân cao su có vít M6", "Phụ kiện", "Bộ", 5000, "Giả định (nhập 0,10–0,20 USD, MOQ 1.000)"),
    ("NVL-DINHRUT", "Đinh tán rút Ø4", "Phụ kiện", "Cái", 150, "Giữ giá lẻ — Giả định"),
    ("NVL-NHAN", "Nhãn tên cánh", "Phụ kiện", "Cái", 500, "Giữ — Giả định"),
    ("NVL-BOTSON", "Bột sơn tĩnh điện ghi sáng", "Sơn và hóa chất", "Kg", 70000,
     "Đại Phú 'từ 70.000 đ/kg tùy số lượng' [N23]"),
    ("NVL-DAYHAN", "Dây hàn MIG 0,8 mm", "Sơn và hóa chất", "Kg", 78000, "Giữ giá 05 — Giả định"),
    ("NVL-TIEUHAO", "Vật tư tiêu hao (hóa chất, CO2, đá mài, găng) — 1 bộ/tủ", "Sơn và hóa chất", "Bộ", 29412,
     "Giữ — 07 mục 4.4 (gộp thành 1 bộ/tủ để khớp bảng [VT])"),
    ("NVL-THUNG", "Thùng carton 5 lớp", "Bao bì", "Thùng", 49280, "Tính: bậc >1.000 thùng rẻ hơn 11–14% [N25]"),
    ("NVL-XOP", "Góc xốp + màng PE", "Bao bì", "Bộ", 12200, "Giữ — Giả định"),
    ("NVL-TEM", "Tem, hướng dẫn, phiếu bảo hành", "Bao bì", "Bộ", 3000, "Giữ — Giả định"),
]

# Bán thành phẩm (có BOM riêng)
BAN_THANH_PHAM = [
    ("THAN-01", "Cụm thân tủ locker 6 ngăn (hàn liền)", "Bán thành phẩm", "Cái"),
    ("CANH-01", "Cánh cửa ngăn locker 350×298", "Bán thành phẩm", "Cái"),
]

# 7 mẫu tủ: ma, ten, W×D×H, niêm yết CKKLT (đ) [SP], làm sẵn / theo đơn
# Niêm yết CKKLT: 94,4% giá Hòa Phát (Giả định G2); 6N, 6V nâng 2.230.000 (G1). Các số đã làm tròn như bảng [SP].
MAU_TU = [
    ("LOCKER-6N", "Tủ locker 6 ngăn", "378×450×1830", 2230000, "Làm sẵn"),
    ("LOCKER-4N", "Tủ locker 4 ngăn", "378×450×1830", 1926000, "Làm sẵn"),
    ("LOCKER-3N", "Tủ locker 3 ngăn", "378×450×1830", 1859000, "Làm sẵn"),
    ("LOCKER-6V", "Tủ 6 ngăn cánh thoáng", "378×450×1830", 2230000, "Làm sẵn"),
    ("LOCKER-1T", "Tủ thấp 1 khoang", "300×600×1200", 1644000, "Làm sẵn"),
    ("LOCKER-2K", "Tủ quần áo 2 khoang", "378×457×1830", 1720000, "Theo đơn"),
    ("LOCKER-1K", "Tủ quần áo 1 khoang", "378×457×1830", 1677000, "Theo đơn"),
]
BANG_GIA_BAN = "Niêm yết"
NHOM_KHACH = ["Khách lẻ", "Đại lý", "Dự án"]

# ---------------------------------------------------------------- lịch nghỉ 2026 (xưởng làm T2–T7, nghỉ Chủ nhật)
# Giả định D2: lịch lễ theo quy định chung của nhà nước, xưởng chưa có lịch riêng; Tết 14–22/02 chỉ liệt kê ngày thứ Bảy.
NGAY_NGHI_2026 = [
    ("2026-01-01", "Tết Dương lịch"),
    ("2026-02-14", "Tết Nguyên đán"), ("2026-02-16", "Tết Nguyên đán"), ("2026-02-17", "Tết Nguyên đán"),
    ("2026-02-18", "Tết Nguyên đán"), ("2026-02-19", "Tết Nguyên đán"), ("2026-02-20", "Tết Nguyên đán"),
    ("2026-02-21", "Tết Nguyên đán"),
    ("2026-04-27", "Nghỉ bù Giỗ Tổ Hùng Vương"),
    ("2026-04-30", "Giải phóng miền Nam"),
    ("2026-05-01", "Quốc tế Lao động"),
    ("2026-09-01", "Quốc khánh"), ("2026-09-02", "Quốc khánh"),
]

# ---------------------------------------------------------------- trạm máy ([NL] mục 1, 2.1)
# Phút/ngày khả dụng: ca 1 = 391 phút/máy, ca 2 bán phần (16:30–22:00) = 263,5 phút/máy ([NL] kq_80-20, bảng ca). 26 ngày/tháng.
PHUT_CA1 = 391.0
PHUT_CA2 = 263.5
NGAY_THANG = 26

# ma_nhom, ten_tram, so_may, co_ca2, nguyen_gia_tr, kh_thang_tr, kw_tong, phut_6N, phut_trung_binh_80_20
# kw_tong: tổng kW đặt của nhóm ([NL] 2.1; hàn điểm/hàn MIG ghi kVA, coi kVA ≈ kW — Giả định D3)
# phut_trung_binh: dùng chia lương thợ trực tiếp (Giả định D4); mài, phosphat, lò: tính từ phút 6N/2K trong [NL] mục 1
TRAM = [
    ("CAT", "Cắt thủy lực", 1, False, 350.0, 2.917, 7.5, 2.0, 1.86),
    ("DOT", "Đột CNC", 2, True, 3600.0, 30.000, 12.2, 16.0, 15.0),
    ("CHAN", "Chấn CNC", 3, True, 1825.0, 15.208, 24.7, 24.0, 22.4),
    ("HANDIEM", "Hàn điểm", 2, False, 67.0, 0.698, 50.0, 13.0, 12.6),
    ("MIG", "Hàn MIG", 3, False, 101.4, 2.817, 25.2, 21.0, 20.0),
    ("MAI", "Mài mối hàn (thủ công)", 3, False, 0.0, 0.0, 0.0, 8.0, 7.6),
    ("PHOSPHAT", "Dây chuyền tẩy dầu - phosphat", 1, False, 150.0, 1.563, 27.0, 5.0, 5.0),
    ("SON", "Buồng phun sơn tĩnh điện", 2, True, 300.0, 2.500, 11.4, 17.0, 16.8),
    ("LO", "Lò sấy gas", 1, True, 150.0, 1.250, 2.2, 7.5, 7.5),
    ("LAP", "Bàn lắp ráp - đóng gói", 4, False, 60.0, 1.667, 4.0, 28.0, 26.8),
]

# Chi phí tháng (tr) — [K7] mục 2 C2, tách thành phần chi phí SẢN XUẤT (vào Workstation Cost) và NGOÀI sản xuất (phụ phí, không vào giá tồn kho)
# Tổng [K7]: lương trực tiếp 372,7 · gián tiếp 306,6 · thuê 183,6 · khấu hao 88,7 · điện 68,5 · gas 37,4 · bảo trì 18,0 · bán hàng 61,7 · khác 11,7 = 1.148,9
CHI_PHI_THANG_TR = {
    "luong_truc_tiep": 372.7,
    "dien": 68.5,
    "gas": 37.4,
    "bao_tri": 18.0,
    # chi phí chung xưởng — Giả định D5 (tách từ [NL] 3.1, 2.2 và diện tích thuê [NL]/[BucTranh]):
    "luong_ho_tro_sx": 106.6,   # quản đốc 24,38 + tổ trưởng 17,79 + kỹ thuật 23,06 + bảo trì 28,20 + thủ kho 13,17 ([NL] 3.1)
    "luong_bao_ve_tap_vu": 29.64,  # bảo vệ 21,08 + tạp vụ 8,56 ([NL] 3.1)
    "thue_xuong": 183.6 * 2232 / (2232 + 330 + 1000),  # thuê chia theo diện tích: xưởng 2.232 / VP 330 / sân bãi 1.000 m²
    "kh_phu_tro": 3.4 + 13.9 + 2.5,  # phụ trợ 3,4 + cải tạo xưởng 13,9 + xử lý nước thải 2,5 ([NL] bảng tổng)
}
CHI_PHI_NGOAI_SX_TR = {
    "luong_van_phong": 156.58,  # GĐ 40,20 + KD 70,80 + kế toán 16,47 + KT-mua hàng 15,94 + HCNS 13,17 = 156,58 ([NL] 3.1)
    "luong_lai_xe": 13.83,
    "thue_vp_san_bai": 183.6 - 183.6 * 2232 / (2232 + 330 + 1000),
    "kh_xe_tai_it": 6.3 + 4.2,
    "ban_hang": 61.7,
    "khac_quan_ly_nuoc": 11.7,
}
TONG_CHI_PHI_K7_TR = 1148.9
SO_TU_THANG_NANG_LUC = 1300  # [K7] mục 2 C2: 50 tủ quy đổi/ngày × 26 ngày

THANH_PHAN_TRAM = [  # tên Workstation Operating Component
    "Khấu hao máy", "Điện", "Gas", "Bảo trì", "Lương thợ trực tiếp", "Chi phí chung xưởng",
]


def gio_may_thang(tram):
    """Giờ chạy bình thường mỗi tháng của MỘT máy trong nhóm."""
    _, _, _, co_ca2, *_ = tram
    return NGAY_THANG * (PHUT_CA1 + (PHUT_CA2 if co_ca2 else 0)) / 60.0


def chi_phi_gio_tram():
    """Chi phí giờ máy (đ/giờ-máy) của từng trạm, tách theo thành phần.

    Cách chia (phương án C của H1, [K7] mục 6) — Giả định D4:
      Khấu hao máy: đúng bảng [NL] 2.1 · Điện: chia theo kW × giờ máy · Gas: toàn bộ cho lò sấy ·
      Bảo trì: chia theo nguyên giá · Lương thợ trực tiếp: chia theo phút/tủ trung bình 80/20 ·
      Chung xưởng (thuê xưởng, lương hỗ trợ SX, bảo vệ, khấu hao phụ trợ): chia theo giờ-máy chạy.
    Chi phí giờ = chi phí tháng của trạm ÷ (số máy × giờ chạy/máy/tháng).
    """
    tong_kwh = sum(t[6] * gio_may_thang(t) * 1 for t in TRAM)  # kW tổng nhóm × giờ chạy mỗi máy (kW nhóm đã là tổng các máy)
    tong_gia = sum(t[4] for t in TRAM)
    tong_phut = sum(t[8] for t in TRAM)
    tong_gio_may = sum(t[2] * gio_may_thang(t) for t in TRAM)
    chung = (CHI_PHI_THANG_TR["luong_ho_tro_sx"] + CHI_PHI_THANG_TR["luong_bao_ve_tap_vu"]
             + CHI_PHI_THANG_TR["thue_xuong"] + CHI_PHI_THANG_TR["kh_phu_tro"])
    kq = {}
    for t in TRAM:
        ma, ten, n, _, gia, kh, kw, _, phut_tb = t
        gio_nhom = n * gio_may_thang(t)
        thang_tr = {
            "Khấu hao máy": kh,
            "Điện": CHI_PHI_THANG_TR["dien"] * kw * gio_may_thang(t) / tong_kwh,
            "Gas": CHI_PHI_THANG_TR["gas"] if ma == "LO" else 0.0,
            "Bảo trì": CHI_PHI_THANG_TR["bao_tri"] * gia / tong_gia,
            "Lương thợ trực tiếp": CHI_PHI_THANG_TR["luong_truc_tiep"] * phut_tb / tong_phut,
            "Chi phí chung xưởng": chung * gio_nhom / tong_gio_may,
        }
        kq[ma] = {
            "ten": ten,
            "gio_nhom_thang": gio_nhom,
            "thang_tr": thang_tr,
            "gio": {k: round(v * 1e6 / gio_nhom) for k, v in thang_tr.items() if v},
        }
    return kq


# ---------------------------------------------------------------- công đoạn: (tên, trạm)
CONG_DOAN = [
    ("Cắt thép", "CAT"), ("Đột lỗ", "DOT"), ("Chấn gấp", "CHAN"), ("Hàn điểm", "HANDIEM"),
    ("Hàn MIG", "MIG"), ("Mài mối hàn", "MAI"), ("Tẩy dầu phosphat", "PHOSPHAT"),
    ("Sơn tĩnh điện", "SON"), ("Sấy lò gas", "LO"), ("Lắp ráp đóng gói", "LAP"),
]

# ---------------------------------------------------------------- BOM 3 cấp của LOCKER-6N
# Khối lượng thép: thép mua 22,5727 kg/tủ (= 516.913 đ ÷ 22.900, [VT]); cánh tinh 0,558 kg ×6, thân tinh = 21,84 − 3,35 = 18,49 kg ([CT]).
# Chia thép mua theo tỷ lệ khối lượng tinh: cánh 0,5766 kg, thân 19,1119 kg. Làm tròn 3 số lẻ (độ chính xác qty của ERPNext): cánh 0,577, thân 19,111
# → 6×0,577 + 19,111 = 22,573 kg (lệch +0,0003 kg = +7 đ so với bảng [VT]). Giả định D6.
# Phút công đoạn 6N [NL] mục 1 (Giả định G6); chia cho thân / cánh theo khối lượng thép (cắt, đột: cánh 15,3%) và số nếp chấn (cánh 24/65 = 36,9%) — Giả định D7.
TY_LE_CANH_CAT_DOT = 3.35 / 21.84
TY_LE_CANH_CHAN = 24 / 65


def _phut(ma_tram):
    return next(t[7] for t in TRAM if t[0] == ma_tram)


BOM = {
    "CANH-01": {
        "so_luong": 1,
        "vat_tu": [("NVL-THEP-06", 0.577), ("NVL-KHOA", 1), ("NVL-BANLE", 2), ("NVL-TAIKHOA", 1),
                   ("NVL-DINHRUT", 6), ("NVL-NHAN", 1)],
        "cong_doan": [
            ("Cắt thép", round(_phut("CAT") * TY_LE_CANH_CAT_DOT / 6, 4)),
            ("Đột lỗ", round(_phut("DOT") * TY_LE_CANH_CAT_DOT / 6, 4)),
            ("Chấn gấp", round(_phut("CHAN") * TY_LE_CANH_CHAN / 6, 4)),
        ],
    },
    "THAN-01": {
        "so_luong": 1,
        "vat_tu": [("NVL-THEP-06", 19.111), ("NVL-DAYHAN", 0.03)],
        "cong_doan": [
            ("Cắt thép", round(_phut("CAT") * (1 - TY_LE_CANH_CAT_DOT), 4)),
            ("Đột lỗ", round(_phut("DOT") * (1 - TY_LE_CANH_CAT_DOT), 4)),
            ("Chấn gấp", round(_phut("CHAN") * (1 - TY_LE_CANH_CHAN), 4)),
            ("Hàn điểm", _phut("HANDIEM")),
            ("Hàn MIG", _phut("MIG")),
            ("Mài mối hàn", _phut("MAI")),
        ],
    },
    "LOCKER-6N": {
        "so_luong": 1,
        "vat_tu": [("THAN-01", 1), ("CANH-01", 6), ("NVL-CHANDE", 4), ("NVL-BOTSON", 1.2),
                   ("NVL-THUNG", 1), ("NVL-XOP", 1), ("NVL-TEM", 1), ("NVL-TIEUHAO", 1)],
        "cong_doan": [
            ("Tẩy dầu phosphat", _phut("PHOSPHAT")), ("Sơn tĩnh điện", _phut("SON")),
            ("Sấy lò gas", _phut("LO")), ("Lắp ráp đóng gói", _phut("LAP")),
        ],
    },
}

# Số của tài liệu để so với BOM (không sửa số nguồn)
VAT_TU_6N_TAI_LIEU = 1055544       # [SP] mục 1
CHI_PHI_CHUYEN_DOI_6N_TAI_LIEU = 883740  # [SP] mục 0, [K7] H1
GIA_BAN_BINH_QUAN_6N = 2006400

# ---------------------------------------------------------------- đối tác mẫu — toàn bộ là Giả định D8 (tên chung, không phải doanh nghiệp thật)
NHA_CUNG_CAP = [
    ("NCC thép cuộn (mẫu)", "Thép tấm"),
    ("NCC phụ kiện: khóa, bản lề, chân (mẫu)", "Phụ kiện"),
    ("NCC bột sơn và vật tư hàn (mẫu)", "Sơn và hóa chất"),
    ("NCC bao bì (mẫu)", "Bao bì"),
]
KHACH_HANG = [
    ("Khách lẻ (mẫu)", "Khách lẻ"),
    ("Đại lý nội thất Đà Nẵng (mẫu)", "Đại lý"),
    ("Trường học - dự án (mẫu)", "Dự án"),
]

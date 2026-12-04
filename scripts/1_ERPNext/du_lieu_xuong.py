"""Dữ liệu nền (master data) của xưởng tủ locker.

Nguồn từng số: docs/NguonDuLieu_MasterData.md
Số có chữ GIA_DINH trong ghi chú là số tự ước, phải ghi giả định khi đưa vào báo cáo.
"""

CONG_TY = {"ten": "Cơ khí Kim loại tấm", "viet_tat": "CKKLT", "tien_te": "VND", "quoc_gia": "Vietnam"}

DON_VI_TINH = [
    # (tên, cho phép số lẻ)
    ("Kg", 1),
    ("Tấm", 0),
    ("Cái", 0),
    ("Bộ", 0),
]

# 1 tấm thép 1220x2440x0,6 mm = 14,02 kg (tính từ khối lượng riêng 7.850 kg/m³)
QUY_DOI_UOM = [{"item": "NVL-THEP-06", "uom": "Tấm", "he_so": 14.02}]

KHO = [
    ("Kho nguyên vật liệu", "nhom"),
    ("Kho bán thành phẩm", "nhom"),
    ("Kho sản phẩm dở dang", "nhom"),
    ("Kho thành phẩm", "nhom"),
    ("Kho phế phẩm", "nhom"),
]

NHOM_VAT_TU = ["Nguyên vật liệu", "Bán thành phẩm", "Thành phẩm"]

# ma, ten, nhom, uom, gia_von, lead_time_ngay, ton_toi_thieu, ghi_chu_nguon
VAT_TU = [
    ("NVL-THEP-06", "Thép tấm cán nguội SPCC 0,6 mm (1220x2440)", "Nguyên vật liệu", "Kg",
     22500, 7, 500, "Giá 18.500-27.000 đ/kg, chọn giữa. Lead time GIA_DINH"),
    ("NVL-BANLE", "Bản lề cánh tủ locker", "Nguyên vật liệu", "Cái",
     5000, 5, 300, "Giá GIA_DINH - chưa tra được nguồn"),
    ("NVL-KHOA", "Khóa locker liền tay nắm", "Nguyên vật liệu", "Cái",
     65000, 5, 150, "Giá 60.000-70.000 đ theo noithathoaphat.com"),
    ("NVL-CHANDE", "Chân đế cao su", "Nguyên vật liệu", "Cái",
     3000, 5, 200, "Giá GIA_DINH - chưa tra được nguồn"),
    ("NVL-DAYHAN", "Dây hàn MIG 0,8 mm", "Nguyên vật liệu", "Kg",
     78000, 5, 15, "1.170.000 đ/cuộn 15 kg theo ketnoitieudung.vn"),
    ("NVL-BOTSON", "Bột sơn tĩnh điện ghi xám", "Nguyên vật liệu", "Kg",
     90000, 7, 50, "Giá 60.000-100.000 đ/kg, chọn 90.000"),
    ("NVL-BAOBI", "Thùng carton + xốp chèn", "Nguyên vật liệu", "Bộ",
     35000, 3, 30, "Giá GIA_DINH - chưa tra được nguồn"),
    ("CANH-01", "Cánh cửa ngăn locker", "Bán thành phẩm", "Cái", 0, 0, 0, "Tự sản xuất"),
    ("THAN-01", "Cụm thân tủ locker 6 ngăn", "Bán thành phẩm", "Cái", 0, 0, 0, "Tự sản xuất"),
    ("LOCKER-6N", "Tủ locker sắt 6 ngăn", "Thành phẩm", "Cái", 0, 0, 0,
     "Mẫu tham chiếu Hòa Phát TU986, giá bán 2.280.000 đ"),
]

GIA_BAN = {"LOCKER-6N": 2280000}

# ten, cong_suat_kW, chi_phi_gio (đồng/giờ)
# Chi phí giờ máy = điện (kW x 1.987 đ/kWh) + lương thợ 30.000 đ/h GIA_DINH
#                   + khấu hao GIA_DINH. Chỉ máy chấn có công suất từ nguồn (Yawei 8,7 kW).
TRAM_MAY = [
    ("Máy đột CNC", 15.0, 110000),
    ("Máy chấn CNC", 8.7, 95000),
    ("Trạm hàn MIG", 8.0, 75000),
    ("Trạm mài", 2.2, 45000),
    ("Bể tẩy dầu phosphat", 5.0, 50000),
    ("Buồng sơn tĩnh điện và lò sấy", 30.0, 140000),
    ("Bàn lắp ráp đóng gói", 0.5, 40000),
]

GIO_LAM_VIEC = [("Thứ Hai", "08:00:00", "17:00:00")]  # áp cho T2..T7, nghỉ Chủ nhật
CAC_NGAY_TRONG_TUAN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

CONG_DOAN = [
    ("Đột lỗ", "Máy đột CNC"),
    ("Chấn gấp", "Máy chấn CNC"),
    ("Hàn ghép thân", "Trạm hàn MIG"),
    ("Mài mối hàn", "Trạm mài"),
    ("Tẩy dầu phosphat", "Bể tẩy dầu phosphat"),
    ("Sơn tĩnh điện và sấy", "Buồng sơn tĩnh điện và lò sấy"),
    ("Lắp ráp đóng gói", "Bàn lắp ráp đóng gói"),
]

# Toàn bộ thời gian công đoạn là GIA_DINH (phút cho 1 đơn vị sản phẩm của BOM)
BOM = {
    "CANH-01": {
        "so_luong": 1,
        "vat_tu": [("NVL-THEP-06", 0.61), ("NVL-BANLE", 2), ("NVL-KHOA", 1)],
        "cong_doan": [("Đột lỗ", 1.5), ("Chấn gấp", 4)],
    },
    "THAN-01": {
        "so_luong": 1,
        "vat_tu": [("NVL-THEP-06", 20.7), ("NVL-DAYHAN", 0.15)],
        "cong_doan": [("Đột lỗ", 8), ("Chấn gấp", 20), ("Hàn ghép thân", 12), ("Mài mối hàn", 5)],
    },
    "LOCKER-6N": {
        "so_luong": 1,
        "vat_tu": [("THAN-01", 1), ("CANH-01", 6), ("NVL-CHANDE", 4),
                   ("NVL-BOTSON", 1.2), ("NVL-BAOBI", 1)],
        "cong_doan": [("Tẩy dầu phosphat", 6), ("Sơn tĩnh điện và sấy", 15),
                      ("Lắp ráp đóng gói", 20)],
    },
}

NGAY_NGHI_2026 = [
    ("2026-01-01", "Tết Dương lịch"),
    ("2026-02-16", "Tết Nguyên đán"),
    ("2026-02-17", "Tết Nguyên đán"),
    ("2026-02-18", "Tết Nguyên đán"),
    ("2026-02-19", "Tết Nguyên đán"),
    ("2026-02-20", "Tết Nguyên đán"),
    ("2026-04-27", "Nghỉ bù Giỗ Tổ Hùng Vương"),
    ("2026-04-30", "Giải phóng miền Nam"),
    ("2026-05-01", "Quốc tế Lao động"),
    ("2026-09-01", "Quốc khánh"),
    ("2026-09-02", "Quốc khánh"),
]

NHA_CUNG_CAP = [
    ("NCC Thép tấm A", ["NVL-THEP-06"]),
    ("NCC Phụ kiện B", ["NVL-BANLE", "NVL-KHOA", "NVL-CHANDE"]),
    ("NCC Sơn và vật tư hàn C", ["NVL-BOTSON", "NVL-DAYHAN"]),
    ("NCC Bao bì D", ["NVL-BAOBI"]),
]

KHACH_HANG = [("Khách hàng Trường THPT B", "Đà Nẵng")]

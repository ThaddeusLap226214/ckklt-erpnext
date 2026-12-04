# -*- coding: utf-8 -*-
# Mô hình quy mô xưởng tủ locker — cơ cấu 2 mẫu LOCKER-6N / LOCKER-18N (70/30 theo số tủ) — 5 mức sản lượng × phương án ca (S1, S2, S3). Chỉ dùng thư viện chuẩn Python 3.11.
# Chạy: python Project/scripts/mo_hinh_quy_mo.py  (in các bảng markdown ra màn hình)
# Thư mục số liệu: docs/KienTrucHeThong/_cu/1_HienTrang_truoc-26-10/ChiTiet/ (gọi tắt 02, 03, 04, 05, 07)
import itertools
import math
import sys

# ============================ THAM SỐ ============================
MUC_N = [19, 25, 28, 31, 37]          # tủ THỰC/ngày (70/30) ≈ 30/40/45/50/60 tủ quy đổi 6N — 08 C.6, chốt 26/10/2026
NGAY_THANG = 26                       # ngày làm/tháng — 03, 04 mục 2
CAP_1CA = 391.0                       # phút khả dụng/ca 07:30–16:30 — 03 mục 4: (480−20)×85%
PHUT_MIN_NGUOI = 300                  # ràng buộc cứng: mỗi người ≥ 300 phút làm thực/ca 8 giờ — yêu cầu người dùng; ca ngắn: tỷ lệ 300/480
TY_LE_VANG = 12 / 312 + 0.031         # phép năm 12 ngày/312 ngày làm (Điều 113 [N4]) + vắng 3,1% (BLS 2005 [N5]) ≈ 6,95%
# Mức cơ sở KHÔNG tăng ca (chốt 20/10). Tăng ca chỉ để bù dồn đơn, tính theo từng người — BLLĐ Điều 107 (HoSo mục 7)
OT_THANG = 40 * 60 / NGAY_THANG       # 92,3 phút/người/ngày: tháng dồn đơn, trần 40 giờ/tháng
OT_NAM = 200 * 60 / 312               # 38,5 phút/người/ngày: bình quân cả năm, trần 200 giờ/năm
PHU_CAP_DEM = 0.30                    # làm việc ban đêm (22h–6h) trả thêm ≥ 30% — Điều 98 k.2 [N2], Điều 106 [N10]
GIA_DIEN = dict(cao=3640, bt=1987, thap=1300)   # đ/kWh dưới 6 kV — 04 [27]; khung giờ 04 [31]
GIO_CAO = [(9.5, 11.5), (17, 20)]               # giờ cao điểm thứ Hai–thứ Bảy — 04 mục 2
GIO_BT = [(4, 9.5), (11.5, 17), (20, 22)]        # giờ bình thường; còn lại 22h–4h là thấp điểm
CA2_NHO = 10                          # ca 2 ≤ 10 người: 1 thợ kiêm phụ trách ca (phụ cấp), không thuê trưởng ca 13 tr cho ca 5,5 giờ — người dùng 26/10
PHU_CAP_PHU_TRACH = 1.5e6             # = tổ trưởng 13 tr − thợ 11,5 tr — Giả định (như LUONG['to_truong'])
NUT = ['cat', 'dot', 'chan', 'phosphat', 'son']   # trạm máy đắt được chạy ca 2 bán phần (lò đi theo sơn) — Giả định
CAU_HINH_CHOT = dict(N=31, pa='S3-5', cho2=('dot', 'chan', 'son'))   # N = tủ thực/ngày (50 tủ quy đổi 6N ÷ 1,61); chốt 20/10, N thực 26/10 — 00 mục "★ QUY MÔ CHỐT", 06 mục 0.4

# --- Trạm: phút/tủ, phút cố định/máy/ca (03 mục 3–4); giá, kW, hệ số tải, năm KH (04 mục 3, 6) ---
# diện tích chỗ đặt máy + thao tác + hàng chờ sát máy (m²): Giả định, hiệu chỉnh về 1.600 m² xưởng (HoSo mục 5)
TRAM = {
    'cat':      dict(ten='Cắt tấm', p=14, cd=10, gia=350e6, kwh20=468, nam=10, min=1, dt=60, nhom='CNC'),
    'dot':      dict(ten='Đột CNC', p=16, cd=20, gia=1800e6, kwh20=508, nam=10, min=1, dt=70, nhom='CNC'),
    'chan':     dict(ten='Chấn CNC', p=24, cd=40, gia=450e6, kwh20=876, nam=10, min=2, dt=30, nhom='CNC'),
    'han_diem': dict(ten='Hàn điểm', p=13, cd=10, gia=33.5e6, kwh20=260, nam=8, min=1, dt=25, nhom='HAN'),
    'mig':      dict(ten='Hàn MIG', p=21, cd=10, gia=33.8e6, kwh20=524, nam=3, min=1, dt=35, nhom='HAN'),
    'phosphat': dict(ten='Tẩy dầu–phosphat', me=2, nhip=10, me_dau=27, gia=150e6, kwh20=2683, nam=8, min=1, dt=90, nhom='SON'),
    'son':      dict(ten='Buồng phun sơn', p=17, cd=60, gia=150e6, kwh20=741, nam=10, min=1, dt=40, nhom='SON'),
    'lo':       dict(ten='Lò sấy gas', me=4, nhip=30, me_dau=30, gia=150e6, kwh20=286, nam=10, min=1, dt=60, nhom='SON'),
    'lap':      dict(ten='Bàn lắp ráp', p=28, cd=0, gia=15e6, kwh20=42, nam=3, min=1, dt=40, nhom='LAP'),
}
GIA_CHAN_LON = 925e6                  # chấn 110 t (máy chấn đầu tiên) — 04 ③a; các máy sau là 30 t 450 tr (04 ③b)
DT_CHAN_LON = 45                      # m² — Giả định
HT = dict(cat=1, dot=1, chan=2, han_diem=1, mig=2, phosphat=1, son=1, lo=1, lap=2)   # bộ máy hiện trạng — 04, HoSo mục 6

# --- Công lao động chi tiết/tủ (phút) — 03 mục 3 trừ dòng ghi Giả định ---
PHU_CAT = 14            # phụ đưa tấm cùng thợ cắt (cắt 2 người) — 03 ②
PHU_CHAN = 4.5          # đỡ phôi dài H01+L01 = (180+90) s — 03 ④ (Tính)
MAI = 8                 # mài — 03 ⑦
PHUN = 15               # phun thân 9 + cánh 6 — 03 ⑨ ; treo/gỡ 2 phút do phụ
TREO = 2                # 03 ⑨
VE_SINH_BUONG = 30      # vệ sinh buồng/ca — 03 ⑨
LO_PHUT_ME = 6          # đẩy xe vào/ra, canh nhiệt mỗi mẻ — Giả định
LO_CO_DINH = 30         # canh mẻ cuối sau khi phun xong — 03 ⑨
PHOS_HOA_CHAT = 30      # pha, đo nồng độ hóa chất/ca — Giả định (04 ⑥ "đo nồng độ, châm hóa chất")
RAO = 20                # để ráo + thổi khí sau phosphat — 03 ⑧
LAP_THO = 14            # tán 6 + chỉnh 3 + khóa 3 + thử 2 — 03 ⑩
LAP_PHU = 12            # chân 2 + nhãn 2 + đóng gói 8 — 03 ⑩ (quản đốc kiểm 2' tính cho gián tiếp)
CHUYEN = 10             # chuyển hàng 7 khâu 7' + nhập kho TP 0,5' + bốc lên xe 2,5' — Giả định
NHAN_THEP = 20          # dỡ kiện thép/ngày — Giả định

# --- Lương tháng (đ) — 07 mục 1.2 ---
LUONG = {
    'CNC': 11.5e6, 'HAN': 420e3 * 26, 'SON': 11.0e6, 'LAP': 9.5e6, 'LDPT': 7.5e6, 'DANANG': 11.5e6,
    'giam_doc': 30e6, 'quan_doc': 18e6, 'to_truong': 13e6, 'kinh_doanh': 14e6, 'ke_toan_th': 12e6,
    'ke_toan_mua': 11.6e6, 'ke_toan_1': 13e6, 'hcns': 9.5e6, 'thu_kho': 9.5e6, 'lai_xe': 10e6,
    'ky_thuat': 17e6, 'bao_tri': 10.2e6, 'bao_ve': 7.5e6, 'tap_vu': 6e6,
}
# tổ trưởng 13 tr = thợ 11,5 + trách nhiệm 1,5 (Giả định); kế toán 1 người kiêm mua + chấm công 13 tr (Giả định)
HOA_HONG_KD = 6e6        # phần hoa hồng không đóng BH — 07 mục 2.2
BH_DN = 0.215            # 07 mục 2.1
CONG_DOAN = 0.02         # 07 mục 2.1
AN_CA = 25e3             # đ/người/ngày — 07 mục 1.2 (Giả định)
TAM_KIEM_SOAT = 15       # người trực tiếp/1 người giám sát tuyến đầu — allaboutlean [N6] (Nhật 3–15)
GIO_KD_DON = {'le': 1, 'du_an': 16, 'dai_ly': 2}   # giờ/đơn — Giả định
CO_DON = {'le': 3, 'du_an': 100, 'dai_ly': 24}     # tủ/đơn — Giả định (dự án 100: 07 mục 7.2; đại lý = 1 chuyến xe 24 tủ, 05)
GIO_KD_THANG = 80        # giờ/người/tháng dành cho đơn (còn lại tìm khách) — Giả định
NGUONG_HCNS = 30         # từ 30 người có HCNS riêng — [N7] 1,5–4,5 HR/100 người; ~50 người nên có HR riêng
CHUYEN_XE = 24           # tủ/chuyến xe 2,5 t — 05 mục 4.2
CHUYEN_NGAY_XE = 2.5     # chuyến/xe/ngày nội vùng (~60 km khứ hồi) — Giả định

# --- Giá bán — 07 mục 5.1 ---
GIA_NIEM_YET = 2.28e6
CO_CAU = [(0.30, 0.96), (0.40, 0.90), (0.30, 0.84)]   # lẻ ~96% / dự án −10% / đại lý −16% (26/10); bình quân 0,90 niêm yết CKKLT ≈ TY_LE_GIA_BAN 6N — chỉ để tách giá theo kênh
TY_LE_GIA_BAN = {'6N': 0.88, '2K': 0.85, '18N': 0.85}   # giá bán bình quân / niêm yết Hòa Phát — BucTranh mục 1, 2 (chốt 26/10; 13 G2)
THUE_TNDN = 0.17         # doanh thu 3–50 tỷ — 07 mục 6.1; ≤ 3 tỷ: 15%

# --- Vật tư/tủ (đ) — KỊCH BẢN "GIÁ LẺ" (số cũ, giữ nguyên): thép theo 02, còn lại theo 05 ---
VAT_TU_LE = [
    ('Thép tấm SPCC 0,6 × 1220 × 2440', 2 * 14.02, 'kg', 22500, '02 mục 6.2 (2 tấm = 28,04 kg); giá 05'),
    ('Khóa locker tay nắm', 6, 'bộ', 65000, '05 mục 1.2'),
    ('Bản lề âm', 12, 'cái', 5000, '05 (Giả định)'),
    ('Tai khóa móc (cặp)', 6, 'cặp', 5000, 'Giả định — 05 chưa có giá'),
    ('Chân cao su M6', 4, 'bộ', 8000, '05 (Giả định)'),
    ('Đinh rút Ø4', 36, 'cái', 150, 'định mức 02; giá Giả định'),
    ('Nhãn tên cánh', 6, 'cái', 500, 'Giả định'),
    ('Bột sơn tĩnh điện', 1.2, 'kg', 90000, '02, 05'),
    ('Dây hàn MIG 0,8', 0.03, 'kg', 78000, 'định mức 02; giá 05'),
    ('Thùng carton 5 lớp', 1, 'thùng', 56000, '05 (Tính)'),
    ('Góc xốp + màng PE', 1, 'bộ', 12200, 'Giả định: 8 × 1.000 + 0,105 kg × 40.000'),
    ('Tem, hướng dẫn, phiếu BH', 1, 'bộ', 3000, 'Giả định'),
    ('Tiêu hao: hóa chất, CO₂, đá mài, găng', 1, 'tủ', 15e6 / 510, '07 mục 4.4 (15 tr/510 tủ)'),
]

# --- KỊCH BẢN "GIÁ SỈ" — tra 20/10/2026; [Nn] = mục Nguồn của 06 ---
TY_GIA = 26170                 # đ/USD, Vietcombank bán ra 05/10/2026 [N16]
THEP_CUON = 21000              # đ/kg cuộn cán nguội Hòa Phát 0,5 và 0,8 mm, chưa VAT, chưa cắt, chưa chở [N11]
PHI_CAT_TAM = 300              # đ/kg cắt tấm theo chiều dài, tôn 0,8 mm (0,6 mm chưa có giá, lấy như 0,8) [N12]
PHI_XE_BANG = 600              # đ/kg xẻ băng, bậc 20–100 t: 450–600 nghìn đ/t, lấy mức trên [N13]
VC_THEP = 1000                 # đ/kg chành xe TP.HCM → Đà Nẵng, hàng > 5 t: 800–1.600 đ/kg [N14]; lấy 1.000: Giả định
GIA_THEP_TAM_SI = THEP_CUON + PHI_CAT_TAM + VC_THEP                  # 22.300 đ/kg tấm 1220×2440 — Tính
GIA_THEP_KHO_SI = THEP_CUON + PHI_XE_BANG + PHI_CAT_TAM + VC_THEP    # 22.900 đ/kg phôi cắt đúng khổ — Tính
KG_THEP_KHO = 22.13 * 1.02     # 02 mục 6.3: 4,70 m² × 4,71 kg/m², + 2% đầu cuộn, biên (Giả định trong khoảng 1–3%)
KHOA_SI = 45000                # khóa locker nội địa 45.000 đ chưa VAT, "ưu tiên sỉ" [N27]; nhập TQ về ≈ 54.000 (Tính, 06) nên không nhập
VAT_TU_SI = [
    ('Thép tấm SPCC 0,6 × 1220 × 2440', 2 * 14.02, 'kg', GIA_THEP_TAM_SI, 'cuộn [N11] + cắt tấm [N12] + chở [N14]'),
    ('Khóa locker tay nắm', 6, 'bộ', KHOA_SI, '[N27]; nhập khẩu đắt hơn [N18], [N17], [N20]'),
    ('Bản lề âm', 12, 'cái', 3500, 'Giả định: bản lề lá Vinahardware 2.640–4.200 đ [N22]'),
    ('Tai khóa móc (cặp)', 6, 'cặp', 3000, 'Giả định — chưa có nguồn'),
    ('Chân cao su M6', 4, 'bộ', 5000, 'Giả định: nhập 0,10–0,20 USD MOQ 1.000 [N21]; lẻ 8.910 (05 [17])'),
    ('Đinh rút Ø4', 36, 'cái', 150, 'giữ như giá lẻ — Giả định'),
    ('Nhãn tên cánh', 6, 'cái', 500, 'giữ — Giả định'),
    ('Bột sơn tĩnh điện', 1.2, 'kg', 70000, 'Đại Phú "từ 70.000 đ/kg tùy số lượng" [N23]'),
    ('Dây hàn MIG 0,8', 0.03, 'kg', 78000, 'giữ — 05'),
    ('Thùng carton 5 lớp', 1, 'thùng', 56000 * 0.88, 'Tính: bậc > 1.000 thùng rẻ hơn bậc < 500 khoảng 11–14% [N25]'),
    ('Góc xốp + màng PE', 1, 'bộ', 12200, 'giữ — Giả định'),
    ('Tem, hướng dẫn, phiếu BH', 1, 'bộ', 3000, 'giữ — Giả định'),
    ('Tiêu hao: hóa chất, CO₂, đá mài, găng', 1, 'tủ', 15e6 / 510, 'giữ — 07 mục 4.4'),
]
VAT_TU_SI_KHO = [('Thép SPCC 0,6 cắt đúng khổ từ cuộn', KG_THEP_KHO, 'kg', GIA_THEP_KHO_SI,
                  '02 mục 6.3; cuộn [N11] + xẻ băng [N13] + cắt [N12] + chở [N14]')] + VAT_TU_SI[1:]
KICH_BAN = [('Giá lẻ (cũ)', VAT_TU_LE), ('Giá sỉ — thép tấm 1220×2440 (bỏ 26/10: hao hụt 22% không khớp thực tế)', VAT_TU_SI),
            ('Giá sỉ — thép cắt đúng khổ (HIỆN TRẠNG từ 26/10)', VAT_TU_SI_KHO)]
VAT_TU = VAT_TU_SI_KHO         # hiện trạng chốt lại 26/10 (doanh nghiệp đã đặt cắt theo quy cách); đổi bằng dung_vat_tu()
P_CAT_TAM, PHU_CAT_TAM = 14, 14   # phút/tủ trạm cắt khi tự cắt tấm nguyên khổ — 03 ②
P_CAT_SAN, PHU_CAT_SAN = 2, 2     # phôi đã cắt sẵn từ NCC: chỉ cắt lại phôi lỗi, chi tiết nhỏ — Giả định 26/10
GAS_KG_TU = 305 / 520          # kg/tủ — 04 mục 6 (305 kg/tháng ở 20 tủ × 26)
GIA_GAS = 49000                # đ/kg — 04 mục 2
KWH20_PHU_TRO = dict(nen_khi=858, cau_truc=57, mai=56)   # 04 mục 6
PHOS_NHIET = 65               # °C bể phosphat — 03 [6] Henkel 60–71 °C (04 giả định 40 °C)
T_MOI_TRUONG = 28              # °C nước ban đầu — 04 ⑥
PHOS_KWH_THEM = 12 * 0.5 * 8 * NGAY_THANG * ((PHOS_NHIET - T_MOI_TRUONG) / (40 - T_MOI_TRUONG) - 1)  # điện trở 12 kW × 0,5 (04); nhiệt mất ∝ ΔT — Giả định
CHIEU_SANG_W_M2 = 10           # 07 mục 4.2 (16 kW/1.600 m², Giả định)
VAN_PHONG_KW = 10.5            # 07 mục 4.2 (15 kW × 70%, Giả định)

# --- Phụ trợ, tài sản khác (đ, năm KH) ---
PHU_TRO = [('Máy nén khí + bình + sấy', 51.5e6, 8), ('Cầu trục 3 t', 185e6, 10), ('Xe nâng tay ×2', 9.86e6, 3),
           ('Máy mài ×3', 4.08e6, 3), ('Cân bàn', 1.23e6, 3)]   # 04 mục 4
XE_DAY = 3e6                   # đ/xe, 4 xe ở 20 tủ — 04 mục 4
XE_TAI = 600e6; NAM_XE = 8     # 07 mục 4.3 (Giả định)
IT_VP = 150e6; NAM_IT = 3      # 07 mục 4.3 (Giả định)
CAI_TAO_M2 = 250e3             # đ/m² xưởng: nền, lối đi, chiếu sáng — Giả định, chưa có nguồn
DIEN_3PHA_KW = 1.5e6           # đ/kW đặt: tủ điện, cáp tới máy — Giả định, chưa có nguồn
NAM_CAI_TAO = 5                # theo hợp đồng thuê 5 năm — Giả định
XLNT = 300e6                   # xử lý nước thải phosphat/dây chuyền — Giả định, chưa có báo giá (04 mục 10 #15)
BAO_TRI = 0.03                 # %/năm nguyên giá — 04 mục 2

# --- Mặt bằng — 07 mục 4.4, HoSo mục 5, 05 mục 3.3, 4.2 ---
GIA_THUE = 60000               # đ/m²/tháng — 07 [25]
XUONG_HIEN_TRANG = 1600; KHO = 300; VAN_PHONG = 300
DT_CO_DINH = 30 + 15           # góc bảo trì + phòng quản đốc — Giả định
DT_WIP_TU = 0.5                # m²/tủ chờ gối đầu 1 ngày — Giả định
COC_THANG = 3                  # tháng tiền thuê đặt cọc — [N8] tin cho thuê KCN (2–6 tháng)

# --- Chi phí khác — 07 mục 4.4 ---
QUAN_LY = 1.2e6 + 0.76e6 + 0.18e6 + 0.1e6 + 2e6    # internet + 4G, MISA, HĐĐT, chữ ký số, VPP (27/10: không có IT thuê ngoài)
NUOC_20 = 3e6
XANG_CHUYEN = 60 * 0.12 * 29120   # 60 km × 12 L/100 km × 29.120 đ/L — 07
THUE_XE_CHUYEN = 3e6; TY_LE_THUE_XE = 4 / 26     # 07: 4/26 chuyến thuê ngoài
CAU_DUONG_XE = 2e6
BAO_HANH_TU = 2e6 / 510
QUANG_CAO_KD = 5e6             # 10 tr cho 2 nhân viên KD — 07 (Giả định)

# --- Vốn lưu động, khởi động, chiết khấu ---
DIO_THEP = (1890 + 3000 / 2) / 478.6     # ngày: (tồn an toàn + Q/2)/nhu cầu ngày — 05 mục 6 (Tính)
DIO_KHAC = 13 + 5                        # mua 1 lần/tháng (bình quân 13 ngày) + an toàn 5 — Giả định (05 mục 1.4)
DPO_THEP = 11; DPO_KHAC = 30             # 05 mục 2 (7–15 ngày; 30 ngày)
WIP_NGAY = 2                             # gối đầu hàn–sơn 1 ngày (03 mục 5) + 1 ngày trong chuyền — Giả định
DSO = 0.4 * 0.7 * 22.5 + 0.3 * 30        # dự án 70% sau 15–30 ngày, đại lý 30 ngày, lẻ trả ngay — 07 mục 7.1
TRE_LUONG = 30                           # ngày: làm tháng này, trả ngày 15 tháng sau (bình quân 15 + 15) — giữ chân thợ, người dùng chốt 26/10
# tồn thành phẩm: xem ton_tp_chi_tiet() — 6N: max(100, 5 ngày) (giao ngay 1 đơn 100 tủ), 18N: 2 ngày — Giả định
SUC_CHUA_KHO_TP = 408                    # tủ — 05 mục 4.2
KHOI_DONG = [0.5, 0.5, 0.75, 0.75]       # sản lượng tháng 1–4 so với mức đích — Giả định (đề bài gợi ý 50→75→100%)
THANG_0_VAT_TU = 0.10                    # tháng chạy thử: vật tư bỏ đi = 10% sản lượng — Giả định
LAI_VAY = 0.0922                         # VIB bình quân 09/2026 — 07 [10]
LAI_TIET_KIEM = 0.059                    # 12 tháng Big4, 01/10/2026 — [N9]
NAM_DU_AN = 10

# --- Cơ cấu 2 mẫu: bình quân trọng số theo SỐ TỦ, gán vào TRAM/hằng phút bởi ap_dung_co_cau() — 08 ---
# Mẫu 2 đổi được: MAU_2 (08 mục C — lỗ ở giá Hòa Phát, bỏ 26/10) hoặc '2K' (08 phụ lục E — mẫu dự án khu công nghiệp)
MAU_2 = '2K'
SP2 = {
    MAU_2: dict(HE=3.04, KG_THEP=60.71, VT_KHAC=2844500 - 1390200, GIA=4.655e6, GAS=4 / 3, DT_WIP=1.2, THE_TICH=2.46,
                TON=2, M2_NEN=0.42,
                TH=dict(dot=47, chan=71, han_diem=45, mig=63, lap=65, PHU_CAT=6, P_CAT=6, PHU_CHAN=13.5, MAI=20, PHUN=43, TREO=4,
                        LAP_THO=42, LAP_PHU=19, CHUYEN=24, ME_PHOS=1, ME_LO=3)),   # 08 C.2–C.6 (Giả định thời gian)
    '2K': dict(HE=0.76, KG_THEP=20.58, VT_KHAC=751000 - 471364, GIA=1.822e6, GAS=1.0, DT_WIP=0.5, THE_TICH=1.0,
               TON=1, M2_NEN=0.17,
               TH=dict(dot=11, chan=16, han_diem=11, mig=16, lap=22, PHU_CAT=1.3, P_CAT=1.3, PHU_CHAN=4.5, MAI=6, PHUN=14, TREO=2,
                       LAP_THO=12, LAP_PHU=10, CHUYEN=10, ME_PHOS=2, ME_LO=4)),   # 08 phụ lục E; cắt ∝ 10/16 chi tiết, MAI ∝ MIG — Giả định
}
CO_CAU_SP = {'6N': 0.8, MAU_2: 0.2}   # theo số tủ — 12 mục 4.1: làm sẵn (6N) 80% / dự án KCN làm theo đơn (2K) 20% — Giả định
_S2 = SP2[MAU_2]
HE_QUY_DOI_M2 = _S2['HE']             # 1 tủ mẫu 2 = ? tủ quy đổi 6N, theo trạm nút thắt
N_QUY_DOI = 50                        # năng lực chốt, tủ quy đổi 6N/ngày — 00 "QUY MÔ CHỐT"
TH2 = _S2['TH']
KG_THEP_M2 = _S2['KG_THEP']
VAT_TU_M2_KHAC = _S2['VT_KHAC']
GIA_NIEM_YET_M2 = _S2['GIA']
GAS_HE_SO_M2 = _S2['GAS']
DT_WIP_M2 = _S2['DT_WIP']
THE_TICH_M2 = _S2['THE_TICH']
TON_NGAY = {'6N': 5, MAU_2: _S2['TON']}        # ngày tồn thành phẩm: 6N bán đều trữ 5; 18N làm theo đợt trữ 2 — 00, 08 C.7 (Giả định)
M2_NEN_TU = {'6N': 0.17, MAU_2: _S2['M2_NEN']} # m² nền/tủ thành phẩm xếp 1 tầng — 08 C.7 (Tính 0,378×0,45; 0,915×0,457), Giả định xếp 1 tầng
KHO_TP_M2 = 150                       # m² kho thành phẩm — HoSo mục 5 (sơ đồ thô)
SAN_BAI_M2 = 1000                     # m² sân bãi thuê riêng — 10 mục 2, HoSo mục 5 (Giả định)
GIA_SAN_BAI = 30000                   # đ/m²/tháng — 10 mục 2 (Giả định: nửa đơn giá sàn)

# ============================ MÔ HÌNH ============================
_GOC6 = dict(PHU_CHAN=PHU_CHAN, MAI=MAI, PHUN=PHUN, TREO=TREO, LAP_THO=LAP_THO, LAP_PHU=LAP_PHU, CHUYEN=CHUYEN,
             CHUYEN_XE=CHUYEN_XE, dot=TRAM['dot']['p'], chan=TRAM['chan']['p'], han_diem=TRAM['han_diem']['p'],
             mig=TRAM['mig']['p'], lap=TRAM['lap']['p'], ME_PHOS=TRAM['phosphat']['me'], ME_LO=TRAM['lo']['me'])   # thông số 6N gốc
W6, W2, GAS_BQ, DT_WIP_BQ = 1.0, 0.0, GAS_KG_TU, DT_WIP_TU


def _tb(a6, a18):
    return W6 * a6 + W2 * a18


def _hm(a6, a18):
    # bình quân điều hòa theo số tủ: đại lượng "tủ/mẻ", "tủ/xe" (mẻ/tủ cộng được)
    return a6 if W2 == 0 else 1 / (W6 / a6 + W2 / a18)


def ap_dung_co_cau():
    global W6, W2, GAS_BQ, DT_WIP_BQ, PHU_CHAN, MAI, PHUN, TREO, LAP_THO, LAP_PHU, CHUYEN, CHUYEN_XE, PHU_CAT
    tong_w = sum(CO_CAU_SP.values())
    W6, W2 = CO_CAU_SP['6N'] / tong_w, CO_CAU_SP[MAU_2] / tong_w
    g, h = _GOC6, TH2
    for k in ('dot', 'chan', 'han_diem', 'mig', 'lap'):
        TRAM[k]['p'] = _tb(g[k], h[k])
    san = VAT_TU is VAT_TU_SI_KHO
    TRAM['cat']['p'] = _tb(P_CAT_SAN, h['P_CAT']) if san else _tb(P_CAT_TAM, P_CAT_TAM * 3)   # tự cắt tấm: 18N ×3 — Giả định
    PHU_CAT = _tb(PHU_CAT_SAN, h['PHU_CAT']) if san else _tb(PHU_CAT_TAM, PHU_CAT_TAM * 3)
    PHU_CHAN, MAI, PHUN, TREO = (_tb(g[x], h[x]) for x in ('PHU_CHAN', 'MAI', 'PHUN', 'TREO'))
    LAP_THO, LAP_PHU, CHUYEN = (_tb(g[x], h[x]) for x in ('LAP_THO', 'LAP_PHU', 'CHUYEN'))
    TRAM['son']['p'] = PHUN + TREO
    TRAM['phosphat']['me'] = _hm(g['ME_PHOS'], h['ME_PHOS'])
    TRAM['lo']['me'] = _hm(g['ME_LO'], h['ME_LO'])
    CHUYEN_XE = _hm(g['CHUYEN_XE'], g['CHUYEN_XE'] / THE_TICH_M2)
    GAS_BQ = GAS_KG_TU * _tb(1.0, GAS_HE_SO_M2)
    DT_WIP_BQ = _tb(DT_WIP_TU, DT_WIP_M2)


def dung_vat_tu(ds):
    global VAT_TU, PHU_CAT
    VAT_TU = ds
    san = ds is VAT_TU_SI_KHO
    TRAM['cat']['p'] = P_CAT_SAN if san else P_CAT_TAM
    PHU_CAT = PHU_CAT_SAN if san else PHU_CAT_TAM
    ap_dung_co_cau()


class co_cau_tam:
    """Đổi tạm cơ cấu: with co_cau_tam({'6N': 1, MAU_2: 0}): ..."""
    def __init__(self, cc):
        self.cc = cc

    def __enter__(self):
        self.cu = dict(CO_CAU_SP)
        CO_CAU_SP.update(self.cc)
        ap_dung_co_cau()

    def __exit__(self, *a):
        CO_CAU_SP.update(self.cu)
        ap_dung_co_cau()


def quy_doi(N):
    return N * (W6 + W2 * HE_QUY_DOI_M2)


def nhan_n(N):
    return f'{N} tủ thực (≈ {quy_doi(N):.0f} quy đổi 6N)'


def n_thuc_tu_quy_doi(nqd):
    return nqd / (W6 + W2 * HE_QUY_DOI_M2)


def ton_tp_chi_tiet(N):
    n6, n2 = N * W6, N * W2
    return {'6N': max(100, TON_NGAY['6N'] * n6) if n6 > 0 else 0.0, MAU_2: TON_NGAY[MAU_2] * n2}


def TON_TP(N):
    return sum(ton_tp_chi_tiet(N).values())


def gia_binh_quan(k_gia=1.0):
    return _tb(TY_LE_GIA_BAN['6N'] * GIA_NIEM_YET, TY_LE_GIA_BAN[MAU_2] * GIA_NIEM_YET_M2) * k_gia


def vat_tu_mau(k_thep=1.0, thay=None):
    """(đ/tủ 6N, đ/tủ 18N). 18N: thép = kg 18N × giá thép của kịch bản, phần còn lại cố định."""
    tong = 0
    for ten, sl, dv, gia, cc in VAT_TU:
        if thay and ten in thay:
            sl, gia = thay[ten]
        tong += sl * gia * (k_thep if ten.startswith('Thép') else 1)
    kg2 = VAT_TU[0][1] * KG_THEP_M2 / KG_THEP_KHO
    return tong, kg2 * VAT_TU[0][3] * k_thep + VAT_TU_M2_KHAC


def vat_tu_tu(k_thep=1.0, thay=None):
    v6, v2 = vat_tu_mau(k_thep, thay)
    return W6 * v6 + W2 * v2


def tai_tram(k, n, m, so_ca=1, kp=1.0):
    t = TRAM[k]
    if 'me' in t:
        per = n / m
        if per <= 0:
            return 0.0
        if k == 'phosphat':
            return m * (t['nhip'] * math.ceil(per / t['me'] - 1e-9) + t['me_dau'])
        return m * t['nhip'] * math.ceil(per / t['me'] - 1e-9)
    return t['p'] * kp * n + t['cd'] * m * so_ca


def don_vi_mot_ca(k, m, cap, kp=1.0):
    t = TRAM[k]
    if k == 'phosphat':
        return m * t['me'] * math.floor((cap - t['me_dau']) / t['nhip'] + 1e-9)
    if k == 'lo':
        return m * t['me'] * math.floor(cap / t['nhip'] + 1e-9)
    return m * (cap - t['cd']) / (t['p'] * kp)


def gia_may(k, m):
    if k == 'chan':
        return GIA_CHAN_LON + (m - 1) * TRAM[k]['gia']
    return m * TRAM[k]['gia']


def dt_may(k, m):
    if k == 'chan':
        return DT_CHAN_LON + (m - 1) * TRAM[k]['dt']
    return m * TRAM[k]['dt']


dung_vat_tu(VAT_TU)
CAU_HINH_CHOT['N'] = round(n_thuc_tu_quy_doi(N_QUY_DOI), 1)   # N thực theo cơ cấu
HE_SO_DT = (XUONG_HIEN_TRANG - KHO) / (sum(dt_may(k, m) for k, m in HT.items()) + 15 + DT_CO_DINH + DT_WIP_TU * 20)


def _giao(a, b, c, d):
    return max(0.0, min(b, d) - max(a, c))


def gio_txt(h):
    return f'{int(h) % 24:02d}:{int(round((h % 1) * 60)):02d}'


def ca(bd, kt, trua=None):
    """Một ca: giờ bắt đầu/kết thúc (giờ thập phân, qua nửa đêm thì > 24); trua = nghỉ trưa ngoài giờ làm."""
    tr_ = trua or (0.0, 0.0)
    L = kt - bd - (tr_[1] - tr_[0])
    dem = _giao(bd, kt, 22, 30)
    # ca liên tục ≥ 6 giờ: nghỉ 30' (ca đêm 45') tính vào giờ làm — Điều 109 [N3]; 20' chuẩn bị/dọn và 85% như 03 mục 4
    nghi = 0 if trua else ((45 if dem > 0 else 30) if L >= 6 else 0)
    gio = {}
    for loai, ds in (('cao', GIO_CAO), ('bt', GIO_BT)):
        gio[loai] = sum(_giao(bd, kt, a, b) - _giao(tr_[0], tr_[1], a, b) for a, b in ds)
    thap = L - gio['cao'] - gio['bt']
    gia = (gio['cao'] * GIA_DIEN['cao'] + gio['bt'] * GIA_DIEN['bt'] + thap * GIA_DIEN['thap']) / L
    return dict(ten=f'{gio_txt(bd)}–{gio_txt(kt)}', L=L, cap=(L * 60 - nghi - 20) * 0.85, pmin=PHUT_MIN_NGUOI * L / 8,
                hs_luong=L / 8 + PHU_CAP_DEM * dem / 8, gia_dien=gia, dem=dem, cao=gio['cao'])


CA_HC = ca(7.5, 16.5, (11.5, 12.5))
# kieu: '1ca' · 'du' = cả chuyền chạy 2 ca · 'nut' = chỉ trạm nút thắt chạy ca 2 (ca 2 thuê lao động không trọn thời gian nếu ca < 8 giờ)
PA = {
    'S1': dict(ten='S1 · 1 ca 07:30–16:30', ca=[CA_HC], kieu='1ca'),
    'S2': dict(ten='S2 · 2 ca cả chuyền 06–14 / 14–22', ca=[ca(6, 14), ca(14, 22)], kieu='du'),
    'S2d': dict(ten='S2đ · 2 ca cả chuyền 07:30–16:30 / 16:30–00:30', ca=[CA_HC, ca(16.5, 24.5)], kieu='du'),
    'S3-4': dict(ten='S3 · ca 2 bán phần 16:30–20:30 (4 giờ)', ca=[CA_HC, ca(16.5, 20.5)], kieu='nut'),
    'S3-5': dict(ten='S3 · ca 2 bán phần 16:30–22:00 (5,5 giờ)', ca=[CA_HC, ca(16.5, 22)], kieu='nut'),
    'S3-8d': dict(ten='S3 · ca 2 bán phần 16:30–00:30 (8 giờ, 2,5 giờ đêm)', ca=[CA_HC, ca(16.5, 24.5)], kieu='nut'),
    'S3-8': dict(ten='S3 · ca 1 06–14, ca 2 bán phần 14–22', ca=[ca(6, 14), ca(14, 22)], kieu='nut'),
}


def chon_may(N, pa, cho2=(), kp=1.0):
    """{trạm: dict(m, dv=[tủ ca 1, tủ ca 2])}. Không tăng ca; thiếu năng lực thì chạy ca 2 (nếu được) hoặc thêm máy."""
    cas = PA[pa]['ca']
    c1 = cas[0]['cap']
    c2 = cas[1]['cap'] if len(cas) > 1 else 0.0
    du = PA[pa]['kieu'] == 'du'
    kq = {}
    for k in TRAM:
        if k == 'lo':
            continue
        hai = c2 > 0 and (du or k in cho2)
        m = TRAM[k]['min']
        while True:
            u1 = don_vi_mot_ca(k, m, c1, kp)
            if N <= u1 + 1e-9 and not du:
                kq[k] = dict(m=m, dv=[N, 0.0]); break
            if hai:
                u2 = don_vi_mot_ca(k, m, c2, kp)
                if N <= u1 + u2 + 1e-9:
                    n1 = N * u1 / (u1 + u2)   # chia theo năng lực để hai ca cùng mức tải
                    kq[k] = dict(m=m, dv=[n1, N - n1]); break
            m += 1
    s = kq['son']
    m = 1
    while any(tai_tram('lo', n, m) > m * cas[i]['cap'] + 1e-9 for i, n in enumerate(s['dv']) if n > 0):
        m += 1
    kq['lo'] = dict(m=m, dv=list(s['dv']))
    return kq


def may_can(k, n, m_max, cap, kp=1.0):
    # số máy phải chạy ở ca 2 (ít nhất có thể, mỗi máy cộng thêm phút cố định)
    m = 1
    while m < m_max and tai_tram(k, n, m, 1, kp) > m * cap + 1e-9:
        m += 1
    return m


def viec_theo_ca(N, may, cas, kp=1.0):
    """Danh sách việc (nhóm, loại, tên, trạm, phút) cho từng ca."""
    ca_ = [[] for _ in cas]
    tong_dv = sum(sum(v['dv']) for v in may.values())
    for i, c in enumerate(cas):
        def them(nhom, loai, ten, tram, phut):
            if phut > 0.01:
                ca_[i].append([nhom, loai, ten, tram, phut])
        for k, v in may.items():
            n = v['dv'][i]
            if n <= 0:
                continue
            t = TRAM[k]
            m_ca = v['m'] if i == 0 else may_can(k, n, v['m'], c['cap'], kp)
            tai = tai_tram(k, n, m_ca, 1, kp)
            if k == 'cat':
                them('CNC', 'tho', 'Cắt tấm (đứng máy)', k, tai)
                them('CNC', 'phu', 'Phụ cắt (đưa tấm, xếp phôi)', k, PHU_CAT * kp * n)
            elif k == 'dot':
                them('CNC', 'tho', 'Đột CNC', k, tai)
            elif k == 'chan':
                them('CNC', 'tho', 'Chấn CNC', k, tai)
                them('CNC', 'phu', 'Đỡ phôi dài máy chấn 110 t', k, PHU_CHAN * kp * n)
            elif k == 'han_diem':
                them('HAN', 'tho', 'Hàn điểm', k, tai)
            elif k == 'mig':
                them('HAN', 'tho', 'Hàn MIG', k, tai)
                them('HAN', 'phu', 'Mài mối hàn, bavia', 'mai', MAI * kp * n)
            elif k == 'phosphat':
                them('SON', 'tho', 'Vận hành dây phosphat + pha hóa chất', k, tai + PHOS_HOA_CHAT * m_ca)
                them('SON', 'phu', 'Móc giỏ, nhúng bể phosphat', k, tai)
            elif k == 'son':
                them('SON', 'tho', 'Phun sơn + vệ sinh buồng', k, PHUN * kp * n + VE_SINH_BUONG * m_ca)
                them('SON', 'phu', 'Treo/gỡ hàng ở buồng sơn', k, TREO * kp * n)
            elif k == 'lo':
                so_me = math.ceil(n / t['me'] - 1e-9)
                them('SON', 'tho', 'Đẩy xe, canh lò sấy', k, LO_PHUT_ME * so_me + LO_CO_DINH * m_ca)
            elif k == 'lap':
                them('LAP', 'tho', 'Lắp ráp (tán, chỉnh cánh, khóa)', k, LAP_THO * kp * n)
                them('LAP', 'phu', 'Vặn chân, dán nhãn, đóng gói', k, LAP_PHU * kp * n)
        ty = sum(v['dv'][i] for v in may.values()) / tong_dv
        them('CHUNG', 'phu', 'Chuyển hàng giữa khâu, bốc xếp, nhận thép', 'chung',
             CHUYEN * kp * N * ty + (NHAN_THEP if i == 0 else 0))
    return ca_


def chia_deu(viec, so_nguoi, nhom, loai):
    tong = sum(v[4] for v in viec)
    muc = tong / so_nguoi
    nguoi = [dict(nhom=nhom, loai=loai, viec=[], tong=0.0) for _ in range(so_nguoi)]
    j = 0
    for v in viec:
        con = v[4]
        while con > 1e-6:
            if j >= so_nguoi - 1:
                j = so_nguoi - 1
                lay = con
            else:
                lay = min(con, muc - nguoi[j]['tong'])
            if lay <= 1e-6:
                j += 1
                continue
            nguoi[j]['viec'].append((v[2], v[3], lay))
            nguoi[j]['tong'] += lay
            con -= lay
            if nguoi[j]['tong'] >= muc - 1e-6 and j < so_nguoi - 1:
                j += 1
    return nguoi


def lay_bot(pool, phut):
    """Lấy `phut` phút từ đầu pool (cắt việc nếu cần)."""
    ra = []
    while phut > 1e-6 and pool:
        v = pool[0]
        lay = min(phut, v[4])
        ra.append([v[0], v[1], v[2], v[3], lay])
        v[4] -= lay
        phut -= lay
        if v[4] <= 1e-6:
            pool.pop(0)
    return ra


def can_bang_chuyen(viec, cap, pmin):
    """Gán việc cho từng người theo nhóm kỹ năng; thợ làm được việc phổ thông, không ngược lại."""
    nguoi, pool = [], []
    for nhom in ['CNC', 'HAN', 'SON', 'LAP']:
        tho = [v for v in viec if v[0] == nhom and v[1] == 'tho']
        phu = [list(v) for v in viec if v[0] == nhom and v[1] == 'phu']
        Tt = sum(v[4] for v in tho)
        if Tt <= 0:
            pool += phu
            continue
        nt = math.ceil(Tt / cap - 1e-9)
        Tp = sum(v[4] for v in phu)
        x = min(Tp, max(0.0, pmin * nt - Tt), cap * nt - Tt)
        nhan = tho + lay_bot(phu, x)
        nguoi += chia_deu(nhan, nt, nhom, 'tho')
        pool += phu
    pool += [list(v) for v in viec if v[0] == 'CHUNG']
    for p in nguoi:
        if p['tong'] < pmin and pool:
            for v in lay_bot(pool, pmin - p['tong']):
                p['viec'].append((v[2], v[3], v[4])); p['tong'] += v[4]
    P = sum(v[4] for v in pool)
    if P > 1e-6:
        npt = math.ceil(P / cap - 1e-9)
        if P / npt < pmin:
            du = P - cap * (npt - 1)
            ranh = sum(cap - p['tong'] for p in nguoi)
            if du <= ranh:
                for p in sorted(nguoi, key=lambda q: q['tong']):
                    if du <= 1e-6:
                        break
                    for v in lay_bot(pool, min(du, cap - p['tong'])):
                        p['viec'].append((v[2], v[3], v[4])); p['tong'] += v[4]; du -= v[4]
                npt -= 1
        if npt > 0:
            nguoi += chia_deu(pool, npt, 'LDPT', 'phu')
    return nguoi


def gian_tiep(N, nd1, nd2, so_may, so_xe, tong_truc_tiep, pa):
    cas = PA[pa]['ca']
    co2 = nd2 > 0
    L2 = cas[1]['L'] if co2 else 0
    don = {'le': 0.3 * N * NGAY_THANG / CO_DON['le'], 'du_an': 0.4 * N * NGAY_THANG / CO_DON['du_an'],
           'dai_ly': 0.3 * N * NGAY_THANG / CO_DON['dai_ly']}
    gio_kd = sum(don[x] * GIO_KD_DON[x] for x in don)
    kd = max(1, math.ceil(gio_kd / GIO_KD_THANG - 1e-9))
    giao_dich = sum(don.values()) + 15 * N / 20
    ds = [('Giám đốc', 1, 'giam_doc'), ('Quản đốc (kiêm kế hoạch SX + kiểm tra chất lượng)', 1, 'quan_doc')]
    tt1 = max(0, math.ceil(nd1 / TAM_KIEM_SOAT - 1e-9) - 1)
    if tt1:
        ds.append(('Tổ trưởng ca 1', tt1, 'to_truong'))
    pc = 0.0
    ca2_gt = []
    if co2:
        if nd2 <= CA2_NHO:
            pc = PHU_CAP_PHU_TRACH
        else:
            n = max(1, math.ceil(nd2 / TAM_KIEM_SOAT - 1e-9))
            ds.append(('Trưởng ca 2 (kiêm kiểm tra chất lượng ca 2)', n, 'to_truong'))
            ca2_gt.append(('to_truong', n))
    ds.append(('Kinh doanh', kd, 'kinh_doanh'))
    thu_kho = 1 + (1 if co2 and PA[pa]['kieu'] == 'du' else 0)
    bao_tri = max(2 if co2 and L2 >= 6 else 1, math.ceil(so_may / 15 - 1e-9))
    bao_ve = 2 if co2 else 1
    ds += [('Thủ kho', thu_kho, 'thu_kho'), ('Giao nhận – lái xe', so_xe, 'lai_xe'), ('Kỹ thuật (bản vẽ, CAM)', 1, 'ky_thuat'),
           ('Bảo trì cơ–điện', bao_tri, 'bao_tri'), ('Bảo vệ', bao_ve, 'bao_ve'), ('Tạp vụ', 1, 'tap_vu')]
    if co2:
        ca2_gt += [('thu_kho', thu_kho - 1), ('bao_tri', 1 if L2 >= 6 else 0), ('bao_ve', 1)]
    tam = tong_truc_tiep + sum(x[1] for x in ds) + 1
    if tam >= NGUONG_HCNS:
        ds.append(('Hành chính – nhân sự', 1, 'hcns'))
    if giao_dich <= 60 and tam < NGUONG_HCNS:
        ds.append(('Kế toán (kiêm mua hàng, chấm công)', 1, 'ke_toan_1'))
    elif giao_dich <= 250:
        ds += [('Kế toán tổng hợp', 1, 'ke_toan_th'), ('Kế toán kiêm mua hàng', 1, 'ke_toan_mua')]
    else:
        ds += [('Kế toán tổng hợp', 1, 'ke_toan_th'), ('Kế toán kiêm mua hàng', 2, 'ke_toan_mua')]
    return ds, dict(don=don, gio_kd=gio_kd, giao_dich=giao_dich), pc, ca2_gt


def chay(N, pa='S1', cho2=(), k_gia=1.0, k_thep=1.0, kp=1.0, thay_vt=None):
    cas = PA[pa]['ca']
    may = chon_may(N, pa, cho2, kp)
    viec = viec_theo_ca(N, may, cas, kp)
    nguoi = []
    for i, c in enumerate(cas):
        if viec[i] and sum(v[4] for v in viec[i]) > 0:
            ds = can_bang_chuyen(viec[i], c['cap'], c['pmin'])
            for p in ds:
                p['ca'] = i + 1
            nguoi += ds
    tong_phut = sum(p['tong'] for p in nguoi)
    vang = tong_phut * TY_LE_VANG
    so_dp = math.ceil(vang / cas[0]['cap'] - 1e-9) if vang > 1 else 0   # không bù vắng bằng tăng ca
    for _ in range(so_dp):
        nguoi.append(dict(nhom='DANANG', loai='tho', ca=1, tong=vang / so_dp,
                          viec=[('Làm thay người nghỉ phép/ốm (bình quân); lúc rảnh làm 5S, bảo dưỡng', '-', vang / so_dp)]))
    vi_pham = sum(1 for p in nguoi if p['nhom'] != 'DANANG' and p['tong'] < cas[p['ca'] - 1]['pmin'] - 0.5)
    nd1 = sum(1 for p in nguoi if p['ca'] == 1); nd2 = sum(1 for p in nguoi if p['ca'] == 2)
    co_ca2 = nd2 > 0
    so_may = sum(v['m'] for v in may.values())
    chuyen_ngay = N / CHUYEN_XE
    so_xe = max(1, math.ceil(chuyen_ngay * (1 - TY_LE_THUE_XE) / CHUYEN_NGAY_XE - 1e-9))
    gt, kd_info, pc_ca2, ca2_gt = gian_tiep(N, nd1, nd2, so_may, so_xe, len(nguoi), pa)
    # ---- diện tích
    cap_mai = cas[0]['cap'] + (cas[1]['cap'] if may['mig']['dv'][1] > 0 else 0)
    dt_sx = sum(dt_may(k, v['m']) for k, v in may.items()) + 15 * max(1, math.ceil(MAI * kp * N / cap_mai - 1e-9)) \
        + DT_CO_DINH + DT_WIP_BQ * N
    xuong = dt_sx * HE_SO_DT + KHO
    so_gt = sum(x[1] for x in gt)
    vp = VAN_PHONG + max(0, so_gt - 15) * 10
    thue = (xuong + vp) * GIA_THUE + SAN_BAI_M2 * GIA_SAN_BAI
    # ---- doanh thu, chi phí
    sl = N * NGAY_THANG
    gia = gia_binh_quan(k_gia)
    dt = sl * gia
    vt_tu = vat_tu_tu(k_thep, thay_vt)
    vt = vt_tu * sl
    def cp_nguoi(luong, n, hh=0.0):
        dong = (luong - hh) * n
        return luong * n + dong * (BH_DN + CONG_DOAN) + AN_CA * NGAY_THANG * n + luong * n / 12
    nc_tt = sum(cp_nguoi(LUONG['LDPT' if p['loai'] == 'phu' else p['nhom']] * cas[p['ca'] - 1]['hs_luong'], 1)
                for p in nguoi) + pc_ca2 * (1 + BH_DN + CONG_DOAN) * 13 / 12
    nc_gt = sum(cp_nguoi(LUONG[r], n, HOA_HONG_KD if r == 'kinh_doanh' else 0) for _, n, r in gt)
    if co_ca2 and cas[1]['dem'] > 0:
        nc_gt += sum(LUONG[r] * n for r, n in ca2_gt) * PHU_CAP_DEM * cas[1]['dem'] / 8 * (1 + BH_DN + CONG_DOAN) * 13 / 12
    # điện: mỗi trạm tỉ lệ theo tải so với mức 20 tủ, bộ máy hiện trạng (04 mục 6); giá theo khung giờ của từng ca
    kwh = [0.0] * len(cas)
    khi0 = sum(tai_tram(k, 20, HT[k]) for k in ('dot', 'han_diem', 'son'))
    for i, c in enumerate(cas):
        for k, v in may.items():
            n = v['dv'][i]
            if n <= 0:
                continue
            if k == 'phosphat':
                kwh[i] += (TRAM[k]['kwh20'] + PHOS_KWH_THEM) * v['m'] * c['L'] / 8
            else:
                kwh[i] += TRAM[k]['kwh20'] * tai_tram(k, n, v['m'], 1, kp) / tai_tram(k, 20, HT[k])
        tai_khi = sum(tai_tram(k, may[k]['dv'][i], may[k]['m'], 1, kp) for k in ('dot', 'han_diem', 'son') if may[k]['dv'][i] > 0)
        kwh[i] += KWH20_PHU_TRO['nen_khi'] * tai_khi / khi0
        if i == 0 or co_ca2:
            kwh[i] += CHIEU_SANG_W_M2 * xuong / 1000 * c['L'] * NGAY_THANG
    kwh[0] += (KWH20_PHU_TRO['cau_truc'] + KWH20_PHU_TRO['mai']) * N / 20 + VAN_PHONG_KW * 8 * NGAY_THANG
    dien = sum(kwh[i] * cas[i]['gia_dien'] for i in range(len(cas)))
    gas = GAS_BQ * sl * GIA_GAS
    # tài sản
    ts = []
    for k, v in may.items():
        ts.append((TRAM[k]['ten'] + f' ×{v["m"]}', gia_may(k, v['m']), TRAM[k]['nam'], True))
    for ten, g, nam in PHU_TRO:
        ts.append((ten, g, nam, True))
    so_xe_day = max(4, math.ceil(N / 5))
    ts.append((f'Xe đẩy phôi ×{so_xe_day}', XE_DAY * so_xe_day, 3, True))
    ts.append((f'Xe tải 2,5 t ×{so_xe}', XE_TAI * so_xe, NAM_XE, False))
    ts.append(('Máy tính, máy in, chấm công', IT_VP, NAM_IT, False))
    kw_dat = 125.5 * so_may / 13
    ts.append(('Cải tạo xưởng + điện 3 pha', CAI_TAO_M2 * xuong + DIEN_3PHA_KW * kw_dat, NAM_CAI_TAO, False))
    ts.append((f'Xử lý nước thải phosphat ×{may["phosphat"]["m"]}', XLNT * may['phosphat']['m'], 10, True))
    kh = sum(g / (n * 12) for _, g, n, _b in ts)
    bt = sum(g for _, g, n, b in ts if b) * BAO_TRI / 12
    chuyen_thang = sl / CHUYEN_XE
    van_chuyen = chuyen_thang * ((1 - TY_LE_THUE_XE) * XANG_CHUYEN + TY_LE_THUE_XE * THUE_XE_CHUYEN) + CAU_DUONG_XE * so_xe
    so_kd = sum(n for t, n, r in gt if r == 'kinh_doanh')
    ban_hang = van_chuyen + BAO_HANH_TU * sl + QUANG_CAO_KD * so_kd
    khac = QUAN_LY + NUOC_20 * N / 20
    cp = dict(vat_tu=vt, nc_tt=nc_tt, nc_gt=nc_gt, dien=dien, gas=gas, khau_hao=kh, bao_tri=bt, thue=thue,
              ban_hang=ban_hang, khac=khac)
    tong = sum(cp.values())
    lntt = dt - tong
    ts_tndn = THUE_TNDN if dt * 12 > 3e9 else 0.15
    lnst = lntt - max(0.0, lntt) * ts_tndn
    # ---- vốn ban đầu
    ngay = NGAY_THANG
    vt_ngay = vt / ngay
    thep_ngay = VAT_TU[0][1] * _tb(1.0, KG_THEP_M2 / KG_THEP_KHO) * VAT_TU[0][3] * k_thep * N   # kg thép trọng số
    khac_ngay = vt_ngay - thep_ngay
    ton_ct = ton_tp_chi_tiet(N)
    ton_tp = sum(ton_ct.values())
    v6, v2 = vat_tu_mau(k_thep, thay_vt)
    dio_tp = (ton_ct['6N'] * v6 + ton_ct[MAU_2] * v2) / (N * (W6 * v6 + W2 * v2))   # ngày tồn trọng số theo giá trị vật tư
    vld_vt = (thep_ngay * (DIO_THEP + WIP_NGAY + dio_tp + DSO - DPO_THEP)
              + khac_ngay * (DIO_KHAC + WIP_NGAY + dio_tp + DSO - DPO_KHAC))
    nc_ngay = (cp['nc_tt'] + cp['nc_gt']) / ngay
    tien_mat_khac = (cp['dien'] + cp['gas'] + cp['thue'] + cp['ban_hang'] + cp['khac'] + cp['bao_tri']) / ngay
    ung_tinh = nc_ngay * (WIP_NGAY + dio_tp + DSO - TRE_LUONG) + tien_mat_khac * (WIP_NGAY + dio_tp + DSO)
    quy_luong = max(ung_tinh, cp['nc_tt'] + cp['nc_gt'])
    tien_coc = COC_THANG * thue
    co_dinh_tm = tong - vt - kh - cp['gas'] - cp['ban_hang'] + QUANG_CAO_KD * so_kd + CAU_DUONG_XE * so_xe
    bien_tu = (vt + cp['gas'] + cp['ban_hang'] - QUANG_CAO_KD * so_kd - CAU_DUONG_XE * so_xe) / sl
    thang0 = co_dinh_tm + THANG_0_VAT_TU * sl * vt_tu
    lo_kd = thang0
    for f in KHOI_DONG:
        lai_tm = f * sl * (gia - bien_tu) - co_dinh_tm
        lo_kd += max(0.0, -lai_tm)
    may_tb = sum(g for _, g, n, _b in ts)
    von = dict(may_tb=may_tb, coc=tien_coc, vld=vld_vt, quy_luong=quy_luong, lo_kd=lo_kd)
    von_tong = sum(von.values())
    # ---- dòng tiền 10 năm
    cf_nam = lnst * 12 + kh * 12
    def npv(r):
        v = -von_tong
        for y in range(1, NAM_DU_AN + 1):
            c = cf_nam
            for _, g, n, _b in ts:
                if n < NAM_DU_AN and y % n == 0 and y < NAM_DU_AN:
                    c -= g
            if y == NAM_DU_AN:
                c += vld_vt + quy_luong + tien_coc
            v += c / (1 + r) ** y
        return v
    def hoan_von(r):
        if cf_nam <= 0:
            return None
        con = von_tong
        for y in range(1, 51):
            c = cf_nam / (1 + r) ** y
            if c >= con:
                return y - 1 + con / c
            con -= c
        return None
    kq = dict(N=N, pa=pa, cho2=tuple(cho2), cas=cas, kp=kp, may=may, nguoi=nguoi, gt=gt, kd_info=kd_info, xuong=xuong, vp=vp,
              sl=sl, gia=gia, dt=dt, ton_ct=ton_ct, cp=cp, tong=tong, lntt=lntt, lnst=lnst, ts=ts, von=von, von_tong=von_tong, cf_nam=cf_nam,
              hv_don=hoan_von(0.0), hv_ck=hoan_von(LAI_VAY), npv_vay=npv(LAI_VAY), npv_tk=npv(LAI_TIET_KIEM),
              vt_tu=vt_tu, kwh=kwh, so_xe=so_xe, ton_tp=ton_tp, dio_tp=dio_tp, ung_tinh=ung_tinh,
              thang0=thang0, bien_tu=bien_tu, co_dinh_tm=co_dinh_tm, kh=kh, pc_ca2=pc_ca2, nd1=nd1, nd2=nd2,
              tong_nguoi=len(nguoi) + so_gt, truc_tiep=len(nguoi), gian_tiep=so_gt, so_may=so_may, vi_pham=vi_pham,
              duoi300=sum(1 for p in nguoi if p['tong'] < cas[p['ca'] - 1]['pmin'] - 0.5))
    kq['phi_von_thang'] = may_tb * LAI_VAY / 12
    return kq


def chay_lai(k, **kw):
    return chay(k['N'], k['pa'], k['cho2'], kp=kw.pop('kp', k['kp']), **kw)


def cac_cau_hinh():
    ds = [('S1', ()), ('S2', ()), ('S2d', ())]
    for pa in ('S3-4', 'S3-5', 'S3-8d', 'S3-8'):
        for r in range(1, len(NUT) + 1):
            ds += [(pa, tap) for tap in itertools.combinations(NUT, r)]
    return ds


def chay_tot_nhat(N, **kw):
    """Chọn cấu hình rẻ nhất (chi phí tháng + lãi vốn của tiền máy) trong mỗi phương án, rồi rẻ nhất chung.
    Loại cấu hình có người (trừ người dự phòng) dưới mức phút tối thiểu của ca."""
    tot = {}
    for pa, cho2 in cac_cau_hinh():
        k = chay(N, pa, cho2, **kw)
        if PA[pa]['kieu'] == 'nut' and k['nd2'] == 0:
            continue
        khoa = (k['vi_pham'] > 0, k['tong'] + k['phi_von_thang'])
        if pa not in tot or khoa < tot[pa][0]:
            tot[pa] = (khoa, k)
    best = min(tot.values(), key=lambda x: x[0])[1]
    return best, {pa: v[1] for pa, v in tot.items()}


def du_phong(k, ot):
    """% sản lượng bù thêm được khi mỗi người tăng ca `ot` phút/ngày (máy chỉ kéo dài ở ca cuối của trạm)."""
    cas, may, N = k['cas'], k['may'], k['N']
    r = []
    for kk, v in may.items():
        dung = [i for i in range(len(cas)) if v['dv'][i] > 0]
        r.append(sum(don_vi_mot_ca(kk, v['m'], cas[i]['cap'] + (ot * 0.85 if i == max(dung) else 0), k['kp'])
                     for i in dung) / N)
    co = [p for p in k['nguoi'] if p['nhom'] != 'DANANG']
    ld = sum(cas[p['ca'] - 1]['cap'] + ot * 0.85 for p in co) / sum(p['tong'] for p in co)
    return min(min(r), ld) - 1


def gia_von(kq):
    # giá vốn hàng bán = vật tư + nhân công trực tiếp + điện, gas, KH, bảo trì + thuê phần xưởng
    cp = kq['cp']
    thue_xuong = kq['xuong'] * GIA_THUE + SAN_BAI_M2 * GIA_SAN_BAI   # sân bãi tính vào giá vốn
    return cp['vat_tu'] + cp['nc_tt'] + cp['dien'] + cp['gas'] + cp['khau_hao'] + cp['bao_tri'] + thue_xuong


# ---------------- ⑥b thời gian hoàn thành đơn ----------------
CHUOI = ['cat', 'dot', 'chan', 'han_diem', 'mig', 'mai', 'phosphat', 'son', 'lo', 'lap']
VIEC_TRAM = {'cat': ['Cắt tấm'], 'dot': ['Đột CNC'], 'chan': ['Chấn CNC'], 'han_diem': ['Hàn điểm'], 'mig': ['Hàn MIG'],
             'mai': ['Mài'], 'son': ['Phun sơn'], 'lap': ['Lắp ráp']}
VIEC_PHU = {'cat': ['Phụ cắt'], 'lap': ['Vặn chân']}


def phut_moi_tu(kq):
    """Phút hiệu dụng/tủ ở từng trạm (ca 1): người kiêm nhiều việc chỉ dành một phần thời gian cho trạm này."""
    may, nguoi = kq['may'], [p for p in kq['nguoi'] if p['ca'] == 1 and p['viec'][0][1] != '-']
    def phuc_vu(tien_to):
        s = 0.0
        for p in nguoi:
            ph = sum(v[2] for v in p['viec'] if any(v[0].startswith(t) for t in tien_to))
            if ph > 0:
                s += ph / p['tong']
        return s
    c = {}
    for k in CHUOI:
        if k in ('phosphat', 'lo'):
            c[k] = TRAM[k]['nhip'] / TRAM[k]['me'] / may[k]['m']
            continue
        p_tho = {'mai': MAI, 'son': TRAM['son']['p'], 'lap': LAP_THO}.get(k, TRAM.get(k, {}).get('p'))
        sv = phuc_vu(VIEC_TRAM[k])
        m = may[k]['m'] if k in may else 99
        val = p_tho / min(m, max(sv, 1e-6))
        if k in VIEC_PHU:
            p_phu = PHU_CAT if k == 'cat' else LAP_PHU
            val = max(val, p_phu / max(phuc_vu(VIEC_PHU[k]), 1e-6))
        if k == 'lap':
            val = max(val, TRAM['lap']['p'] / m)
        c[k] = val
    return c


def thoi_gian_don(kq, Q, lo):
    c = phut_moi_tu(kq)
    cas = kq['cas']
    dau, nhip = 0.0, 0.0
    for k in CHUOI:
        kk = 'mig' if k == 'mai' else k
        ngay_phut = cas[0]['cap'] + (cas[1]['cap'] if len(cas) > 1 and kq['may'][kk]['dv'][1] > 0 else 0)
        if k == 'phosphat':
            t = TRAM[k]; b = max(lo, t['me'])
            first = t['me_dau'] + t['nhip'] * (math.ceil(b / t['me']) - 1) + RAO
            if lo < t['me']:
                first += (t['me'] - lo) * max(c['mig'], c['mai'])
            steady = c[k] * lo
        elif k == 'lo':
            t = TRAM[k]; b = max(lo, t['me'])
            first = t['nhip'] * math.ceil(b / t['me'])
            if lo < t['me']:
                first += (t['me'] - lo) * c['son']
            steady = c[k] * lo
        else:
            first = c[k] * lo
            steady = c[k] * lo
        dau += first / ngay_phut
        nhip = max(nhip, steady / ngay_phut)
    so_lo = math.ceil(Q / lo)
    return dau + (so_lo - 1) * nhip, dau, nhip, c


def ngay_giao_tu_ton(kq, Q):
    return math.ceil(math.ceil(Q / CHUYEN_XE) / (CHUYEN_NGAY_XE * kq['so_xe']))


# ============================ IN KẾT QUẢ ============================
def tr(x):
    return f'{x / 1e6:,.1f}'.replace(',', ' ').replace('.', ',')


def so(x, d=1):
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',')


def bang(tieu_de, hang):
    print('| ' + ' | '.join(tieu_de) + ' |')
    print('|' + '---|' * len(tieu_de))
    for h in hang:
        print('| ' + ' | '.join(str(x) for x in h) + ' |')
    print()


def hv(x):
    return 'không' if x is None else so(x, 1)


def may_txt(k):
    return ', '.join(f'{TRAM[t]["ten"]} {v["m"]}' + (' (2 ca)' if v['dv'][1] > 0 else '') for t, v in k['may'].items())


def ca2_txt(k):
    if k['nd2'] == 0:
        return '—'
    return ', '.join(TRAM[t]['ten'] for t, v in k['may'].items() if v['dv'][1] > 0)


def in_nguoi(kq):
    ten_nhom = {'CNC': 'Thợ CNC', 'HAN': 'Thợ hàn', 'SON': 'Thợ bề mặt + sơn', 'LAP': 'Thợ lắp ráp',
                'LDPT': 'LĐPT', 'DANANG': 'Thợ đa năng (dự phòng)'}
    hang = []
    for i, p in enumerate(kq['nguoi'], 1):
        vai = 'LĐPT' if p['loai'] == 'phu' else ten_nhom[p['nhom']]
        gop = {}
        for v in p['viec']:
            gop[v[0]] = gop.get(v[0], 0) + v[2]
        viec = '; '.join(f'{a} {so(b, 0)}' for a, b in gop.items())
        c = kq['cas'][p['ca'] - 1]
        co = f'**< {so(c["pmin"], 0)}**' if p['tong'] < c['pmin'] - 0.5 else ''
        hang.append((i, f'{p["ca"]} ({c["ten"]})', vai, viec, so(p['tong'], 0), co))
    bang(['#', 'Ca', 'Vai trò', 'Việc (phút/ca)', 'Tổng phút/ca', 'Cờ'], hang)


def bang_so_sanh(ket_qua, chi_tot=False):
    hang = []
    for N in MUC_N:
        best, theo_pa = ket_qua[N]
        for pa, k in theo_pa.items():
            if chi_tot and k is not best:
                continue
            hang.append((f'{N} (≈ {quy_doi(N):.0f} qđ)', PA[pa]['ten'], ca2_txt(k), k['so_may'],
                         f"{k['nd1']} + {k['nd2']}", k['gian_tiep'], k['tong_nguoi'], tr(k['lnst']), tr(k['von_tong']),
                         f"{hv(k['hv_don'])} / {hv(k['hv_ck'])}", tr(k['npv_vay']),
                         f"{so(100 * du_phong(k, OT_THANG), 0)}% / {so(100 * du_phong(k, OT_NAM), 0)}%",
                         '' if not k['vi_pham'] else f"{k['vi_pham']} người thiếu phút", '**chọn**' if k is best else ''))
    bang(['N tủ thực (≈ quy đổi 6N)', 'Phương án', 'Trạm chạy ca 2', 'Số máy', 'Trực tiếp ca 1 + ca 2', 'Gián tiếp', 'Tổng người',
          'LNST/tháng (tr)', 'Vốn (tr)', 'HV giản đơn / chiết khấu (năm)', 'NPV @9,22% (tr)',
          'Dự phòng dồn đơn: tháng cao điểm / cả năm', 'Vi phạm', ''], hang)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    print(f'# Kết quả chạy mo_hinh_quy_mo.py — cơ cấu {W6:.0%} 6N / {W2:.0%} {MAU_2}\n')
    v6, v2 = vat_tu_mau()
    print(f'Hiện trạng (chốt lại 26/10): giá sỉ, thép cắt đúng khổ. Cơ cấu {W6:.0%} 6N / {W2:.0%} {MAU_2} theo số tủ. '
          f'Giá bán bình quân: {so(gia_binh_quan() / 1e6, 3)} tr/tủ · vật tư/tủ bình quân: {so(vat_tu_tu(), 0)} đ (6N {so(v6, 0)}, {MAU_2} {so(v2, 0)}) · '
          f'hệ số diện tích: {so(HE_SO_DT, 2)} · sân bãi {so(SAN_BAI_M2 * GIA_SAN_BAI / 1e6, 1)} tr/tháng · không tăng ca ở mức cơ sở. '
          f'N là TỦ THỰC/ngày; "qđ" = tủ quy đổi 6N (hệ số {MAU_2} = {HE_QUY_DOI_M2}).\n')
    print('## Các ca dùng trong phương án\n')
    ds_ca = {}
    for p in PA.values():
        for c in p['ca']:
            ds_ca[c['ten']] = c
    bang(['Ca', 'Giờ làm', 'Khả dụng (phút)', 'Tối thiểu/người (phút)', 'Giờ đêm', 'Giờ cao điểm', 'Giá điện bình quân (đ/kWh)',
          'Hệ số lương'],
         [(c['ten'], so(c['L'], 1), so(c['cap'], 1), so(c['pmin'], 0), so(c['dem'], 1), so(c['cao'], 1), so(c['gia_dien'], 0),
           so(c['hs_luong'], 3)) for c in ds_ca.values()])
    print(f'## Vật tư/tủ 6N (hiện trạng); {MAU_2}: thép {so(KG_THEP_M2, 2)} kg + phần khác {so(VAT_TU_M2_KHAC, 0)} đ\n')
    bang(['Vật tư', 'SL', 'ĐVT', 'Đơn giá', 'Tiền/tủ', 'Căn cứ'],
         [(t, so(s, 2), d, so(g, 0), so(s * g, 0), c) for t, s, d, g, c in VAT_TU] +
         [('**Cộng 6N**', '', '', '', f'**{so(v6, 0)}**', ''), (f'**Cộng {MAU_2}**', '', '', '', f'**{so(v2, 0)}**', ''),
          ('**Bình quân theo cơ cấu**', '', '', '', f'**{so(vat_tu_tu(), 0)}**', '')])
    print('## Kiểm tra tải mức 20 tủ 6N, 1 ca (so 03 mục 4)\n')
    with co_cau_tam({'6N': 1, MAU_2: 0}):
        bang(['Trạm', 'Máy (hiện trạng)', 'Tải (phút/ngày)', 'Khả dụng', 'Tải %'],
             [(TRAM[k]['ten'], m, so(tai_tram(k, 20, m), 0), so(CAP_1CA * m, 0),
               so(100 * tai_tram(k, 20, m) / (CAP_1CA * m), 0)) for k, m in HT.items()])
    kq = {N: chay_tot_nhat(N) for N in MUC_N}
    tot = {N: kq[N][0] for N in MUC_N}
    print('## ② So phương án ca × mức sản lượng (mỗi phương án lấy cấu hình rẻ nhất)\n')
    bang_so_sanh(kq)
    for N in MUC_N:
        print(f'- {N}: ' + ' · '.join(f'{pa}: {may_txt(k)}' for pa, k in kq[N][1].items()))
    print()
    print('## ⓪ Tóm tắt 5 mức (phương án được chọn)\n')
    rows = []
    def r(ten, f):
        rows.append([ten] + [f(tot[N]) for N in MUC_N])
    r('Phương án ca', lambda k: PA[k['pa']]['ten'])
    for kk in TRAM:
        r(f'Máy {TRAM[kk]["ten"]}', lambda k, kk=kk: str(k['may'][kk]['m']) + (' (2 ca)' if k['may'][kk]['dv'][1] else ''))
    r('Trực tiếp ca 1 + ca 2 (gồm dự phòng)', lambda k: f"{k['nd1']} + {k['nd2']}")
    r('Gián tiếp', lambda k: k['gian_tiep'])
    r('**Tổng người**', lambda k: f"**{k['tong_nguoi']}**")
    r('Số người dưới mức phút/ca (gồm dự phòng)', lambda k: k['duoi300'])
    r('Diện tích xưởng + VP (m²)', lambda k: so(k['xuong'] + k['vp'], 0))
    for kk, ten in [('vat_tu', 'Vật tư'), ('nc_tt', 'Nhân công trực tiếp'), ('nc_gt', 'Nhân công gián tiếp'),
                    ('dien', 'Điện'), ('gas', 'Gas'), ('khau_hao', 'Khấu hao'), ('bao_tri', 'Bảo trì'),
                    ('thue', 'Thuê mặt bằng'), ('ban_hang', 'Bán hàng'), ('khac', 'Quản lý, nước')]:
        r(f'{ten} (tr/tháng)', lambda k, kk=kk: tr(k['cp'][kk]))
    r('**Tổng chi phí (tr/tháng)**', lambda k: f"**{tr(k['tong'])}**")
    r('Doanh thu (tr/tháng)', lambda k: tr(k['dt']))
    r('**Lãi sau thuế (tr/tháng)**', lambda k: f"**{tr(k['lnst'])}**")
    r('Biên gộp', lambda k: f"{so(100 * (k['dt'] - gia_von(k)) / k['dt'], 1)}%")
    r('Giá thành đầy đủ/tủ (tr)', lambda k: so(k['tong'] / k['sl'] / 1e6, 3))
    r('Doanh thu/lao động/năm (tr)', lambda k: so(k['dt'] * 12 / k['tong_nguoi'] / 1e6, 0))
    r('Vốn ban đầu (tr)', lambda k: tr(k['von_tong']))
    r('Tiền thu ròng/năm (tr)', lambda k: tr(k['cf_nam']))
    r('Hoàn vốn giản đơn (năm)', lambda k: hv(k['hv_don']))
    r('Hoàn vốn chiết khấu 9,22% (năm)', lambda k: hv(k['hv_ck']))
    r('NPV 10 năm @9,22% (tr)', lambda k: tr(k['npv_vay']))
    r('NPV 10 năm @5,9% (tr)', lambda k: tr(k['npv_tk']))
    r('Dự phòng dồn đơn — tháng cao điểm (40 giờ/tháng)', lambda k: f"{so(100 * du_phong(k, OT_THANG), 0)}%")
    r('Dự phòng dồn đơn — bình quân năm (200 giờ/năm)', lambda k: f"{so(100 * du_phong(k, OT_NAM), 0)}%")
    def t100(k):
        return f"tồn kho: {ngay_giao_tu_ton(k, 100)} · làm mới: {so(thoi_gian_don(k, 100, 5)[0], 1)}"
    r('Đơn 100 tủ lô 5 (ngày)', t100)
    bang(['Chỉ tiêu'] + [f'{N} tủ thực (≈ {quy_doi(N):.0f} qđ)' for N in MUC_N], rows)
    print('## ③ Phân việc từng người\n')
    for N in MUC_N:
        print(f'### Mức {nhan_n(N)} — {PA[tot[N]["pa"]]["ten"]}\n')
        in_nguoi(tot[N])
    print('## ④ Gián tiếp\n')
    for N in MUC_N:
        k = tot[N]
        print(f'- **{nhan_n(N)}**: ' + '; '.join(f'{a} {b}' for a, b, _ in k['gt']) +
              (f" + phụ cấp thợ kiêm phụ trách ca 2 {tr(k['pc_ca2'])} tr" if k['pc_ca2'] else '') +
              f" — đơn/tháng: lẻ {so(k['kd_info']['don']['le'], 0)}, dự án {so(k['kd_info']['don']['du_an'], 1)}, "
              f"đại lý {so(k['kd_info']['don']['dai_ly'], 1)}; giờ KD {so(k['kd_info']['gio_kd'], 0)}; "
              f"giao dịch kế toán {so(k['kd_info']['giao_dich'], 0)}")
    print()
    print('## ⑥b Thời gian hoàn thành đơn (ngày làm việc, làm mới)\n')
    hang = []
    for N in MUC_N:
        for Q in (50, 100):
            hang.append([N, Q] + [so(thoi_gian_don(tot[N], Q, b)[0], 1) for b in (1, 5, 10)] +
                        [so(thoi_gian_don(tot[N], Q, Q)[0], 1), ngay_giao_tu_ton(tot[N], Q)])
    bang(['N', 'Đơn (tủ)', 'Lô 1', 'Lô 5', 'Lô 10', 'Không gối đầu (lô = cả đơn)', 'Giao từ tồn kho'], hang)
    print('## ⑧ Vốn ban đầu\n')
    hang = []
    for kk, ten in [('may_tb', 'Máy, thiết bị, xe, cải tạo, XLNT'), ('coc', 'Cọc thuê 3 tháng'), ('vld', 'Vốn lưu động vật tư'),
                    ('quy_luong', 'Quỹ lương + chi phí ứng trước'), ('lo_kd', 'Lỗ tháng chạy thử + 4 tháng khởi động')]:
        hang.append([ten] + [tr(tot[N]['von'][kk]) for N in MUC_N])
    hang.append(['**Cộng**'] + [f"**{tr(tot[N]['von_tong'])}**" for N in MUC_N])
    bang(['Khoản (tr)'] + [f'{N}' for N in MUC_N], hang)
    print('Tài sản mức 31 tủ thực:\n')
    bang(['Tài sản', 'Giá (tr)', 'Năm KH'], [(a, tr(b), c) for a, b, c, _ in tot[31]['ts']])
    print('## Quét sản lượng (hiện trạng)\n')
    hang = []
    for N in list(range(15, 56, 5)):
        k = chay_tot_nhat(N)[0]
        hang.append((N, PA[k['pa']]['ten'], k['tong_nguoi'], tr(k['lnst']), tr(k['npv_vay']), hv(k['hv_don'])))
    bang(['N tủ thực', 'PA', 'Người', 'LNST/tháng', 'NPV @9,22%', 'HV giản đơn'], hang)
    print('## ⑨ Độ nhạy (phương án được chọn)\n')
    for N in (28, 31, 37):
        g0 = tot[N]
        hang = []
        for ten, kw in [('Giá bán −5%', dict(k_gia=0.95)), ('Giá bán +5%', dict(k_gia=1.05)), ('Giá thép −10%', dict(k_thep=0.9)),
                        ('Giá thép +10%', dict(k_thep=1.1))]:
            k = chay_lai(g0, **kw)
            hang.append((ten, tr(k['lnst']), k['tong_nguoi'], tr(k['npv_vay']), hv(k['hv_don'])))
        for ten, kp in [('Phút thao tác −20%', 0.8), ('Phút thao tác +20%', 1.2)]:
            k = chay_tot_nhat(N, kp=kp)[0]
            hang.append((ten, tr(k['lnst']), k['tong_nguoi'], tr(k['npv_vay']), hv(k['hv_don'])))
        print(f'Mức {nhan_n(N)} — gốc LNST {tr(g0["lnst"])} tr/tháng, NPV {tr(g0["npv_vay"])} tr\n')
        bang(['Biến', 'LNST/tháng', 'Người', 'NPV @9,22%', 'HV giản đơn'], hang)
    print('## Kiểm tra sức chứa kho thành phẩm (m² nền, xếp 1 tầng)\n')
    for N in MUC_N:
        ct = ton_tp_chi_tiet(N)
        m2 = sum(ct[x] * M2_NEN_TU[x] for x in ct)
        print(f"- {N}: tồn bình quân 6N {so(ct['6N'], 0)} + 18N {so(ct[MAU_2], 0)} tủ = {so(m2, 0)} m² nền; kho {KHO_TP_M2} m²: "
              f"{'đủ' if m2 <= KHO_TP_M2 else 'thiếu'}")
    print()
    in_chot()
    in_kich_ban()


def chay_chot(**kw):
    return chay(CAU_HINH_CHOT['N'], CAU_HINH_CHOT['pa'], CAU_HINH_CHOT['cho2'], **kw)



TEN_NHOM = {'CNC': 'Thợ CNC', 'HAN': 'Thợ hàn', 'SON': 'Thợ bề mặt + sơn', 'LAP': 'Thợ lắp ráp', 'LDPT': 'Lao động phổ thông',
            'DANANG': 'Thợ đa năng (dự phòng)'}
THU_TU_TRAM = ['cat', 'dot', 'chan', 'han_diem', 'mig', 'phosphat', 'son', 'lo', 'lap']   # thứ tự công đoạn (bỏ mài, gộp vào hàn MIG)


def in_nhom_ca(k):
    hang = []
    for nh in TEN_NHOM:
        a = [sum(1 for p in k['nguoi'] if p['ca'] == c and (('LDPT' if p['loai'] == 'phu' else p['nhom']) == nh)) for c in (1, 2)]
        if a[0] + a[1]:
            hang.append((TEN_NHOM[nh], a[0], a[1], a[0] + a[1]))
    hang.append(('**Cộng trực tiếp**', k['nd1'], k['nd2'], k['truc_tiep']))
    bang(['Nhóm', 'Ca 1', 'Ca 2', 'Cộng'], hang)


def luong_ca2(k):
    """Hàng chờ giữa các trạm khi chỉ vài trạm chạy ca 2. Tồn trước trạm t lúc 16:30 = c + u1 − d1; c = tồn qua đêm nhỏ nhất
    để trạm không cạn hàng giữa chừng = max(0, d1 − u1) (u1: tủ trạm trước làm ca 1; d1: tủ trạm này làm ca 1)."""
    may, cas = k['may'], k['cas']
    ds = []
    for i, t in enumerate(THU_TU_TRAM):
        d1, d2 = may[t]['dv']
        if i == 0:
            ds.append(dict(t=t, d1=d1, d2=d2, u1=None, u2=None, c=0.0, s1630=0.0))
            continue
        u1, u2 = may[THU_TU_TRAM[i - 1]]['dv']
        c = max(0.0, d1 - u1)
        ds.append(dict(t=t, d1=d1, d2=d2, u1=u1, u2=u2, c=c, s1630=c + u1 - d1, truoc=THU_TU_TRAM[i - 1]))
    return ds


def in_ca2(k):
    N = k['N']
    ds = luong_ca2(k)
    print('Cách đọc: trạm chạy ca 2 lấy hàng từ (a) hàng trạm trước làm dư trong ca 1, chưa tới lượt trạm này; (b) hàng trạm trước làm cùng ca 2.\n')
    hang = []
    for d in ds:
        if d['d2'] <= 0:
            continue
        tai_truoc = ''
        if d['u1'] is not None:
            m_tr = k['may'][d['truoc']]
            tai_truoc = f"{so(100 * tai_tram(d['truoc'], m_tr['dv'][0], m_tr['m']) / (cas_cap(k) * m_tr['m']), 0)}%"
        tu_ton = min(d['d2'], d['s1630'])
        hang.append((TRAM[d['t']]['ten'], f"{so(d['d1'], 1)} + {so(d['d2'], 1)}", TRAM[d['truoc']]['ten'],
                     f"{so(d['u1'], 1)} + {so(d['u2'], 1)}", tai_truoc, so(d['s1630'], 1), so(d['d2'], 1), so(tu_ton, 1),
                     so(d['d2'] - tu_ton, 1), so(d['c'], 1)))
    bang(['Trạm chạy ca 2', 'Tủ ca 1 + ca 2', 'Trạm trước', 'Trạm trước làm ca 1 + ca 2', 'Tải trạm trước ca 1',
          'Tồn trước trạm lúc 16:30 (tủ)', 'Ca 2 cần (tủ)', 'Lấy từ tồn ca 1', 'Lấy từ trạm trước chạy cùng ca 2', 'Tồn qua đêm trước trạm (tủ)'], hang)
    print('Hàng ra ca 2 nằm chờ tới sáng hôm sau (trước trạm chỉ chạy ca 1):\n')
    hang, tong, dtich = [], 0.0, 0.0
    for d in ds:
        if d['d2'] <= 0 and d['u1'] is not None and d['c'] > 0.05:
            m2 = d['c'] * DT_WIP_BQ
            tong += d['c']; dtich += m2
            hang.append((f"{TRAM[d['truoc']]['ten']} → {TRAM[d['t']]['ten']}", so(d['c'], 1), so(m2, 1)))
    ca2_in = sum(d['c'] for d in ds if d['d2'] > 0 and d['u1'] is not None)
    if ca2_in > 0.05:
        m2 = ca2_in * DT_WIP_BQ
        tong += ca2_in; dtich += m2
        hang.append(('Giữa các trạm chạy ca 2 (chấn…)', so(ca2_in, 1), so(m2, 1)))
    hang.append(('**Cộng qua đêm**', f'**{so(tong, 1)}**', f'**{so(dtich, 1)}**'))
    bang(['Chỗ chờ', 'Tủ', 'm² (theo DT_WIP_BQ)'], hang)
    pk = sum(d['s1630'] for d in ds if d['d2'] > 0)
    print(f"Tồn lúc 16:30 trước các trạm ca 2: {so(pk, 1)} tủ ≈ {so(pk * DT_WIP_BQ, 1)} m². "
          f"Đối chiếu chỗ hàng chờ có sẵn trong mô hình: {so(DT_WIP_BQ * N, 1)} m² (DT_WIP_BQ × N).\n")


def cas_cap(k):
    return k['cas'][0]['cap']


def in_kho_tp(N):
    ct = ton_tp_chi_tiet(N)
    hang = [(x, so(ct[x], 0), so(M2_NEN_TU[x], 2), so(ct[x] * M2_NEN_TU[x], 1)) for x in ct]
    m2 = sum(ct[x] * M2_NEN_TU[x] for x in ct)
    hang.append(('**Cộng**', f'**{so(sum(ct.values()), 0)}**', '', f'**{so(m2, 1)}**'))
    bang(['Mẫu', 'Tồn bình quân (tủ)', 'm² nền/tủ', 'm² nền'], hang)
    print(f"Kho thành phẩm {KHO_TP_M2} m²: dùng {so(100 * m2 / KHO_TP_M2, 0)}% nền (chưa tính lối đi, xếp 1 tầng) · "
          f"{'đủ' if m2 <= KHO_TP_M2 else 'thiếu'}.\n")


def in_chot():
    k = chay_chot()
    cas, N = k['cas'], k['N']
    print(f"## ★ Cấu hình chốt: {nhan_n(N)}/ngày — {PA[k['pa']]['ten']}, ca 2 cho {ca2_txt(k)}\n")
    print('### ① Tải từng trạm theo ca\n')
    hang = []
    for t, v in k['may'].items():
        h = [TRAM[t]['ten'], v['m']]
        for i, c in enumerate(cas):
            n = v['dv'][i]
            if n <= 0:
                h += ['—', '—', '—']
                continue
            m_ca = v['m'] if i == 0 else may_can(t, n, v['m'], c['cap'])
            tai = tai_tram(t, n, m_ca)
            h += [so(n, 1), f"{so(tai, 0)} / {so(c['cap'] * m_ca, 0)}", f"{so(100 * tai / (c['cap'] * m_ca), 0)}%"]
        hang.append(h)
    bang(['Trạm', 'Máy', 'Tủ ca 1', 'Tải / khả dụng ca 1 (phút)', '%', 'Tủ ca 2', 'Tải / khả dụng ca 2', '%'], hang)
    print('### ② Bỏ ca 2 ở từng trạm thì sao (thay bằng mua máy)\n')
    hang = [('Chốt', may_txt(k), tr(k['tong'] + k['phi_von_thang']), tr(k['lnst']), tr(k['von_tong']), tr(k['npv_vay']), k['vi_pham'])]
    for bo in CAU_HINH_CHOT['cho2']:
        x = chay(N, k['pa'], tuple(t for t in CAU_HINH_CHOT['cho2'] if t != bo))
        hang.append((f'Bỏ ca 2 ở {TRAM[bo]["ten"]}', may_txt(x), tr(x['tong'] + x['phi_von_thang']), tr(x['lnst']), tr(x['von_tong']),
                     tr(x['npv_vay']), x['vi_pham']))
    for pa in ('S1', 'S2'):
        x = chay_tot_nhat(N)[1][pa]
        hang.append((PA[pa]['ten'], may_txt(x), tr(x['tong'] + x['phi_von_thang']), tr(x['lnst']), tr(x['von_tong']),
                     tr(x['npv_vay']), x['vi_pham']))
    bang(['Cấu hình', 'Máy', 'Chi phí + lãi vốn máy (tr/tháng)', 'LNST', 'Vốn', 'NPV', 'Người thiếu phút'], hang)
    print('### ③ Người trực tiếp theo nhóm và ca\n')
    in_nhom_ca(k)
    print('### ③a Phân việc từng người\n')
    in_nguoi(k)
    print('### ③b Đối chiếu hiện trạng 20 tủ 6N/ngày (1 ca, không tăng ca)\n')
    with co_cau_tam({'6N': 1, MAU_2: 0}):
        k20 = chay(20, 'S1')
        in_nguoi(k20)
    print(f"Trực tiếp {k20['truc_tiep']}, gián tiếp {k20['gian_tiep']}, tổng {k20['tong_nguoi']}\n")
    print('### ③c Ca 2 chỉ chạy vài trạm: hàng lấy từ đâu, hàng ra nằm chờ ở đâu\n')
    in_ca2(k)
    print('### ③d Kho thành phẩm\n')
    in_kho_tp(N)
    print('### ④ Gián tiếp\n')
    bang(['Vai trò', 'Số người', 'Lương (tr)'], [(a, b, tr(LUONG[r])) for a, b, r in k['gt']])
    print(f"Phụ cấp thợ kiêm phụ trách ca 2: {tr(k['pc_ca2'])} tr · giao dịch kế toán {so(k['kd_info']['giao_dich'], 0)}/tháng · "
          f"giờ KD {so(k['kd_info']['gio_kd'], 0)}\n")
    print('### ⑤ Chi phí tháng\n')
    luong_tt = sum(LUONG['LDPT' if p['loai'] == 'phu' else p['nhom']] * cas[p['ca'] - 1]['hs_luong'] for p in k['nguoi'])
    luong_gt = sum(LUONG[r] * n for _, n, r in k['gt'])
    bang(['Khoản', 'tr/tháng', 'đ/tủ'], [(kk, tr(v), so(v / k['sl'], 0)) for kk, v in k['cp'].items()] +
         [('**Cộng**', tr(k['tong']), so(k['tong'] / k['sl'], 0))])
    print(f"- Quỹ lương gộp: trực tiếp {tr(luong_tt)} tr, gián tiếp {tr(luong_gt)} tr")
    print(f"- Điện: ca 1 {so(k['kwh'][0], 0)} kWh × {so(cas[0]['gia_dien'], 0)} · ca 2 {so(k['kwh'][1], 0)} kWh × {so(cas[1]['gia_dien'], 0)}")
    print(f"- Xưởng {so(k['xuong'], 0)} m² + VP {so(k['vp'], 0)} m² · biên gộp {so(100 * (k['dt'] - gia_von(k)) / k['dt'], 1)}% · "
          f"giá vốn {tr(gia_von(k))} tr")
    print(f"- Doanh thu {tr(k['dt'])} · LNTT {tr(k['lntt'])} · LNST {tr(k['lnst'])} · doanh thu/lao động/năm "
          f"{so(k['dt'] * 12 / k['tong_nguoi'] / 1e6, 0)} tr · thu nhập bình quân {tr((luong_tt + luong_gt) / k['tong_nguoi'])} tr\n")
    print('### ⑥b Thời gian hoàn thành đơn\n')
    hang = []
    for Q in (50, 100):
        hang.append([Q] + [so(thoi_gian_don(k, Q, b)[0], 1) for b in (1, 5, 10, Q)] + [ngay_giao_tu_ton(k, Q)])
    bang(['Đơn (tủ)', 'Lô 1', 'Lô 5', 'Lô 10', 'Không gối đầu', 'Giao từ tồn kho'], hang)
    T, d, nh, c = thoi_gian_don(k, 100, 5)
    print('Phút hiệu dụng/tủ: ' + ', '.join(f'{t} {so(v, 1)}' for t, v in c.items()) +
          f' · lô đầu {so(d, 2)} ngày · nhịp lô {so(nh, 3)} ngày · T = {so(T, 2)}\n')
    print('### ⑧ Vốn và hoàn vốn\n')
    bang(['Khoản', 'tr'], [(kk, tr(v)) for kk, v in k['von'].items()] + [('**Cộng**', tr(k['von_tong']))])
    bang(['Tài sản', 'Giá (tr)', 'Năm KH'], [(a, tr(b), c_) for a, b, c_, _ in k['ts']])
    print(f"- Tiền thu ròng/năm {tr(k['cf_nam'])} · KH/tháng {tr(k['kh'])} · HV giản đơn {hv(k['hv_don'])} · HV chiết khấu {hv(k['hv_ck'])} · "
          f"NPV @9,22% {tr(k['npv_vay'])} · NPV @5,9% {tr(k['npv_tk'])} · tháng chạy thử {tr(k['thang0'])} · ứng trước theo chu kỳ {tr(k['ung_tinh'])}\n")
    print('### ⑨ Độ nhạy (giữ cấu hình chốt)\n')
    hang = []
    for ten, kw in [('Giá bán −5%', dict(k_gia=0.95)), ('Giá bán +5%', dict(k_gia=1.05)), ('Giá thép −10%', dict(k_thep=0.9)),
                    ('Giá thép +10%', dict(k_thep=1.1)), ('Phút thao tác −20%', dict(kp=0.8)), ('Phút thao tác +20%', dict(kp=1.2))]:
        x = chay_chot(**kw)
        hang.append((ten, tr(x['lnst']), tr(x['lnst'] - k['lnst']), x['tong_nguoi'], may_txt(x) if 'kp' in kw else '', tr(x['npv_vay']),
                     hv(x['hv_don']), x['vi_pham']))
    bang(['Biến', 'LNST', 'Chênh', 'Người', 'Máy (nếu đổi)', 'NPV', 'HV giản đơn', 'Người thiếu phút'], hang)
    print(f'Độ nhạy tỉ lệ {MAU_2} (theo số tủ): (a) giữ N thực chốt · (b) giữ 50 tủ quy đổi/ngày (N thực đổi theo tỉ lệ)\n')
    hang = []
    for q in (0.0, 0.2, 0.3, 0.4):
        with co_cau_tam({'6N': 1 - q, MAU_2: q}):
            for ten, n_ in ((f'(a) {N} tủ thực', N), ('(b) 50 quy đổi', round(n_thuc_tu_quy_doi(N_QUY_DOI), 1))):
                x = chay(n_, k['pa'], k['cho2'])
                hang.append((f'{q:.0%}', ten, so(n_, 1), may_txt(x), x['tong_nguoi'], so(100 * (x['dt'] - gia_von(x)) / x['dt'], 1) + '%',
                             tr(x['lnst']), tr(x['von_tong']), tr(x['npv_vay']), x['vi_pham'],
                             f"{so(100 * du_phong(x, OT_THANG), 0)}%"))
    bang(['Tỉ lệ 18N', 'Giữ', 'N tủ thực', 'Máy', 'Người', 'Biên gộp', 'LNST/tháng', 'Vốn', 'NPV', 'Thiếu phút', 'Dự phòng dồn đơn'], hang)
    def tim(dk):
        lo, hi = 0.7, 2.5
        for _ in range(40):
            mid = (lo + hi) / 2
            if dk(chay_chot(k_gia=mid)):
                hi = mid
            else:
                lo = mid
        return hi
    a = tim(lambda x: x['npv_vay'] >= 0)
    b = tim(lambda x: x['hv_don'] is not None and x['hv_don'] <= 5)
    print(f"Giá bình quân để NPV = 0: {so(gia_binh_quan(a) / 1e6, 3)} tr (+{so((a - 1) * 100, 1)}%) · để HV ≤ 5 năm: "
          f"{so(gia_binh_quan(b) / 1e6, 3)} tr (+{so((b - 1) * 100, 1)}%)\n")
    hang = []
    for ten, ds in KICH_BAN:
        dung_vat_tu(ds)
        x = chay_chot()
        hang.append((ten, so(vat_tu_tu(), 0), f"{so(100 * (x['dt'] - gia_von(x)) / x['dt'], 1)}%", f"{so(100 * x['lnst'] / x['dt'], 1)}%",
                     tr(x['lnst']), tr(x['von_tong']), f"{hv(x['hv_don'])} / {hv(x['hv_ck'])}", tr(x['npv_vay'])))
    dung_vat_tu(VAT_TU_SI_KHO)
    bang(['Kịch bản giá mua', 'Vật tư/tủ', 'Biên gộp', 'LNST/DT', 'LNST', 'Vốn', 'HV giản đơn / chiết khấu', 'NPV'], hang)


def in_kich_ban():
    print('## Kịch bản giá mua: lẻ / sỉ thép tấm (hiện trạng) / sỉ thép cắt đúng khổ\n')
    for ten, ds in KICH_BAN:
        dung_vat_tu(ds)
        print(f'### {ten} — vật tư {so(vat_tu_tu(), 0)} đ/tủ = {so(100 * vat_tu_tu() / gia_binh_quan(), 1)}% giá bán\n')
        kq = {N: chay_tot_nhat(N) for N in MUC_N}
        bang_so_sanh(kq, chi_tot=True)
        hang = []
        for N in MUC_N:
            k0 = kq[N][0]
            lo, hi = 0.7, 2.5
            for _ in range(40):
                mid = (lo + hi) / 2
                if chay_lai(k0, k_gia=mid)['npv_vay'] >= 0:
                    hi = mid
                else:
                    lo = mid
            hang.append((N, f'{so(100 * (k0["dt"] - gia_von(k0)) / k0["dt"], 1)}%',
                         f'{so(gia_binh_quan(hi) / 1e6, 3)} ({"+" if hi >= 1 else ""}{so((hi - 1) * 100, 1)}%)'))
        bang(['N', 'Biên gộp', 'Giá bình quân để NPV = 0 (tr)'], hang)
    dung_vat_tu(VAT_TU_SI_KHO)


if __name__ == '__main__':
    main()

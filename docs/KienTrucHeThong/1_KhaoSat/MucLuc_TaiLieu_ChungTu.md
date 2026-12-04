# Mục lục tài liệu doanh nghiệp và chứng từ CKKLT (27/10/2026)

Kiểm kê toàn bộ tài liệu về doanh nghiệp CKKLT mà nhóm đã **thu thập** (nguồn thật, đánh số `[n]`) hoặc **giả định** (`Gn`, `Kn`), và bộ chứng từ hiện trạng: lưu ở đâu, bao nhiêu.
Danh mục nguồn (mục 3), giả định (mục 4) và bảng giấy tờ (mục 5) được **sinh tự động** từ file gốc ngày 27/10 — muốn sửa thì sửa file gốc, không sửa ở đây.

## 1. Tóm tắt số lượng

| Nhóm | Số lượng | Lưu ở | Nhãn |
|---|---|---|---|
| **Hồ sơ doanh nghiệp** (bức tranh 7 phần, sản phẩm, nguồn lực) | 4 file + 8 hình | `BucTranh_DoanhNghiep/` | Số kinh doanh: Giả định; giá, luật: Nguồn |
| **Nguồn thật** (trang web, văn bản pháp luật, báo giá) | **95** — [1]–[87] chia 5 nhóm + [88]–[95] bổ sung cho chứng từ | `BucTranh_DoanhNghiep/NguonThamKhao.md` mục A · `BoChungTu/BoChungTu.md` mục 8 | Nguồn [n] |
| **Giả định chính** | **32** (G1–G32) | `NguonThamKhao.md` mục B | Giả định Gn |
| **Giả định riêng của kịch bản tháng 11** | **21** (K1–K21) | `BoChungTu/KichBan_Thang11.md` | Giả định Kn |
| **Chỗ còn nghi** (mâu thuẫn, chưa kiểm chứng) | 15 | `NguonThamKhao.md` mục C | — |
| **Chứng từ — mức 1 danh mục** | **73 loại**, 8 nhóm | `BoChungTu/BoChungTu.md` mục 2 | mẫu theo Nguồn 13 · bên ngoài phát hành 4 · tự làm / giữ MISA 56 (Giả định G30) |
| **Chứng từ — mức 2 trường dữ liệu** | **69** giấy (65 tự lập + 4 đính kèm) | `BoChungTu/TruongDuLieu.md` | Giả định G30 |
| **Chứng từ — mức 3 bản điền số** | **66** giấy, 11 loại ngày (①–⑩, ⑨b) | `BoChungTu/KichBan_Thang11.md` | Giả định G30, K1–K21 |
| **Chỗ vướng / khâu ổn** | 13 / 18 | `BoChungTu/BoChungTu.md` mục 4 | dẫn chứng từ kịch bản |
| **Tài liệu gốc tải về** (kho tri thức chatbot) | 3 QCVN (PDF) — chưa đánh số nguồn | `Project/TaiLieu_MRP_Locker/04_AnToan/` | bản gốc |
| **Bản vẽ, hình do nhóm tự làm** | bản vẽ khai triển 6N (2 tệp) · 8 hình mẫu tủ · 1 ảnh quy ước đặt tên | `TaiLieu_MRP_Locker/02_SanPham/` · `BucTranh_DoanhNghiep/hinh/` | tự vẽ (kích thước tham chiếu Nguồn [1]–[6]) |

Các thư mục `TaiLieu_MRP_Locker/01_TaiLieu_ERPNext`, `03_MayMoc`, `05_HoaChat`, `06_SOP`, `07_MasterData`, `08_BaoCao` **còn trống** (manual máy, bảng an toàn hóa chất, quy trình thao tác chuẩn chưa thu thập).

## 2. Cây thư mục

```
Project/
├── docs/KienTrucHeThong/1_KhaoSat/                  HỒ SƠ HIỆN TRẠNG (bước 1)
│   ├── BucTranh_DoanhNghiep/
│   │   ├── BucTranh_DoanhNghiep.md                  bức tranh 7 phần: sản phẩm · buôn bán · quy mô · cách hoạt động · nguồn lực · tiền · lỗ hổng
│   │   ├── SanPham_ChiTiet.md                       7 mẫu tủ: cấu tạo, giá, lãi
│   │   ├── NguonLuc_ChiTiet.md                      47 người, 19 máy, thiết bị CNTT, lương
│   │   ├── NguonThamKhao.md                         A: 87 nguồn [1]–[87] · B: 32 giả định G1–G32 · C: 15 chỗ còn nghi
│   │   └── hinh/                                    8 hình SVG (7 mẫu tủ + ghép dãy 3 cột)
│   ├── BoChungTu/
│   │   ├── BoChungTu.md                             mức 1: 73 giấy tờ · chỗ vướng 13 · khâu ổn 18 · đối chiếu DocType · nguồn [88]–[95]
│   │   ├── TruongDuLieu.md                          mức 2: trường dữ liệu 69 giấy
│   │   ├── KichBan_Thang11.md                       mức 3: bản điền số 66 giấy · giả định K1–K21
│   │   └── GhiChu_Duyet.md                          quyết định duyệt bước 1
│   └── MucLuc_TaiLieu_ChungTu.md                    file này
│
├── TaiLieu_MRP_Locker/                              TÀI LIỆU GỐC (kho tri thức chatbot)
│   ├── 02_SanPham/   BanVe_LOCKER-6N_KhaiTrien.png, .svg   (nhóm tự vẽ)
│   ├── 04_AnToan/    ATLD_Han_QCVN-03-2011.pdf · ATLD_Mai_QCVN-09-2012.pdf · ATLD_NangHa_QCVN-07-2012.pdf
│   ├── 01_TaiLieu_ERPNext/ · 03_MayMoc/ · 05_HoaChat/ · 06_SOP/ · 07_MasterData/ · 08_BaoCao/   (trống)
│   └── Cấu trúc và quy ước đặt tên.png
│
└── scripts/2_MoHinh_DoanhNghiep/                    số tính bằng script (quy mô, lãi từng mẫu, dòng tiền) → ketqua/
```

## 3. Nguồn thật — 95 nguồn

### A1. Sản phẩm và giá tủ — 18 nguồn ([1]–[18])

- [1] Hòa Phát TU986 (6N)
- [2] Hòa Phát TU984 (4N)
- [3] Hòa Phát TU983 (3N)
- [4] Hòa Phát UNTP01 (1T)
- [5] Hòa Phát TU982 (2K)
- [6] Hòa Phát TU981 (1K)
- [7] Lyon Standard Ventilated Six Tier 1 Wide
- [8] Lyon Standard Duty Locker Specifications (PDF)
- [9] Hòa Phát TU986-3K (3 cột, 18 ngăn)
- [10] Đại lý Hòa Phát (noithathoaphat.com)
- [11] Nội thất Đại Ngân LK06-C
- [12] Nội thất Sala (tủ 12 ngăn; quy trình)
- [13] Giá kệ Minh Quân
- [14] Nội thất Vito
- [15] Nội thất Đăng Khoa
- [16] Lyon Standard Six Tier Locker 3 Wide
- [17] Meta.vn (Hòa Phát TU982 đại lý)
- [18] Govina (tuyển đại lý chiết khấu cao)

### A2. Vật tư — 10 nguồn ([19]–[28])

- [19] Thép ND — bảng giá cuộn cán nguội
- [20] Nhật Minh Phát Steel — cắt tấm
- [21] Tôn Thép MTP — xả băng
- [22] GHN — chành xe Sài Gòn
- [23] Ghế văn phòng 247 — ổ khóa locker
- [24] Phụ kiện ngành gỗ — bản lề lá
- [25] Bột sơn thu hồi Ngọc Ánh
- [26] Bao bì Bắc Trường Sơn — carton 5 lớp
- [27] Made-in-China — chân cao su M6
- [28] Ketnoitieudung — dây hàn MIG 0,8

### A3. Máy móc, thiết bị, điện, gas — 21 nguồn ([29]–[49])

- [29] Yawei PBA-110/3100 (chấn 110 t)
- [30] Yawei PBE-30/1250 (chấn 30 t)
- [31] Yawei HPE (đột CNC)
- [32] Dimec — giá máy cắt thủy lực 01/2026; máy NVD QC12
- [33] Thắng Sáu — giá máy chấn 2026
- [34] Automech — giá máy chấn CNC 2026
- [35] Qingdao Dadong — máy đột tháp dao
- [36] Vietcombank — tỷ giá
- [37] Jasic MIG-250F (Meta.vn)
- [38] Máy hàn điểm khí nén Trung Thắng 25 kVA
- [39] Thiết bị sơn — dây chuyền sơn tĩnh điện
- [40] Minh Anh Phát — lò sấy sơn
- [41] Pegasus TMBT10A (máy nén khí)
- [42] Trần Nam — cầu trục 3 t 2026
- [43] Xe nâng tay Niuli CBY.BF3.0
- [44] Máy mài Bosch GWS 900-100
- [45] Cân bàn điện tử 300 kg
- [46] Thông tư 45/2013/TT-BTC, Phụ lục I (khung khấu hao)
- [47] Giá điện sản xuất — QĐ 1279/QĐ-BCT; khung giờ TT 16/2014/TT-BCT Điều 5
- [48] Giá gas tháng 10/2026 (Thời báo Tài chính)
- [49] Giá dầu diesel (VTC News)

### A4. Lao động, lương, pháp luật — 25 nguồn ([50]–[74])

- [50] Bộ luật Lao động 2019, Điều 107 (làm thêm)
- [51] Bộ luật Lao động 2019, Điều 98 (lương làm thêm, đêm)
- [52] Bộ luật Lao động 2019, Điều 32 (không trọn thời gian)
- [53] Bộ luật Lao động 2019, Điều 106 (giờ đêm 22h–6h)
- [54] Bộ luật Lao động 2019, Điều 113 (nghỉ hằng năm 12 ngày)
- [55] U.S. BLS — tỷ lệ vắng ngành chế tạo Mỹ 2005
- [56] BHXH doanh nghiệp đóng 21,5% (2026)
- [57] Kinh phí công đoàn 2% (Luật Công đoàn 2024, Điều 29)
- [58] AllAboutLean — span of control
- [59] Fit Small Business — tỷ lệ HR
- [60] Tin tuyển vận hành CNC Đà Nẵng 10–15 tr
- [61] Tin tuyển thợ hàn 300–500 nghìn/ngày
- [62] Muaban — tin tuyển công nhân Đà Nẵng
- [63] JobsGO — lương kế toán Đà Nẵng 10,6 tr (255 mẫu)
- [64] JobsGO — lương nhân viên kinh doanh Đà Nẵng 14,2 tr
- [65] JobsGO — lương hành chính nhân sự Đà Nẵng 9,5 tr
- [66] JobsGO — lương nhân viên kho Đà Nẵng 9,0 tr
- [67] Lái xe tải Đà Nẵng 7–10 tr
- [68] JobsGO — kỹ sư cơ khí Đà Nẵng 17–30 tr
- [69] JobsGO — lương nhân viên bảo trì Đà Nẵng 10,2 tr
- [70] Muaban — bảo vệ nhà máy Cẩm Lệ 6,5–9 tr
- [71] Muaban — tạp vụ Đà Nẵng 5–9 tr
- [72] CareerViet — việc làm cơ khí Đà Nẵng (quản lý kỹ thuật 12–18 tr)
- [73] Muaban — thợ sơn tĩnh điện TP.HCM 400–600 nghìn/ngày
- [74] Mức ăn giữa ca tối thiểu 15.000 đ (SGGP, bài cũ)

### A5. Mặt bằng, tiền, thuế, quy định khác — 13 nguồn ([75]–[87])

- [75] Thuê kho xưởng Hòa Khánh, Liên Chiểu (guland, batdongsan)
- [76] Tin cho thuê xưởng KCN: cọc 2–3 tháng (guland)
- [77] VIB — lãi suất vay bình quân doanh nghiệp
- [78] Lãi suất tiết kiệm 12 tháng đầu 10/2026
- [79] 24hmoney — XHC (Xuân Hòa Việt Nam) báo cáo quý
- [80] Tổng cục Thống kê — Niên giám 2023 (bảng 151–184)
- [81] Luật Thuế TNDN 67/2025/QH15
- [82] Báo giá MISA SME 2026
- [83] Nghị định 123/2020/NĐ-CP (hóa đơn điện tử)
- [84] Nghị định 80/2021/NĐ-CP (doanh nghiệp nhỏ và vừa)
- [85] Locker & Lock Vietnam (quy mô 25–99 nhân viên)
- [86] Thông tư 133/2016/TT-BTC — mẫu chứng từ kế toán
- [87] GoCAD — chi phí giờ máy

### A6. Bổ sung cho bộ chứng từ (`BoChungTu.md` mục 8) — 8 nguồn ([88]–[95])

- [88] Kế toán Lê Ánh — chứng từ lao động tiền lương theo TT133/2016
- [89] Thư viện pháp luật — mẫu D02-LT
- [90] MISA AMIS — mẫu 05-TT giấy đề nghị thanh toán
- [91] Kế toán Lê Ánh — bảng tính và phân bổ khấu hao TSCĐ theo TT133
- [92] MISA SME — 37 mẫu chứng từ TT133
- [93] MISA AMIS — hóa đơn từ 5 triệu đồng phải thanh toán không dùng tiền mặt
- [94] Gonnapass — so sánh TT133 và TT99
- [95] MISA Help — nhập khẩu chứng từ từ file Excel theo mẫu (AMIS Kế toán)

## 4. Giả định

### 4.1. Giả định chính G1–G32 (`NguonThamKhao.md` mục B) — 32 giả định

- G1 Giá bán bình quân / niêm yết Hòa Phát
- G2 Giá niêm yết CKKLT / niêm yết Hòa Phát
- G3 Cơ cấu kênh và chiết khấu
- G4 Chia đôi kênh dự án → 80% làm sẵn / 20% làm theo đơn
- G5 Năng lực xưởng
- G6 Phút thao tác từng công đoạn, phút cố định/máy/ca, cách chia việc 29 thợ
- G7 Vật tư/tủ của từng mẫu
- G8 Giá thép chi phí
- G9 Hệ số quy đổi theo thời gian chiếm trạm nút thắt và chi phí chuyển đổi/tủ quy đổi
- G10 Giá máy
- G11 Giá máy có nguồn nhưng chọn mức gần nguồn
- G12 Số năm khấu hao và bảo trì
- G13 Lương theo vai trò (tr/tháng)
- G14 Lương ca 2 = lương ca 1 × 5,5/8; phụ cấp phụ trách ca 1,5 tr
- G15 Chi phí phụ thêm cho người
- G16 Số người theo vai trò
- G17 Tỷ lệ vắng
- G18 Mặt bằng
- G19 Giá thuê
- G20 Điện, gas, chi phí khác
- G21 Cỡ đơn, số đơn, xe
- G22 Thời hạn thu, trả tiền
- G23 Hạn giao đơn dự án
- G24 Tồn kho và vốn lưu động
- G25 Vốn, vay, lịch sử
- G26 Thuế
- G27 Sản phẩm: cấu tạo bên trong
- G28 Phân khúc khách, mùa vụ, tuần mẫu
- G29 Giờ nhập liệu tay, nhập lại hai lần
- G30 Bộ chứng từ và quy trình
- G31 Tăng ca dồn đơn
- G32 Mốc đối chiếu ngành

### 4.2. Giả định riêng của kịch bản K1–K21 (`KichBan_Thang11.md`) — 21 giả định

- K1 Tồn thành phẩm cuối 31/10: 6N 92 · 4N 50 · 3N 33 · 6V 22 · 1T 13 · 2K 10 = 220 tủ
- K2 Bán thường 6N = 110 tủ/tuần (lẻ, đại lý, dự án nhỏ); Đơn 1 (100 tủ) và Đơn 3 (80 tủ) là hai đơn dự án lấy …
- K3 Đột, chấn, sơn (ca 1 + ca 2) còn trống ≥ 30% ≈ 16 tủ/ngày để làm bán thành phẩm thêm
- K4 Năng suất khi tăng ca ở nút hàn MIG: 3 máy × 60 phút × 85% ÷ 21 phút/tủ = 7,29 tủ 6N/giờ; lắp ráp 4 bàn × …
- K5 Tổ tăng ca 10 người (3 hàn MIG + 2 hàn điểm + 1 mài + 4 lắp ráp)
- K6 Xe tải 2,5 t của công ty + 1 lái xe lương cứng (10 tr/tháng, trong 47 người); xe công ty 2,5 chuyến/ngày, …
- K7 Phụ phí gấp 12% trên giá dự án cho hạn 2 tuần (giám đốc quyết định); 15% là phương án so sánh cho hạn dưới …
- K8 VAT 10% (có thể 8%); tăng ca 76.000 đ/giờ (= 10,5 tr ÷ 208 giờ × 150% = 75.721, làm tròn)
- K9 Lương tháng chia 26 ngày × ngày công; ăn ca 25.000 đ × ngày công; người lao động đóng 10,5%
- K10 Phôi thép 6N: hông 4,211 kg · lưng 3,543 · khay 0,956 · cánh 0,579; tổng 22,13 kg × 1,02 hao = 22,57 …
- K11 Chu kỳ bảo trì, báo hỏng, lỗi sơn, bảo hành ở loại ngày ⑩ là ví dụ; chưa có số liệu thật về tần suất
- K12 Chính sách tồn thép phôi (quyết định 26/10/2026): kho giữ tồn đầu tuần ≈ mức sản xuất tối đa kể cả tăng ca …
- K13 Dòng công nợ ổn định để dựng QL1: số dư phải thu đầu tuần = cuối tuần = 1.538,1 tr (904,8 đại lý + 633,3 …
- K14 Phạt trễ hợp đồng dự án (Đơn 1, 2, 3): 0,1%/ngày trên giá trị phần giao trễ (chưa VAT), tối đa 5% giá trị …
- K15 Chiết khấu đại lý 16% cho mọi mẫu (giám đốc điều chỉnh, thay 20%): giá đại lý = niêm yết CKKLT × 0,84; 6N …
- K16 Giám đốc có bảng Excel giá thành – lãi theo mẫu × kênh (lẻ, đại lý, dự án): đơn thường báo giá theo bảng, …
- K17 Hạn mức công nợ Đại lý E = 100.000.000 đ (giám đốc đặt, ghi ở ND1); dư nợ tính theo hóa đơn chưa thu. Dư …
- K18 Quy tắc xuất kho từng đợt (hiện trạng hợp lý): KD phụ trách đơn yêu cầu xuất (BH14, nhóm Zalo "Kho – Giao …
- K19 Quản đốc chỉnh kế hoạch tuần trước, tăng ca sau (Đơn 3): dồn 40 tủ 6N vào phần làm sẵn tuần 47–48 (tuần 47 …
- K20 Lương trả ngày 15 tháng sau (thay ngày 10; quyết định 26/10/2026): giữ chân thợ, tránh nghỉ đột ngột ngay …
- K21 MISA nhập khẩu từ Excel theo mẫu: kế toán không gõ tay toàn bộ; chuẩn hóa file Excel (bảng công, phiếu …
## 5. Chứng từ — 73 loại theo 8 nhóm

Cột **Mẫu / nguồn**: mẫu số theo văn bản (Nguồn [n]) · bên ngoài phát hành (đính kèm) · tự làm (Giả định G30 — nhóm dựng theo cách doanh nghiệp vừa và nhỏ hay làm).
Cột **Mức 2 / Mức 3**: ✓ = đã có bảng trường dữ liệu (`BoChungTu/TruongDuLieu.md`) / đã có bản điền số trong kịch bản tháng 11 (`BoChungTu/KichBan_Thang11.md`).
Viết tắt: KD kinh doanh · HCNS hành chính – nhân sự · NCC nhà cung cấp · HĐĐT hóa đơn điện tử.

### Dữ liệu nền — 6 giấy

| Mã | Giấy tờ | Mẫu / nguồn | Lưu ở (hiện trạng) | Mức 2 trường | Mức 3 bản điền số |
|---|---|---|---|---|---|
| ND1 | Danh mục khách hàng | Tự làm — Giả định G30 | Zalo, điện thoại, Excel cá nhân KD; MISA | ✓ | ✓ |
| ND2 | Danh mục nhà cung cấp | Tự làm — Giả định G30 | Zalo, MISA | ✓ | ✓ |
| ND3 | Mẫu tủ + định mức vật tư + bản vẽ | Tự làm — Giả định G30 | Máy kỹ thuật (bản vẽ, chương trình CNC), Excel định mức; giám đốc giữ thêm Excel giá thành – lãi theo mẫu × kênh | ✓ | ✓ |
| ND4 | Danh mục vật tư | Tự làm — Giả định G30 | Excel kho (sheet `DanhMuc`), MISA | ✓ | ✓ |
| ND5 | Máy và trạm (công suất, phút, tài sản) | Tự làm — Giả định G30 | Excel kỹ thuật, MISA (tài sản cố định) | ✓ | ✓ |
| ND6 | Danh sách nhân viên (vai trò, ca, lương, mã chấm công) | Tự làm — Giả định G30 | Excel HCNS, MISA, máy chấm công | ✓ | ✓ |

### Bán hàng — 14 giấy

| Mã | Giấy tờ | Mẫu / nguồn | Lưu ở (hiện trạng) | Mức 2 trường | Mức 3 bản điền số |
|---|---|---|---|---|---|
| BH1 | Yêu cầu của khách (cuộc gọi, tin Zalo) | Tự làm — Giả định G30 | Zalo, điện thoại của KD | ✓ | ✓ |
| BH2 | Báo giá (có phụ phí gấp khi hạn ngắn) | Tự làm — Giả định G30 | Excel máy KD; Zalo, email | ✓ | ✓ |
| BH3 | Hợp đồng / đơn đặt hàng | Tự làm — Giả định G30 | Word, bản giấy kế toán, scan email | ✓ | ✓ |
| BH4 | Hỏi tải/ngày giao | Tự làm — Giả định G30 | Zalo hai người | ✓ | ✓ |
| BH5 | Phiếu xuất kho (giao khách) | Mẫu 02-VT — Nguồn [86] | Giấy 3 liên; Excel; MISA | ✓ | ✓ |
| BH6 | Biên bản giao nhận / nghiệm thu | Tự làm — Giả định G30 | Giấy, scan Zalo/email | ✓ | ✓ |
| BH7 | Hóa đơn điện tử bán ra | Nguồn [83] | MISA | ✓ | ✓ |
| BH8 | Sổ công nợ khách (Excel KD) | Tự làm — Giả định G30 | Excel KD | ✓ | ✓ |
| BH9 | Biên bản đối chiếu công nợ đại lý | Tự làm — Giả định G30 | Giấy/PDF, MISA | ✓ | ✓ |
| BH10 | Yêu cầu bảo hành + phiếu bảo hành | Tự làm — Giả định G30 | Phiếu: khách; yêu cầu: Zalo KD | ✓ | ✓ |
| BH11 | Bảng số bán tuần theo mẫu | Tự làm — Giả định G30 | Excel, Zalo | ✓ | ✓ |
| BH12 | Lịch chuyến xe giao hàng | Tự làm — Giả định G30 | Bảng trắng, Zalo | ✓ | ✓ |
| BH14 | Tin báo xuất hàng | Tự làm — Giả định G30 | Zalo nhóm | ✓ | ✓ |
| BH13 | Thuê xe ngoài (tin báo giá + hóa đơn hãng xe) — đính kèm | Bên ngoài phát hành | Zalo, email, MISA | ✓ | ✓ |

### Sản xuất — 10 giấy

| Mã | Giấy tờ | Mẫu / nguồn | Lưu ở (hiện trạng) | Mức 2 trường | Mức 3 bản điền số |
|---|---|---|---|---|---|
| SX1 | Kế hoạch sản xuất tuần (K1) — làm sẵn + phần dự án | Tự làm — Giả định G30 | Excel máy quản đốc; bảng trắng xưởng | ✓ | ✓ |
| SX2 | Lệnh sản xuất tuần theo mẫu × số lượng + bảng kê phôi | Tự làm — Giả định G30 | Excel; 1 bản in kẹp bảng trắng | ✓ | ✓ |
| SX3 | Phiếu lĩnh vật tư — hằng ngày | Tự làm — Giả định G30 | Giấy; sheet `Xuat` | ✓ | ✓ |
| SX4 | Phiếu theo dõi công đoạn (phiếu đi kèm) | Tự làm — Giả định G30 | Giấy → sổ tay quản đốc | ✓ | ✓ |
| SX5 | Sổ giao ca | Tự làm — Giả định G30 | Sổ bìa cứng | ✓ | ✓ |
| SX6 | Phiếu báo hỏng, làm lại | Tự làm — Giả định G30 | Giấy; Zalo | ✓ | ✓ |
| SX7 | Phiếu báo máy hỏng (yêu cầu sửa) | Tự làm — Giả định G30 | Zalo, điện thoại | ✓ | ✓ |
| SX8 | Nhật ký bảo trì máy (định kỳ + sửa chữa) | Tự làm — Giả định G30 | Sổ tay bảo trì | ✓ | ✓ |
| SX9 | Nhập kho thành phẩm (dòng Excel) | Tự làm — Giả định G30 | Excel sheet thành phẩm | ✓ | ✓ |
| SX10 | Bảng trắng xưởng: kế hoạch tuần | Tự làm — Giả định G30 | Bảng trắng; ảnh nhóm Zalo xưởng | ✓ | ✓ |

### Kho — 8 giấy

| Mã | Giấy tờ | Mẫu / nguồn | Lưu ở (hiện trạng) | Mức 2 trường | Mức 3 bản điền số |
|---|---|---|---|---|---|
| KHO1 | Phiếu nhập kho (vật tư mua) | Mẫu 01-VT — Nguồn [86] | Excel in 2 liên; sheet `Nhap` | ✓ | ✓ |
| KHO2 | Dòng xuất vật tư theo phiếu lĩnh ngày (gộp các phiếu lĩnh trong ngày) | Tự làm — Giả định G30 | Excel sheet `Xuat` | ✓ | ✓ |
| KHO3 | Sổ nhập–xuất–tồn (Excel 4 sheet) | Tự làm — Giả định G30 | Excel PC kho (1 máy) | ✓ | ✓ |
| KHO4 | Báo cáo tồn cuối ngày (ảnh Excel) | Tự làm — Giả định G30 | Ảnh Zalo | ✓ | ✓ |
| KHO5 | Biên bản kiểm kê vật tư, thành phẩm | Mẫu 05-VT — Nguồn [92] | Giấy; MISA | ✓ | ✓ |
| KHO6 | Biên bản kiểm nghiệm vật tư | Mẫu 03-VT — Nguồn [92] | Giấy | ✓ | ✓ |
| KHO7 | Bảng tổng hợp xuất vật tư tháng | Tự làm — Giả định G30 | Giấy ký; Excel | ✓ | ✓ |
| KHO8 | Bảng chốt tồn tuần | Tự làm — Giả định G30 | Zalo; Excel | ✓ | ✓ |

### Mua hàng — 7 giấy

| Mã | Giấy tờ | Mẫu / nguồn | Lưu ở (hiện trạng) | Mức 2 trường | Mức 3 bản điền số |
|---|---|---|---|---|---|
| MUA1 | Đề nghị mua — thép tuần = đúng lượng đã xuất tuần trước | Tự làm — Giả định G30 | Zalo | ✓ | ✓ |
| MUA2 | Đơn đặt hàng NCC | Tự làm — Giả định G30 | Excel kế toán; Zalo | ✓ | ✓ |
| MUA3 | Phiếu cân + phiếu giao hàng của NCC — đính kèm | Bên ngoài phát hành | Giấy | ✓ | ✓ |
| MUA4 | Hóa đơn mua vào — đính kèm | Bên ngoài phát hành | Email; MISA | ✓ | ✓ |
| MUA5 | Hồ sơ thanh toán — 3 giấy khớp + đề nghị thanh toán | Mẫu 05-TT — Nguồn [90] | Giấy kẹp; Excel | ✓ | ✓ |
| MUA6 | Ủy nhiệm chi | Tự làm — Giả định G30 | Ngân hàng điện tử; MISA | ✓ | ✓ |
| MUA7 | Sổ công nợ NCC | Tự làm — Giả định G30 | Excel; MISA | ✓ | ✓ |

### Nhân sự, chấm công — 15 giấy

| Mã | Giấy tờ | Mẫu / nguồn | Lưu ở (hiện trạng) | Mức 2 trường | Mức 3 bản điền số |
|---|---|---|---|---|---|
| NS1 | Hồ sơ nhân viên + hợp đồng lao động | Tự làm — Giả định G30 | Giấy; Excel | ✓ | ✓ |
| NS2 | Dữ liệu máy chấm công (file xuất) | Tự làm — Giả định G30 | Máy; Excel | ✓ | ✓ |
| NS3 | Bảng chấm công tháng | Mẫu 01a-LĐTL — Nguồn [88] | Excel hành chính | ✓ | ✓ |
| NS4 | Đơn xin nghỉ phép / nghỉ ốm | Tự làm — Giả định G30 | Giấy; sổ phép | ✓ | ✓ |
| NS5 | Phiếu đề nghị tăng ca (người lao động ký đồng ý) | Tự làm — Giả định G30 | Giấy → Excel | ✓ | ✓ |
| NS6 | Sổ cộng dồn giờ làm thêm (≤ 4 giờ/ngày, 40/tháng, 200/năm) | Mẫu 01b-LĐTL — Nguồn [88] | Excel hành chính | ✓ | ✓ |
| NS7 | Khai báo tăng/giảm bảo hiểm xã hội | Nguồn [89] | Cổng BHXH, Excel | ✓ | ✓ |
| NS8 | Bảng thanh toán tiền lương | Mẫu 02-LĐTL — Nguồn [88] | MISA; bản in | ✓ | ✓ |
| NS9 | Phiếu lương | Tự làm — Giả định G30 | Zalo, giấy | ✓ | ✓ |
| NS10 | Hồ sơ tuyển dụng (tin tuyển, phỏng vấn) | Tự làm — Giả định G30 | Zalo, Excel | ✓ | ✓ |
| NS11 | Chứng từ nộp BHXH + kinh phí công đoàn | Tự làm — Giả định G30 | Ngân hàng; Excel | ✓ | ✓ |
| NS12 | Phiếu đánh giá nhân viên cuối năm, đề xuất điều chỉnh lương | Tự làm — Giả định G30 | Excel hành chính | ✓ | — |
| NS13 | Hồ sơ nghỉ việc: đơn xin nghỉ, quyết định chấm dứt hợp đồng, biên bản bàn giao, thanh toán thôi việc | Tự làm — Giả định G30 | Giấy; Excel | ✓ | ✓ |
| NS14 | Sổ theo dõi huấn luyện an toàn, cấp đồ bảo hộ | Tự làm — Giả định G30 | Sổ giấy | ✓ | ✓ |
| NS15 | Biên bản tai nạn lao động + sổ theo dõi tai nạn | Tự làm — Giả định G30 | Giấy; sổ | ✓ | ✓ |

### Kế toán, tiền — 9 giấy

| Mã | Giấy tờ | Mẫu / nguồn | Lưu ở (hiện trạng) | Mức 2 trường | Mức 3 bản điền số |
|---|---|---|---|---|---|
| KT1 | Phiếu thu tiền mặt | Mẫu 01-TT — Nguồn [86] | Giấy 2 liên; MISA | ✓ | ✓ |
| KT2 | Phiếu chi tiền mặt (chi nhỏ, tạm ứng) | Mẫu 02-TT — Nguồn [86], [94] | Giấy 2 liên; MISA | ✓ | ✓ |
| KT3 | Giấy báo ngân hàng (báo Có, báo Nợ) — đính kèm | Bên ngoài phát hành | App ngân hàng; MISA | ✓ | ✓ |
| KT4 | Sổ quỹ tiền mặt | Giữ MISA — Giả định G30 | MISA | — | — |
| KT5 | Bảng tính và phân bổ khấu hao tài sản cố định | Mẫu 06-TSCĐ — Nguồn [91] | MISA | ✓ | ✓ |
| KT6 | Bảng tính giá thành | Tự làm — Giả định G30 | MISA | ✓ | — |
| KT7 | Tờ khai thuế GTGT quý, tạm nộp TNDN; quyết toán TNDN, TNCN năm | Giữ MISA — Giả định G30 | MISA | — | — |
| KT8 | Báo cáo lãi lỗ, báo cáo tài chính | Giữ MISA — Giả định G30 | MISA | — | — |
| KT9 | Sổ sách kế toán (sổ cái, sổ chi tiết, công nợ MISA) | Giữ MISA — Giả định G30 | MISA | — | — |

### Quản lý — 4 giấy

| Mã | Giấy tờ | Mẫu / nguồn | Lưu ở (hiện trạng) | Mức 2 trường | Mức 3 bản điền số |
|---|---|---|---|---|---|
| QL1 | Báo cáo công nợ hằng tuần: phải thu | Tự làm — Giả định G30 | Excel; email/Zalo | ✓ | ✓ |
| QL2 | Báo cáo tháng cho giám đốc | Tự làm — Giả định G30 | Excel | ✓ | ✓ |
| QL3 | Báo cáo tổng kết quý: đơn hàng | Tự làm — Giả định G30 | Excel | ✓ | ✓ |
| QL4 | Kế hoạch năm sau | Tự làm — Giả định G30 | Excel | ✓ | — |

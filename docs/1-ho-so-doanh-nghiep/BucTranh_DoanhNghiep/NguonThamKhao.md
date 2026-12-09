# Nguồn tham khảo và giả định chính — dùng chung cho bức tranh doanh nghiệp CKKLT (26/10/2026)

Dùng chung cho ba file: [BucTranh_DoanhNghiep.md](BucTranh_DoanhNghiep.md), [SanPham_ChiTiet.md](SanPham_ChiTiet.md), [NguonLuc_ChiTiet.md](NguonLuc_ChiTiet.md).

## Quy tắc nhãn (người dùng đặt)

Mỗi con số chỉ mang **một trong hai nhãn**:

| Nhãn | Nghĩa | Cách ghi |
|---|---|---|
| **Nguồn [n]** | Lấy từ nguồn thật ở mục A. Nếu tính từ nguồn thật (chỉ nhân, chia, cộng) thì ghi kèm phép tính | `Nguồn [18]`, `Nguồn [47] + phép tính` |
| **Giả định Gn** | Nhóm tự đặt; ước tính và căn cứ nằm ở mục B (dòng Gn). Số tính từ ít nhất một giả định cũng là Giả định | `Giả định G5`, `Giả định G1, G3 + phép tính` |

Số do mô hình tính (script `mo_hinh_quy_mo.py`) ghi là "Giả định + các đầu vào"; đầu vào có nguồn thì chỉ rõ `Nguồn [n]` trong dòng Gn.
Ngày "mở" ghi theo các file cũ; ngày 26/10/2026 là lần mở lại trong bước này (14 lượt tra, mục D).

---

## A. Danh mục nguồn thật

Cột "Trạng thái": **mở 26/10** = mở lại được trong bước này · **mở trước** = đã mở ở file cũ (ngày ghi trong file cũ), chưa mở lại · **chưa mở lại** = trang trả lỗi 403 hoặc chỉ qua tóm tắt tìm kiếm, **chưa kiểm chứng**.

### A1. Sản phẩm và giá tủ

| # | Nguồn | URL / số hiệu | Trạng thái | Dùng cho số nào |
|---|---|---|---|---|
| [1] | Hòa Phát TU986 (6N) | https://hoaphat.net/tu-locker-tu986.html | mở 26/10: 2.280.000 đ chưa VAT; 378×450×1830; thép 0,6 mm | Giá niêm yết 6N; kích thước thân 7 mẫu; thép 0,6; bảo hành 12 tháng |
| [2] | Hòa Phát TU984 (4N) | https://hoaphat.net/tu-locker-tu984.html | mở trước (19–26/10) | 4N: 2.040.000 đ, 378×450×1830 |
| [3] | Hòa Phát TU983 (3N) | https://hoaphat.net/tu-locker-tu983.html | mở trước (26/10, file cũ) | 3N: 1.969.000 đ |
| [4] | Hòa Phát UNTP01 (1T) | https://hoaphat.net/tu-locker-untp01.html | mở trước (26/10, file cũ) | 1T: 1.742.000 đ, 300×600×1200 |
| [5] | Hòa Phát TU982 (2K) | https://hoaphat.net/tu-locker-tu982.html | mở 26/10: 1.822.000 đ chưa VAT; 378×457×1830; 1 đợt + 1 suốt treo/khoang | 2K: giá, kích thước, đợt |
| [6] | Hòa Phát TU981 (1K) | https://hoaphat.net/tu-locker-tu981.html | mở trước (26/10, file cũ) | 1K: 1.777.000 đ, 2 đợt + 1 suốt treo |
| [7] | Lyon Standard Ventilated Six Tier 1 Wide | https://www.lyonworkspace.com/product/standard-ventilated-six-tier-locker-1-wide/ | mở trước (file 08); file 13 ghi trang 1-wide thường trả 404 | 6V: lỗ thoi trên cánh và hông; 305×457×1829 |
| [8] | Lyon Standard Duty Locker Specifications (PDF) | https://www.lyonworkspace.com/wp-content/uploads/Lyon-Standard-Duty-Locker-Specifications.pdf | mở trước (26/10, file 13) | Gauge 24 ≈ 0,6 mm, khay gắn ≥ 2 điểm |
| [9] | Hòa Phát TU986-3K (3 cột, 18 ngăn) | https://hoaphat.net/tu-locker-tu986-3k.html | mở trước (19–26/10) | 4.655.000 đ; giá theo cột 0,68 |
| [10] | Đại lý Hòa Phát (noithathoaphat.com) | https://noithathoaphat.com/tu-locker | mở 26/10: TU986P 1.940.000 đ; TU986-3KP "18 ngăn" 3.903.000 đ (trang không ghi "3 cột") | Giá đại lý 85% niêm yết; giá theo cột 0,67 |
| [11] | Nội thất Đại Ngân LK06-C | https://noithatdaingan.vn/tu-locker-sat/tu-locker-6-ngan-sat-don-lk06-c/ | mở trước (26/10) | Cùng cỡ 378×450×1830; 1.595.000 đ; hàn CO2 nguyên khối |
| [12] | Nội thất Sala (tủ 12 ngăn; quy trình) | https://noithatsala.com.vn/san-pham/tu-sat-locker-12-ngan/ ; https://noithatsala.com.vn/quy-trinh-tieu-chuan-khep-kin-san-xuat-tu-sat-locker/ | mở trước (26/10) | 6 ngăn 1.850.000 đ; "hàn chết nguyên khối" |
| [13] | Giá kệ Minh Quân | https://giakeminhquan.com/tu-locker/ | mở trước (26/10) | 6 ngăn 1.350.000 đ |
| [14] | Nội thất Vito | https://noithatvito.vn/tu-locker-sat/ | mở trước (26/10) | 6 ngăn 1.100.000 đ; 18 ngăn 2.700.000 đ |
| [15] | Nội thất Đăng Khoa | https://noithatdangkhoa.com/tu-locker/ | mở trước (26/10) | 6 ngăn 1.000.000 đ; 18 ngăn 2.200.000 đ |
| [16] | Lyon Standard Six Tier Locker 3 Wide | https://www.lyonworkspace.com/product/standard-steel-six-tier-locker-3-wide/ | mở trước (26/10) | 3 cột rẻ hơn 1 cột ~8–10%/cột |
| [17] | Meta.vn (Hòa Phát TU982 đại lý) | https://meta.vn/tu-van-phong-c3769?brands=577 | mở trước (26/10) | 2K: 2.050.000 đ ở một đại lý |
| [18] | Govina (tuyển đại lý chiết khấu cao) | https://tusat.govina.net/tu-sat/tu-locker/ | mở trước (06/10) | Có kênh đại lý chiết khấu cao (không ghi %) |

### A2. Vật tư

| # | Nguồn | URL | Trạng thái | Dùng cho số nào |
|---|---|---|---|---|
| [19] | Thép ND — bảng giá cuộn cán nguội | https://thepnd.com.vn/bang-bao-gia-thep-cuon-can-nguoi/ | mở 26/10: Hòa Phát 0,5 và 0,8 mm khoảng 21.000 đ/kg | Thép cuộn 21.000 đ/kg |
| [20] | Nhật Minh Phát Steel — cắt tấm | https://nhatminhphatsteel.vn/bao-gia-dich-vu-cat-tam/ | mở 26/10: 0,8×1250 = 300 đ/kg, chưa VAT | Phí cắt 300 đ/kg |
| [21] | Tôn Thép MTP — xả băng | https://satthepgiadaily.com/gia-cong-cat-xe-bang-cuon-thep-tam/ | mở trước (20/10) | Xả băng 450–600 nghìn đ/tấn (bậc 20–100 t) |
| [22] | GHN — chành xe Sài Gòn | https://ghn.vn/blogs/thong-tin-giao-hang/chanh-xe-sai-gon | mở trước (20/10) | Chở > 5 t: 800–1.600 đ/kg |
| [23] | Ghế văn phòng 247 — ổ khóa locker | https://ghevanphong247.com/o-khoa-tu-locker-gia-re-kg-h01/ | mở trước (20/10) | Khóa 45.000 đ chưa VAT |
| [24] | Phụ kiện ngành gỗ — bản lề lá | https://phukiennganhgo.com/collections/ban-le-la-cua-tu | mở trước (20/10) | Bản lề 2.640–4.200 đ |
| [25] | Bột sơn thu hồi Ngọc Ánh | https://botsonthuhoi.com/bang-gia-bot-son-tinh-dien-moi-nhat/ | mở trước (20/10) | Bột sơn Đại Phú từ 70.000 đ/kg |
| [26] | Bao bì Bắc Trường Sơn — carton 5 lớp | https://bactruongson.com.vn/bao-gia-thung-carton-5-lop/ | mở trước (20/10) | Carton, giá sỉ rẻ hơn lẻ ~11–14% |
| [27] | Made-in-China — chân cao su M6 | https://www.made-in-china.com/products-search/hot-china-products/Rubber_Feet_M6.html | mở trước (20/10) | Chân M6 0,10–0,20 USD, MOQ 1.000 |
| [28] | Ketnoitieudung — dây hàn MIG 0,8 | https://www.ketnoitieudung.vn/cuon-day-han-mig-sat-08mm-kim-tin-gm-70s-15-kg_28788.html | mở trước (file 05) | Dây hàn 78.000 đ/kg |

### A3. Máy móc, thiết bị, điện, gas

| # | Nguồn | URL / số hiệu | Trạng thái | Dùng cho số nào |
|---|---|---|---|---|
| [29] | Yawei PBA-110/3100 (chấn 110 t) | https://yawei.vn/product/may-chan-yawei-pba-110-3100/ | mở trước (19/10) | Thông số, 8,7 kW |
| [30] | Yawei PBE-30/1250 (chấn 30 t) | https://yawei.vn/product/may-chan-dien-yawei-pbe-30-1250/ | mở trước | 300 kN, 8 kW |
| [31] | Yawei HPE (đột CNC) | https://yawei.vn/product/may-dot-cnc-yawei-hpe-series/ | mở 26/10: 294 kN, 6,1 kW, Siemens 840D; **không công bố giá** | Thông số đột; kW |
| [32] | Dimec — giá máy cắt thủy lực 01/2026; máy NVD QC12 | https://dimec.vn/may-cat-ton-thuy-luc-cat-nhanh-chinh-xac-ben-bi-hieu-qua-nhat/ ; https://thietbivntech.vn/san-pham/may-cat-ton-thuy-luc-nvd-xoay/ | mở trước | Máy cắt dầm xoay 180–450 tr; 7,5 kW |
| [33] | Thắng Sáu — giá máy chấn 2026 | https://www.thangsauvn.com/blogs/news/bao-gia-may-chan-sat-thuy-luc-moi-nhat-2026-kinh-nghiem-chon-mua-may-chinh-hang | mở trước (26/03/2026) | 100T/3200: 750 tr – 1,1 tỷ |
| [34] | Automech — giá máy chấn CNC 2026 | https://automech.vn/gia-may-chan-cnc-chon-may-chat-luong-gia-tot-nhat/ | mở trước (23/04/2026) | 40–63 t: 400–600 tr; 100 t ~1,1 tỷ |
| [35] | Qingdao Dadong — máy đột tháp dao | https://www.sourceready.com/supplier/detail/qingdao-dadong-automation-technology-co-ltd | mở trước | 55.000 USD (giá gốc) |
| [36] | Vietcombank — tỷ giá | https://portal.vietcombank.com.vn/Usercontrols/TVPortal.TyGia/pXML.aspx | mở trước (19/10) | USD bán ra 26.100–26.170 đ |
| [37] | Jasic MIG-250F (Meta.vn) | https://meta.vn/may-han-ban-tu-dong-jasic-mig-250f-n253-p79559 | mở 26/10: 18.800.000 đ gồm VAT, tạm hết hàng | Hàn MIG 18,8 tr |
| [38] | Máy hàn điểm khí nén Trung Thắng 25 kVA | https://thietbiplaza.com/May-han-va-vat-lieu-han/May-han-bam/May-han-bam-khi-nen-Trung-Thang-25KVA-69-639-7276-show1.html | mở trước | 33,5 tr chưa VAT |
| [39] | Thiết bị sơn — dây chuyền sơn tĩnh điện | https://thietbison.com/day-chuyen-phun-son-tinh-dien/ ; https://giaphu.com.vn/day-chuyen-son-tinh-dien-gia-bao-nhieu/ | mở trước (30/09/2026) | Dây chuyền nhỏ ~150 tr; thủ công 150–350 tr |
| [40] | Minh Anh Phát — lò sấy sơn | https://minhanhphat.com/may-phun-son-tinh-dien/lo-say-son-tinh-dien.html | mở trước | Lò 1500×2000×3000: 79 tr |
| [41] | Pegasus TMBT10A (máy nén khí) | https://meta.vn/may-nen-khi-truc-vit-pegasus-tmbt10a-p96703 | mở trước | 31,5 tr (chưa gồm bình) |
| [42] | Trần Nam — cầu trục 3 t 2026 | https://trannam.net/tin-tuc/gia-cau-truc-3-tan-moi-nhat-nam-2026/ | mở trước | 150–220 tr |
| [43] | Xe nâng tay Niuli CBY.BF3.0 | https://meta.vn/xe-nang-tay-thap-3-tan-niuli-cby-bf3-0-p112580 | mở trước | 4.930.000 đ |
| [44] | Máy mài Bosch GWS 900-100 | https://meta.vn/may-mai-goc-bosch-gws-900-100-p73057 | mở trước | 1.360.000 đ |
| [45] | Cân bàn điện tử 300 kg | https://meta.vn/can-ban-dien-tu-c3543 | mở trước | 1.230.000 đ |
| [46] | Thông tư 45/2013/TT-BTC, Phụ lục I (khung khấu hao) | https://hoatieu.vn/phap-luat/khung-thoi-gian-trich-khau-hao-cac-loai-tai-san-co-dinh-90463 | mở trước | Máy công cụ 7–15 năm |
| [47] | Giá điện sản xuất — QĐ 1279/QĐ-BCT; khung giờ TT 16/2014/TT-BCT Điều 5 | https://luatvietnam.vn/linh-vuc-khac/muc-gia-dien-san-xuat-so-sanh-gia-dien-san-xuat-va-kinh-doanh-883-108399-article.html | mở trước | 1.987 / 3.640 / 1.300 đ/kWh; cao điểm 09:30–11:30, 17:00–20:00 |
| [48] | Giá gas tháng 10/2026 (Thời báo Tài chính) | https://thoibaotaichinhvietnam.vn/gia-gas-ban-le-thang-10-2026-tang-manh-204655.html | mở trước (01/10/2026) | Bình 48 kg Đà Nẵng 2.352.000 đ |
| [49] | Giá dầu diesel (VTC News) | https://vtcnews.vn/gia-xang-dau-hom-nay.html | mở trước (08/10/2026) | 29.120 đ/lít |

### A4. Lao động, lương, pháp luật

| # | Nguồn | URL / số hiệu | Trạng thái | Dùng cho số nào |
|---|---|---|---|---|
| [50] | Bộ luật Lao động 2019, Điều 107 (làm thêm) | https://thuvienphapluat.vn/lao-dong-tien-luong/quy-dinh-ve-thoi-gian-tang-ca-nam-2026-93437-62505.html | mở trước | ≤ 12 giờ/ngày gồm giờ thường, ≤ 40 giờ/tháng, ≤ 200 giờ/năm |
| [51] | Bộ luật Lao động 2019, Điều 98 (lương làm thêm, đêm) | https://lsvn.vn/cach-tinh-tien-luong-lam-them-gio-vao-ngay-nghi-le-tet1619947238-a103539.html | mở trước | Đêm +30%, làm thêm đêm +20% |
| [52] | Bộ luật Lao động 2019, Điều 32 (không trọn thời gian) | https://thuvienphapluat.vn/lao-dong-tien-luong/the-nao-la-lam-viec-khong-tron-thoi-gian-5100.html | chưa mở lại (tóm tắt tìm kiếm) | Ca 2 là hợp đồng không trọn thời gian |
| [53] | Bộ luật Lao động 2019, Điều 106 (giờ đêm 22h–6h) | https://thuvienphapluat.vn/lao-dong-tien-luong/quy-dinh-ve-gio-lam-viec-ban-dem-2026-ra-sao-63944.html | chưa mở lại (403) | Ca 2 dừng 22:00 để không tính giờ đêm |
| [54] | Bộ luật Lao động 2019, Điều 113 (nghỉ hằng năm 12 ngày) | https://thuvienphapluat.vn/lao-dong-tien-luong/nguoi-lao-dong-co-duoc-gop-so-ngay-nghi-phep-hang-nam-1237.html | chưa mở lại | Phép 12 ngày/312 ngày làm |
| [55] | U.S. BLS — tỷ lệ vắng ngành chế tạo Mỹ 2005 | https://www.bls.gov/opub/ted/2006/feb/wk2/art02.htm | mở trước | 3,1% |
| [56] | BHXH doanh nghiệp đóng 21,5% (2026) | https://luatvietnam.vn/bao-hiem/ty-le-dong-bhxh-cua-doanh-nghiep-va-nguoi-lao-dong-563-100379-article.html | mở 26/10: 21,5% (14+3+0,5+1+3) | BH 21,5% |
| [57] | Kinh phí công đoàn 2% (Luật Công đoàn 2024, Điều 29) | https://thuvienphapluat.vn/lao-dong-tien-luong/kinh-phi-cong-doan-tu-172025-do-doanh-nghiep-dong-la-bao-nhieu-34467.html | chưa mở lại (tóm tắt tìm kiếm) | Công đoàn 2% |
| [58] | AllAboutLean — span of control | https://www.allaboutlean.com/span-of-control/ | mở trước | Tổ trưởng 3–15 người/giám sát |
| [59] | Fit Small Business — tỷ lệ HR | https://fitsmallbusiness.com/hr-to-employee-ratio/ | mở trước | 1,5–4,5 HR/100 người |
| [60] | Tin tuyển vận hành CNC Đà Nẵng 10–15 tr | https://vn.indeed.com/q-th%E1%BB%A3-%C4%90%E1%BB%A9ng-m%C3%A1y-cnc-vi%E1%BB%87c-l%C3%A0m.html ; https://careerviet.vn/viec-lam/v%E1%BA%ADn-h%C3%A0nh-m%C3%A1y-CNC-k-vi.html | mở trước (19/10) | Khoảng lương thợ CNC |
| [61] | Tin tuyển thợ hàn 300–500 nghìn/ngày | https://www.topcv.vn/tim-viec-lam-tho-han-cr1042cb1050cl368 ; https://muaban.net/tags/tho-han | mở trước | Khoảng lương thợ hàn |
| [62] | Muaban — tin tuyển công nhân Đà Nẵng | https://muaban.net/viec-lam/cong-nhan-da-nang | mở 26/10: bảng lương cập nhật T10/2026 ghi công nhân gia công/lắp ráp **6–10 tr**, trung bình 6–9 tr (bản 19/10 ghi 6–15 tr) | Khoảng lương LĐPT, lắp ráp |
| [63] | JobsGO — lương kế toán Đà Nẵng 10,6 tr (255 mẫu) | https://jobsgo.vn/muc-luong-nhan-vien-ke-toan/da-nang.html | chưa mở lại (403 ngày 26/10) | Kế toán 10,6 |
| [64] | JobsGO — lương nhân viên kinh doanh Đà Nẵng 14,2 tr | https://jobsgo.vn/muc-luong-nhan-vien-kinh-doanh/da-nang.html | chưa mở lại (tóm tắt tìm kiếm) | Kinh doanh |
| [65] | JobsGO — lương hành chính nhân sự Đà Nẵng 9,5 tr | https://jobsgo.vn/muc-luong-nhan-vien-hanh-chinh-nhan-su/da-nang.html | chưa mở lại | HCNS 9,5 |
| [66] | JobsGO — lương nhân viên kho Đà Nẵng 9,0 tr | https://jobsgo.vn/muc-luong-nhan-vien-kho/da-nang.html | chưa mở lại | Thủ kho |
| [67] | Lái xe tải Đà Nẵng 7–10 tr | https://muaban.net/viec-lam/lai-xe-phu-xe-da-nang-luong-tu-7-trieu-den-10-trieu-cid3992 | chưa mở lại | Lái xe |
| [68] | JobsGO — kỹ sư cơ khí Đà Nẵng 17–30 tr | https://jobsgo.vn/viec-lam/ky-su-co-khi-28478666382.html | chưa mở lại | Kỹ thuật |
| [69] | JobsGO — lương nhân viên bảo trì Đà Nẵng 10,2 tr | https://jobsgo.vn/muc-luong-nhan-vien-bao-tri/da-nang.html | chưa mở lại | Bảo trì |
| [70] | Muaban — bảo vệ nhà máy Cẩm Lệ 6,5–9 tr | https://muaban.net/viec-lam/an-ninh-bao-ve-quan-cam-le-da-nang/bao-ve-nha-may-pivina-id71127439 | mở trước (19/10) | Bảo vệ; "lương tháng 13" |
| [71] | Muaban — tạp vụ Đà Nẵng 5–9 tr | https://muaban.net/viec-lam/tap-vu-ve-sinh-da-nang | chưa mở lại | Tạp vụ |
| [72] | CareerViet — việc làm cơ khí Đà Nẵng (quản lý kỹ thuật 12–18 tr) | https://careerviet.vn/viec-lam/co-khi-o-to-tu-dong-hoa-tai-da-nang-c14l511-vi.html | chưa mở lại | Quản đốc |
| [73] | Muaban — thợ sơn tĩnh điện TP.HCM 400–600 nghìn/ngày | https://muaban.net/viec-lam/tho-co-khi-huyen-binh-chanh-ho-chi-minh/tuyen-tho-son-tinh-dien-id71028308 | chưa mở lại (tin hết hạn) | Thợ sơn (tham chiếu TP.HCM) |
| [74] | Mức ăn giữa ca tối thiểu 15.000 đ (SGGP, bài cũ) | https://www.sggp.org.vn/noi-lo-bua-com-cong-nhan-post433952.html | chưa mở lại | Ăn ca (mức sàn) |

### A5. Mặt bằng, tiền, thuế, quy định khác

| # | Nguồn | URL / số hiệu | Trạng thái | Dùng cho số nào |
|---|---|---|---|---|
| [75] | Thuê kho xưởng Hòa Khánh, Liên Chiểu (guland, batdongsan) | https://guland.vn/cho-thue-kho-nha-xuong-phuong-hoa-khanh-bac-quan-lien-chieu-da-nang | chưa mở lại (403 ngày 26/10); số 60.000–65.000 đ/m² và các tin 30.000–90.000 đ/m² từ tóm tắt tìm kiếm | Thuê xưởng 60.000 đ/m² |
| [76] | Tin cho thuê xưởng KCN: cọc 2–3 tháng (guland) | https://guland.vn/post/cho-thue-nha-xuong-3700m2-tai-kcn-song-cong-thai-nguyen-mien-phi-01-thang-setup-2552328 | chưa mở lại | Cọc 3 tháng (KCN Sông Công, Thái Nguyên — không phải Đà Nẵng) |
| [77] | VIB — lãi suất vay bình quân doanh nghiệp | https://www.vib.com.vn/vn/lai-suat-vay-binh-quan/ | mở 26/10: 9,22%, tháng 09/2026 | Lãi vay 9,22% |
| [78] | Lãi suất tiết kiệm 12 tháng đầu 10/2026 | https://thitruongtaichinhtiente.vn/lai-suat-dau-thang-10-2026-tiet-kiem-giu-nhip-on-dinh-chung-chi-tien-gui-hut-khach-85944.html | mở 26/10: Vietcombank, BIDV, VietinBank 5,9% | Mốc so sánh 5,9% |
| [79] | 24hmoney — XHC (Xuân Hòa Việt Nam) báo cáo quý | https://24hmoney.vn/stock/XHC | mở 26/10: biên gộp 8 quý Q4/24–Q3/26 từ 12,0% đến 19,5% (Q3/26 16%) | Biên gộp 14,6% (trung bình 8 quý Q3/24–Q2/26, từ file 06) và khoảng 12–19,5% |
| [80] | Tổng cục Thống kê — Niên giám 2023 (bảng 151–184) | https://www.nso.gov.vn/wp-content/uploads/2024/07/NG-TCTK-2023_Final.pdf | mở trước (20/10) | Lãi ròng ngành kim loại đúc sẵn 2,01%, giường tủ 1,71% |
| [81] | Luật Thuế TNDN 67/2025/QH15 | https://luatvietnam.vn/thue-phi-le-phi/dieu-kien-ap-dung-uu-dai-thue-thu-nhap-doanh-nghiep-565-103830-article.html | mở trước | 15% (≤ 3 tỷ), 17% (> 3–50 tỷ) |
| [82] | Báo giá MISA SME 2026 | https://sme.misa.vn/bao-gia/ | mở trước | Enterprise 9.150.000 đ/năm/3 người dùng |
| [83] | Nghị định 123/2020/NĐ-CP (hóa đơn điện tử) | https://lsvn.vn/thoi-diem-lap-hoa-don-theo-nghi-dinh-1232020nd-cp-va-thong-tu-782021tt-btc1659153297-a121910.html | mở trước | Căn cứ dùng hóa đơn điện tử (quy trình, không có con số) |
| [84] | Nghị định 80/2021/NĐ-CP (doanh nghiệp nhỏ và vừa) | https://tapchicongthuong.vn/tieu-chi-xac-dinh-doanh-nghiep-nho-va-vua-84386.htm | mở trước | Khung quy mô doanh nghiệp |
| [85] | Locker & Lock Vietnam (quy mô 25–99 nhân viên) | https://www.topcv.vn/cong-ty/locker-and-lock-vietnam/8336/danh-gia | mở trước | Quy mô tham chiếu |
| [86] | Thông tư 133/2016/TT-BTC — mẫu chứng từ kế toán | https://ketoanleanh.edu.vn/kinh-nghiem-ke-toan/tong-hop-chung-tu-ke-toan-hang-ton-kho-theo-thong-tu-133-2016-tt-btc.html | mở trước | Mẫu 01-VT, 02-VT (giấy tờ kho) |
| [87] | GoCAD — chi phí giờ máy | https://gocad.de/en/wissen/maschinenstundensatz-berechnen | mở trước | Bảo trì 2–4% giá mua/năm |

**Số nguồn thật trong danh mục: 87** (mục [1]–[87]). Trong đó mở lại được 26/10: 12 (nhóm "mở 26/10"); chưa mở lại/chưa kiểm chứng: 17.

---

## B. Bảng "Giả định chính"

"Mức nhạy": **Rất cao** = đổi 5% làm tiền dư hoặc lãi mẫu đổi dấu · **Cao** · **Vừa** · **Thấp**.

| # | Giả định | Giá trị | Căn cứ ước tính | Mức nhạy |
|---|---|---|---|---|
| G1 | Giá bán bình quân / niêm yết Hòa Phát | 85%; 6N và 6V 88% | Đại lý Hòa Phát bán 1.940.000 / 2.280.000 = 85,1% [10][1]; xưởng nhỏ trung vị 59% [11]–[15] nên 85% là mức sát trần thị trường; 6N lên 88% vì ở 85% lãi 6N = −1.454 đ (điểm hòa vốn 1.941.454 đ = 85,2%) | **Rất cao** (1% giá ≈ 26 tr/tháng; giảm ~3% thì tiền dư ≈ 0) |
| G2 | Giá niêm yết CKKLT / niêm yết Hòa Phát | 94,4% (= 85% ÷ 90%) | Chọn để sau chiết khấu kênh bình quân 10% ra đúng 85% (G1). Không có báo giá thật | Cao |
| G3 | Cơ cấu kênh và chiết khấu | Lẻ 30% (thực trả bình quân ~96% niêm yết) · đại lý 30% (−16% mọi mẫu; trước −20%) · dự án 40% (−10%) | Có kênh đại lý "chiết khấu cao" nhưng không ghi % [18]; đại lý Hòa Phát bán cách niêm yết 15% [10] → giám đốc điều chỉnh đại lý xưởng từ 20% xuống 16% (26/10); 10% cho dự án vì lô lớn thường được giảm; lẻ ~4% bớt cho khách mua nhiều, miễn phí chở — chọn để bình quân giữ 30% × 0,96 + 40% × 0,90 + 30% × 0,84 = 0,90 niêm yết CKKLT (≈ 88% Hòa Phát, G1). Tỷ trọng 30/30/40 do doanh nghiệp cung cấp | Cao |
| G4 | Chia đôi kênh dự án → 80% làm sẵn / 20% làm theo đơn | 20% / 20% | Dự án gồm trường học, cơ quan (lấy từ kho) và nhà máy khu công nghiệp (làm theo đơn); chia đôi vì chưa có số liệu thị trường | Cao (đổi tỷ lệ đổi khung năng lực dự án 63 tủ/tuần) |
| G5 | Năng lực xưởng | 50 tủ quy đổi 6N/ngày → 52,5 tủ thực/ngày (50 ÷ (0,8×1 + 0,2×0,76) = 52,5) → 1.365 tủ/tháng (× 26 ngày) | Doanh nghiệp cung cấp. Chọn để ra ~47 người, thuộc nhóm doanh nghiệp nhỏ và vừa [84] và cùng cỡ Locker & Lock Vietnam 25–99 người [85]. Doanh thu tính ra ~31 tỷ/năm, dưới ngưỡng 50 tỷ | Cao |
| G6 | Phút thao tác từng công đoạn, phút cố định/máy/ca, cách chia việc 29 thợ | Ví dụ 6N: cắt 2 · đột 16 · chấn 24 · hàn điểm 13 · MIG 21 · sơn 17 · lắp 28 | Dựng từ thông số máy [29][30][31] và bóc chi tiết 6N (16 chi tiết, 65 nếp chấn) nhưng **chưa bấm giờ thật**. Ca hiệu dụng 391 phút = (480 − 20) × 85% | Cao (nút thắt MIG 92% chỉ dự phòng 8%) |
| G7 | Vật tư/tủ của từng mẫu | 6N 1.055.544 · 4N 862.000 · 3N 764.000 · 6V 955.839 · 1T 550.000 · 2K 751.000 · 1K 608.000 đ | 6N, 2K: bóc định mức (phôi 22,13 kg → mua 22,57 kg gồm hao hụt 2% — thép tinh sau đột lỗ 21,84 kg, sửa 09/12; 2K 20,58 kg) × giá thép 22.900 đ/kg (G8) + phụ kiện (khóa 45.000 [23], bản lề 3.500–5.000 [24], bột sơn 70.000 [25], carton [26], chân [27], dây hàn [28]). Mẫu khác nội suy theo số cánh, số ngăn từ 6N, 2K; 1T đặt thô | Cao (4N, 3N, 6V, 1K nội suy; 1T thô) |
| G8 | Giá thép chi phí | 22.900 đ/kg phôi cắt đúng khổ = 21.000 [19] + xả băng 600 [21] + cắt 300 [20] + chở 1.000 | Ba khoản đầu theo nguồn (xả băng lấy mức trên 450–600 nghìn đ/tấn); chở chọn 1.000 trong khoảng 800–1.600 đ/kg [22] | Cao (thép ≈ 21% giá vốn) |
| G9 | Hệ số quy đổi theo thời gian chiếm trạm nút thắt và chi phí chuyển đổi/tủ quy đổi | 4N 0,88 · 3N 0,81 · 6V 1,02 · 1T 0,50 · 2K 0,76 · 1K 0,67; 883.740 đ/tủ quy đổi (885.910 trước 27/10) | Hệ số = tỉ lệ phút tại trạm chậm nhất so với 6N (G6). 883.740 đ = tổng chi phí ngoài vật tư (lương, điện, khấu hao, thuê, bán hàng…) ÷ 1.365 tủ ÷ hệ số trung bình, tính bằng script | Cao |
| G10 | Giá máy | Cắt 350 tr · đột 1,8 tỷ/máy · chấn 110 t 925 tr, 30 t 450 tr · phosphat 150 tr · buồng sơn 150 tr · lò 150 tr · cầu trục 185 tr · xe tải 600 tr · máy tính 150 tr · cải tạo xưởng 833,2 tr · xử lý nước thải 300 tr · bàn lắp 15 tr · đồ gá MIG 15 tr/máy | Đột: 55.000 USD [35] × ~26.100 [36] = 1,44 tỷ, cộng ~25% cước, thuế, lắp đặt → 1,8 tỷ (hãng không công bố giá [31]). Chấn 110 t: giữa 750 tr–1,1 tỷ [33][34]. Chấn 30 t: giữa 400–600 tr [34]. Cắt: trên đoạn 180–450 tr [32] vì có bộ điều khiển. Sơn, lò: dây chuyền nhỏ ~150 tr [39], lò 79 tr [40]. Cầu trục: giữa 150–220 tr [42]. Cải tạo = 250.000 đ/m² × diện tích xưởng + 1,5 tr/kW điện đặt (không có nguồn). Xe tải, máy tính, nước thải: không có báo giá. Máy thứ 2, 3 cùng giá máy đầu | Vừa (tổng 8,77 tỷ → khấu hao 89 tr/tháng) |
| G11 | Giá máy có nguồn nhưng chọn mức gần nguồn | Hàn điểm 33,5 tr [38] · MIG 18,8 tr [37] + đồ gá 15 tr · nén khí 51,5 tr (31,5 tr [41] + bình, sấy 20 tr) · xe nâng 4,93 tr [43] · mài 1,36 tr [44] · cân 1,23 tr [45] | Lấy đúng giá nguồn; phần cộng thêm (đồ gá, bình) là ước | Thấp |
| G12 | Số năm khấu hao và bảo trì | Máy lớn 10 năm; hàn điểm, phosphat 8; MIG, bàn lắp, CCDC 3; cải tạo 5 (theo hợp đồng thuê); bảo trì 3%/năm nguyên giá | Khung 7–15 năm cho máy công cụ [46]; bảo trì 2–4% [87] chọn giữa. Cải tạo 5 năm = hợp đồng thuê 5 năm (giả định) | Thấp |
| G13 | Lương theo vai trò (tr/tháng) | CNC 11,5 · hàn 420.000 đ/ngày (10,92) · sơn 11,0 · lắp 9,5 · LĐPT 7,5 · giám đốc 30 · quản đốc 18 · kỹ thuật 17 · kinh doanh 14 (8 cứng + 6 hoa hồng) · kế toán 12 và 11,6 · tổ trưởng 13 · bảo trì 10,2 · thủ kho, HCNS 9,5 · lái xe 10 · bảo vệ 7,5 · tạp vụ 6 | Chọn trong hoặc sát khoảng Đà Nẵng: CNC 10–15 [60]; hàn 300–500 nghìn/ngày [61]; LĐPT 6–10 [62] (bản 19/10 ghi 6–15); kế toán 10,6 [63] + 1,0–1,4 kiêm nhiệm; kinh doanh 14,2 [64]; HCNS 9,5 [65]; kho 9,0 [66] + 0,5; lái xe 7–10 [67]; kỹ sư cơ khí 17–30 [68] mức thấp; bảo trì 10,2 [69]; bảo vệ 6,5–9 [70]; tạp vụ 5–9 [71]; quản lý kỹ thuật 12–18 [72] mức trên; sơn: tham chiếu TP.HCM 400–600 nghìn/ngày [73]. Giám đốc 30 (chủ tự đặt), tổ trưởng = thợ CNC + 1,5, lắp 9,5 và hoa hồng 6: không có nguồn | Vừa (lương ≈ 26% chi phí) |
| G14 | Lương ca 2 = lương ca 1 × 5,5/8; phụ cấp phụ trách ca 1,5 tr | CNC 7,906 · sơn 7,563 · LĐPT 5,156 | Cùng lương giờ; hợp đồng không trọn thời gian được phép [52]; ca dừng 22:00 để không tính giờ đêm [53][51]. Tỷ lệ theo giờ là do nhóm đặt, chưa tuyển thử | Vừa |
| G15 | Chi phí phụ thêm cho người | BH 21,5% [56] và công đoàn 2% [57] trên lương (trừ 6 tr hoa hồng); ăn ca 25.000 đ × 26 ngày; tháng 13 = lương ÷ 12 | BH và công đoàn là tỷ lệ luật (nhưng áp công thức tính trên lương là cách nhóm tính). Ăn ca: mức sàn 15.000 đ [74], chọn 25.000. Tháng 13: tin tuyển bảo vệ có nhắc "lương tháng 13" [70], mọi vai trò đều chọn 1/12 | Thấp |
| G16 | Số người theo vai trò | 47 = trực tiếp 29 (ca 1: 22, ca 2: 7) + 18 gián tiếp | Script chia người theo phút khả dụng 391 phút/ca, mỗi người ≥ 300 phút/ca 8 giờ (ràng buộc người dùng); thợ dự phòng 2 = tỷ lệ vắng 6,95% (G17); kế toán 2, kinh doanh 4, bảo trì 2, bảo vệ 2: chọn, không có nguồn. Tổ trưởng 1 người/22 thợ ca 1 hơi trên khoảng 3–15 [58] (người dùng chấp nhận); HCNS riêng từ ~30 người [59] | Vừa |
| G17 | Tỷ lệ vắng | 6,95% = 12 ngày phép ÷ 312 ngày làm [54] + 3,1% [55] | Ghép luật Việt Nam với số liệu Mỹ 2005; chưa có số vắng thật của Việt Nam | Thấp |
| G18 | Mặt bằng | Xưởng ~2.230 m² · văn phòng 330 m² sàn · sân bãi 1.000 m² · khu đất 3.400–3.600 m² · kho vật tư, kho thành phẩm 150 m² mỗi kho | Xưởng = 2,03 × tổng chỗ đặt máy + 300 m² kho; hệ số 2,03 hiệu chỉnh để bộ máy cũ ra đúng 1.600 m² (bản 06/10, cũng giả định). Văn phòng 300 m² + 10 m²/người gián tiếp trên 15. Sân bãi 1.000 m² từ sơ đồ thô. Đất = xưởng + nền văn phòng + sân bãi, cộng thô | Vừa |
| G19 | Giá thuê | 60.000 đ/m²/tháng xưởng và văn phòng; 30.000 đ/m² sân bãi; cọc 3 tháng | 60.000 nằm cận thấp của tin rao KCN Hòa Khánh 60.000–65.000, có tin 90.000 [75]; sân bãi = nửa giá sàn, ngang xưởng ngoài KCN 30.000 [75], không rõ hợp đồng có gộp sân bãi không; cọc 2–3 tháng theo KCN khác tỉnh [76]. Tiền thuê = (2.232 + 330) × 60.000 + 1.000 × 30.000 = 183,7 tr | Vừa |
| G20 | Điện, gas, chi phí khác | Điện 69,9 tr + gas 39,2 tr/tháng; bảo trì 18,0; quản lý (internet + 4G 1,2 · MISA 0,76 · HĐĐT 0,18 · chữ ký số 0,1 · VPP 2) = 4,24 tr (27/10: không có IT thuê ngoài); xăng 0,2 tr/chuyến; cầu đường 2 tr; thuê xe ngoài 4/26 chuyến; quảng cáo 5 tr | Giá điện theo khung giờ [47]; gas 2.352.000 ÷ 48 kg = 49.000 đ/kg [48]; MISA 9,15 tr/năm ÷ 12 = 0,7625 tr [82]; dầu 29.120 đ/lít [49]. Số kWh = công suất máy [29][30][31] × thời gian chạy (G6); phần còn lại (internet, IT thuê ngoài, VPP, quảng cáo) không có nguồn đã mở | Thấp–vừa |
| G21 | Cỡ đơn, số đơn, xe | Lẻ 3 tủ/đơn · đại lý 24 tủ/đơn (1 chuyến xe 2,5 t) · dự án 100 tủ/đơn; 159 đơn/tháng; xe 2,5 chuyến/ngày | Số đơn = 1.365 × tỷ trọng ÷ cỡ đơn. Cỡ đơn lẻ 3 tủ và dự án 100 tủ (ví dụ trường THPT) là ước; 24 tủ/xe = thể tích 6N 0,378×0,45×1,83 m trong thùng xe 2,5 t | Vừa |
| G22 | Thời hạn thu, trả tiền | Đại lý nợ 30 ngày · dự án cọc 30%, 70% sau 15–30 ngày (bình quân 22,5) · lẻ trả ngay · trả nhà cung cấp thép 11 ngày, vật tư khác 30 ngày · trả lương **ngày 15 tháng sau** (sửa 26/10/2026 từ ngày 10; căn cứ: giữ chân thợ, tránh nghỉ đột ngột sau khi nhận lương — Giả định) | Ví dụ 30/70 ở một nhà sản xuất locker (chưa mở lại trang); nhà cung cấp thép 7–15 ngày theo file 05; còn lại ước | Cao (mỗi 10 ngày công nợ đại lý ≈ 290 tr tiền mặt) |
| G23 | Hạn giao đơn dự án | ~1 tháng, tối thiểu 3 tuần; kho giao 1–2 ngày | Doanh nghiệp cung cấp. 3 tuần = 18 ngày làm; thời gian qua chuyền ~2,5 ngày (tính từ phút G6) | Cao |
| G24 | Tồn kho và vốn lưu động | Thành phẩm tồn ~220 tủ (6N 210 + 2K 10) ≈ 37 m² nền (0,17 m²/tủ); tồn vật tư thép 7,1 ngày, vật tư khác 18 ngày; hàng dở 2 ngày | 6N trữ 5 ngày bán, dự án giao ngay 100 tủ; 0,17 m² = 0,378 × 0,45 [1] xếp 1 tầng (Tính từ nguồn nhưng xếp 1 tầng là giả định). Thép: (tồn an toàn + lô mua 3 t ÷ 2) ÷ nhu cầu ngày | Vừa |
| G25 | Vốn, vay, lịch sử | Đã chạy 4 năm (đang năm 5) · vay 30% vốn đầu, 5 năm, trả gốc đều · lãi vay 9,22% [77] · tiền mặt 0,5 tỷ · lỗ khởi động 2,17 tỷ · khởi động 50 → 75 → 100% sản lượng trong 4 tháng | Lãi 9,22% có nguồn [77]; vay 30% (vay 50% thì dòng tiền không đủ trả gốc — kết quả chạy script); tiền mặt ~ 1 tháng chi; các tỷ lệ khởi động là ước | Cao |
| G26 | Thuế | TNDN 17% (doanh thu 3–50 tỷ) | Luật 67/2025/QH15 [81]: số có nguồn; việc doanh nghiệp rơi vào bậc 17% là giả định theo doanh thu mô hình 31 tỷ/năm | Thấp |
| G27 | Sản phẩm: cấu tạo bên trong | Cỡ cánh, bước ngăn, vị trí đợt và suốt treo, khe thoáng 60×5, bản lề 2–3/cánh, lỗ khóa 22×82, chân cao su M6 | Hòa Phát chỉ công bố kích thước tổng, độ dày, phụ kiện, giá [1]–[6]; phần trong do nhóm thiết kế | Thấp |
| G28 | Phân khúc khách, mùa vụ, tuần mẫu | Trường học dồn tháng 6–8; tuần mẫu 6N 110 · 4N 60 · 3N 40 · 6V 27 · 1T 15 · theo đơn 63 | Suy từ công năng sản phẩm; không có số liệu thị trường. Tuần mẫu chia 252 làm sẵn theo tỷ lệ minh họa | Thấp (mô hình không phân biệt mẫu trong nhóm) |
| G29 | Giờ nhập liệu tay, nhập lại hai lần | Hành chính 35 · kế toán tổng hợp 55 · kế toán mua hàng 48 · thủ kho 74 → 212 giờ/tháng | Số giấy tờ/tháng (159 đơn bán, 39 đơn mua, 59 phiếu nhập, 47 người) × phút/giấy ước 2–25 phút; chưa ai đo | Cao (với bước nhu cầu) |
| G30 | Bộ chứng từ và quy trình | 28 loại giấy tờ, 4 luồng; kế hoạch tuần lập chiều thứ Bảy, chỉ 2 tuần; ca 07:30–16:30, ca 2 16:30–22:00; xuất vật tư gộp theo ngày | Nhóm dựng theo mẫu chứng từ kế toán [86] và hóa đơn điện tử [83]; ca 8 giờ/ngày theo luật; cách làm cụ thể là hiện trạng giả định của doanh nghiệp hư cấu | Thấp |
| G31 | Tăng ca dồn đơn | ≤ 4 giờ/ngày tới 20:30; trần 40 giờ/tháng; dự phòng +31% tháng cao điểm | Trần theo Điều 107 [50]; 20:30 = 16:30 + 4 giờ; +31% là kết quả script từ trần 40 giờ/tháng (92,3 phút/người/ngày) so với phút khả dụng hàn MIG | Thấp |
| G32 | Mốc đối chiếu ngành | Lãi ròng 2,8–3,0% vs Xuân Hòa −2%…+3%; biên gộp 19% vs 14,6% | Xuân Hòa [79] đa sản phẩm, quy mô ~100–150 tỷ/quý nên chỉ so cỡ số; ngành kim loại đúc sẵn 2,01%, giường tủ 1,71% [80] | Thấp |

---

## C. Chỗ còn nghi (mâu thuẫn và chỗ chưa kiểm chứng)

Không sửa số. Mỗi dòng ghi vị trí và số lệch.

| # | Nội dung | Vị trí | Việc cần làm |
|---|---|---|---|
> **Đã xử lý 26/10 tối:** dòng 1 (thống nhất 2.230.000), 3 (bỏ 0,46 khỏi khoảng), 6 (ghi rõ giả định), 14 (≈ 300 tr). Dòng 15: giữ ~120 tủ — số 163 của bản cũ chưa trừ 3–5 ngày chờ thép.

| 1 | **Giá niêm yết CKKLT của 6N không khớp:** BucTranh_DoanhNghiep.md mục 2 ghi **2.230.000** (= 97,8% niêm yết Hòa Phát), SanPham_ChiTiet.md mục 1 ghi **≈ 2.152.000** (= 2.280.000 × 0,944); 2K ghi 1.720.000 ở cả hai file (94,4%) | BucTranh mục 2 (dòng Giá), SanPham mục 1 | Giám đốc chọn một; không ảnh hưởng lãi vì mô hình dùng giá bán bình quân (G1) |
| 2 | **Phần còn lại vật tư 2K:** SanPham mục 6 ghi "≈ 190.000 phần còn lại là Giả định", nhưng 751.000 − 471.364 = **279.636** (script dùng 279.636) | SanPham mục 6 (bảng giá và lãi) | Sửa chữ khi duyệt lại |
| 3 | **Tỷ lệ giá theo cột:** SanPham mục 0 ghi "0,46–0,82 (Hòa Phát 0,67–0,68)", BucTranh mục 1 ghi "0,67–0,82". Con số 0,46 (Sala) kém tin cậy vì cấu hình tủ 6 ngăn có thể là 2 cột. Trang đại lý Hòa Phát [10] chỉ ghi "18 ngăn" cho TU986-3KP, không ghi "3 cột" | SanPham mục 0; BucTranh mục 1 | Thống nhất khoảng; xác nhận cấu hình |
| 4 | **Lương LĐPT:** bản 19/10 ghi công nhân Đà Nẵng 6–15 tr, trang [62] mở lại 26/10 ghi 6–10 tr (trung bình 6–9). Lương LĐPT 7,5 và thợ lắp 9,5 vẫn nằm trong khoảng mới; "lắp ráp Liên Chiểu 9–15 tr" không thấy lại | NguonLuc mục 3.1 | Theo dõi |
| 5 | **Nhiều trang chưa mở lại (403)** ngày 26/10: JobsGO kế toán [63], Guland thuê xưởng [75] — số 60.000–65.000 đ/m² chỉ qua tóm tắt tìm kiếm. Mặt bằng 60.000 đ/m² ở cận thấp tin rao KCN (60.000–90.000) | Mục A4–A5 | Cần mở lại hoặc hỏi chủ đầu tư KCN |
| 6 | **Cọc 3 tháng** lấy từ tin KCN Sông Công (Thái Nguyên) [76], không phải Đà Nẵng | BucTranh mục 5 | Ghi rõ là giả định |
| 7 | **Máy đột 1,8 tỷ** là ước (hãng không công bố giá [31]); 55.000 USD của Dadong là máy 30 tấn khác loại Yawei HPE | NguonLuc mục 2.1 | Xin báo giá |
| 8 | **Biên gộp 14,6% của Xuân Hòa** (trung bình 8 quý Q3/24–Q2/26) là số từ file 06; lần mở 26/10 chỉ thấy từng quý (12,0–19,5%), chưa tính lại trung bình | BucTranh mục 6 | Tính lại nếu cần |
| 9 | **Diện tích tồn kho thành phẩm:** BucTranh mục 3 ghi ~37 m² (220 tủ × 0,17), NguonLuc mục 1 ghi 37,5 m²; diện tích xưởng 2.230 (BucTranh) và 2.232 (kết quả script) | BucTranh mục 3, 5; NguonLuc mục 1 | Chỉ khác làm tròn |
| 10 | **Lãi 1T (+33%) và 1K (+20,5%) cao bất thường**, vật tư và hệ số 1T là ước thô; mọi mẫu trừ 6N, 2K chưa đủ để báo giá | SanPham mục 5, 7 | Không dùng để quyết định |
| 11 | **Lắp ráp 6N 28 phút (script) vs 26 phút (chi tiết)**; Điện từng máy ở 52,5 tủ không có | NguonLuc mục 1, 2.1 | Bấm giờ thật |
| 12 | **File cũ lệch số mới:** `07_ThuChi_Luong.md` và `00_BoiCanh_ChoAgent.md` còn 49 người, 527,4 tr, 721,5 tr; `04_MayMoc.md` còn 4,37 tỷ máy | _cu/1_HienTrang_truoc-26-10/ChiTiet | Theo bản này; file cũ cập nhật sau |
| 13 | **Giá niêm yết 6V** không có nguồn (Lyon không niêm yết); 3N, 1T, 1K: trang Hòa Phát không nhắc lỗ thoáng, chân, đợt | SanPham mục 3–5, 7 | Xác nhận với hãng |
| 14 | **Công nợ đại lý:** BucTranh mục 7 ghi "mỗi 10 ngày rút ngắn ≈ 290 tr"; tính lại từ khoản đại lý đang nợ 904,8 tr (30 ngày) ra 904,8 ÷ 30 × 10 = **301,6 tr** | BucTranh mục 7 | Kiểm lại cách tính |
| 15 | **Hạn 3 tuần nhận ~120 tủ** (BucTranh mục 2, 3, 7) lấy từ bộ chứng từ mục 6.4; bản cũ `12_SanPham_Lai_KeHoachTuan.md` tính 3 tuần chỉ làm được 163 tủ 2K từ phần 20% (thiếu 37 tủ cho đơn 200 tủ) — hai cách tính khác nhau (có/không tăng ca), chưa đối chiếu | BucTranh mục 2, 3 | Đối chiếu |

## D. Số lần tra web trong bước này

14 / 15: Hòa Phát TU986, TU982 · Thép ND · Nhật Minh Phát · VIB · tiết kiệm 5,9% · đại lý Hòa Phát · Jasic (Meta.vn) · Yawei HPE · luatvietnam BHXH · muaban công nhân · 24hmoney XHC · JobsGO kế toán (403) · Guland (403). Hai trang trả 403 nên giữ URL và ghi "chưa mở lại được ngày 26/10/2026".

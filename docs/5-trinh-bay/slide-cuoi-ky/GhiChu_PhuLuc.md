# Ghi chú các trang phụ lục (trích báo cáo cuối kỳ)
Tự sinh bằng `tao_ghi_chu_phu_luc.py`; nội dung đã nằm trong phần ghi chú (notes) của từng trang phụ lục.

## PL-01

Phân rã khối (báo cáo mục 5.1):
- K3 Kho & giao hàng (10): C1 Giữ danh mục vật tư, kho · C2 Nhập kho vật tư mua · C3 Kiểm nghiệm vật tư · C4 Xuất vật tư theo phiếu lĩnh (ghi lệnh, đơn) · C5 Nhập kho thành phẩm · C6 Theo dõi tồn, tồn khả dụng · C7 Kiểm kê · C8 Lập lịch chuyến xe · C9 Xuất kho giao khách, biên bản giao nhận · C10 Ghi chuyến thực, thuê xe ngoài, phí vận chuyển.

## PL-02

Phân rã khối (báo cáo mục 5.1):
- K4 Mua hàng & công nợ nhà cung cấp (6): C1 Giữ danh mục nhà cung cấp · C2 Lập đề nghị mua · C3 Lập đơn mua · C4 Duyệt đơn mua · C5 Nhận hóa đơn mua, khớp 3 giấy · C6 Trả tiền NCC, theo dõi công nợ NCC.

## PL-03

Phân rã khối (báo cáo mục 5.1):
- K5 Máy & bảo trì (5): C1 Giữ danh sách máy, trạm và năng lực · C2 Giữ chi phí giờ trạm theo từng khoản (đầu quý) · C3 Bảo trì định kỳ · C4 Báo máy hỏng · C5 Sửa máy, ghi giờ dừng.

## PL-04

Phân rã khối (báo cáo mục 5.1):
- K6 Nhân sự – chấm công – lương (10): C1 Giữ hồ sơ nhân viên, hợp đồng · C2 Tuyển dụng · C3 Nhận dữ liệu chấm công · C4 Duyệt nghỉ phép · C5 Đề nghị tăng ca · C6 Theo dõi tăng ca lũy kế, cảnh báo trần · C7 Lập bảng công tháng · C8 Lập bảng lương, phiếu lương · C9 Xử lý nghỉ việc · C10 Đánh giá cuối năm.

## PL-05

Phân rã khối (báo cáo mục 5.1):
- K8 Báo cáo (4): C1 Báo cáo công nợ tuần (phải thu, phải trả, tuổi nợ) · C2 Báo cáo tháng (dòng tiền, tồn, nợ) · C3 Báo cáo tổng kết quý · C4 Lấy số cho kế hoạch năm.

## PL-06

Phân rã khối (báo cáo mục 5.1):
- K9 Đồng bộ kế toán (MISA) (5): C1 Xuất tổng hợp xuất vật tư tháng sang MISA · C2 Phát hành hóa đơn điện tử ở MISA, chép số về · C3 Xuất bảng lương sang MISA · C4 Xuất hóa đơn mua sang MISA · C5 Nhận chi phí chung, sổ sách từ MISA.

## PL-07

Phân rã khối (báo cáo mục 5.1):
- K10 Tài liệu & tra cứu (RAG) (4): C1 Giữ tài liệu kỹ thuật (bản vẽ, chương trình CNC) · C2 Viết, duyệt quy trình vận hành và an toàn · C3 Nạp tài liệu vào kho tra cứu · C4 Tra cứu tại máy.

## PL-08

6.2 Chốt đơn, hứa ngày chốt, giữ hàng (K1.C5) — Lập
(a) Bối cảnh
Khách đồng ý báo giá thì đơn được chốt. Kịch bản: ngày 05/11 (ký Đơn 1 sáng, Đơn 2 chiều, phiếu đặt hàng Đại lý E 09:00) và 18/11 08:30 ký Đơn 3 (Bệnh viện D) (Nguồn: K1 thiet-ke.md C5 "Neo"). Hiện đơn dự án ký bằng hợp đồng Word, đại lý gửi phiếu đặt hàng PDF, khách lẻ xác nhận bằng tin nhắn; điều khoản (giá, đợt giao, mốc thanh toán, mức phạt) nằm trên giấy. Hứa ngày lần 2 phải đúng với những gì kho và kế hoạch thực có: số tủ khả dụng của Đơn 3 là 22, nên thiếu 58 tủ (21 tồn − 11 khách chờ = 10; cộng 104 làm sẵn trừ 92 bán thường = 22; 80 − 22 = 58) (Nguồn: K2 thiet-ke.md C1 #7).
(b) Quy trình nghiệp vụ hiện tại
[Bảng] # | Ai | Làm gì | Giấy tờ
- 1 — Kinh doanh — Khách đồng ý → soạn hợp đồng (dự án, Word) / nhận phiếu đặt hàng (đại lý, PDF) / tin xác nhận (lẻ) — Báo giá → hợp đồng / đơn đặt hàng (bản nháp)
- 2 — Giám đốc — Dự án: kiểm giá, mức giảm, cọc, mức phạt trễ rồi ký; khách ký đóng dấu gửi scan — Hợp đồng đã ký (giấy). Đơn 2: 200 × 1.548.000 = 309.600.000 + VAT 30.960.000 = 340.560.000. Đơn 3: 80 × 2.247.840 = 179.827.200 + VAT = 197.809.920
- 3 — Kinh doanh — Số hóa điều khoản: giá, số lượng, ngày giao từng đợt, mốc thanh toán, mức phạt — Hợp đồng. Cọc 30% + 70% sau nghiệm thu; phạt trễ 0,1%/ngày, tối đa 5% giá trị phần trễ (Giả định K14): Đơn 2 đợt 1 = 120 × 1.548.000 = 185.760.000 → 185.760 đ/ngày, trần 9.288.000 đ
- 4 — Kinh doanh — Hứa ngày chốt = ngày giao từng đợt. Hàng có tồn thì báo giữ tồn; hàng chưa làm thì quản đốc xếp vào kế hoạch tuần — Hợp đồng; phiếu hỏi tải / ngày giao. Đơn 1: giao 11–12/11 lấy từ kho 6N, giữ tồn. Đơn 3: giao 01–02/12 (khai trương 03/12, mốc cứng)
- 5 — Kinh doanh — Báo kế toán theo dõi cọc (30% trong 3 ngày; Đơn 1: 66.231.000), báo quản đốc xếp tải — —
(Nguồn: K1 thiet-ke.md mục 2 C5.)
(c) Quy trình trên hệ thống
[Bảng] # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức
- 1 — Kinh doanh — Từ báo giá đã duyệt bấm Tạo → Đơn bán hàng; mỗi đợt giao một dòng hàng — Sales Order (đơn bán hàng) — delivery_date mỗi dòng = ngày hứa lần 2 (Đơn 2: 120 tủ → 28/11, 80 tủ → 03/12); po_no = số hợp đồng / phiếu đặt hàng của khách — Có sẵn
- 2 — Kinh doanh — Đính kèm hợp đồng đã ký (scan) — Sales Order — Đính kèm có sẵn trên mọi chứng từ — Có sẵn
- 3 — Kinh doanh — Điền mẫu thanh toán, mức phạt — Sales Order + Custom Field — payment_terms_template → lịch cọc 30% / 70%; hai trường mới ckklt_phat_tre_pct_ngay (0,1) và ckklt_phat_tre_tran_pct (5): chỉ ghi số, chưa tự tính phạt — Thêm trường
- 4 — Máy — Khi Submit — Sales Order — Kiểm hạn mức công nợ của khách; vượt thì chặn, giám đốc (credit controller) Submit được — Có sẵn + đặt 1 cấu hình
- 5 — Máy — Khi Submit, nếu bật giữ hàng — Stock Reservation Entry (phiếu giữ hàng), Stock Settings — Bật enable_stock_reservation, auto_reserve_stock, allow_partial_reservation → sinh phiếu giữ tồn. Hàng chưa làm không giữ được: ngày giao = delivery_date, K2 xếp lịch — Cấu hình
- 6 — Máy — Khi Submit đơn dự án / đơn gấp — Project (dự án = hồ sơ lãi đơn) — Hook Sales Order.on_submit → ckklt.du_an.tu_tao_project: mở Project khi khách thuộc nhóm "Dự án" hoặc báo giá nguồn có ckklt_don_gap; không tạo trùng. Lưu Project thì máy ghi ngược Sales Order.project — Code
(Nguồn: K1 thiet-ke.md mục 3 dòng C5 #1–#6; K1 trien-khai.md mục 2 dòng "C5 #3, #4, #5, #6".)
Số đo thật (K1 trien-khai.md mục 3 và mục 1):
[Bảng] Mục | Mong đợi | Máy ra
- Đơn 3: tổng đơn · cọc 30% · còn 70% — 197.809.920 · 59.342.976 · 138.466.944 — giống (SAL-ORD-2026-00003)
- Đơn 1: tổng đơn · cọc — 220.770.000 · 66.231.000 — giống (SAL-ORD-2026-00006)
- Đại lý E: dư nợ 92.163.456 ≤ hạn mức 100.000.000 — Submit qua — Qua (SAL-ORD-2026-00004)
- Thử đơn thứ hai vượt hạn mức — kinhdoanh@ bị chặn, giamdoc@ qua — *"Credit limit has been crossed… (141615936.0/100000000.0)"*; giám đốc qua
- Phiếu giữ hàng sinh tự động — có — 4 phiếu MAT-SRE-2026-00001…00004 (80, 24, 24 rồi hủy, 100)
- Project tự mở khi Submit — có cho đơn dự án / gấp, không cho đại lý — PROJ-0002 (Bệnh viện D), PROJ-0003 (Trường THPT B); Đại lý E không mở
Con số "22 khả dụng, thiếu 58" đo ở K2: báo cáo "CKKLT Tủ thiếu cho đơn" (Script Report) ra khả dụng 22 và thiếu 58 cho Đơn 3, kinh doanh (kinhdoanh@) cũng chạy ra 58 (Nguồn: K2 trien-khai.md mục 1 và 3.1).
Trên đơn demo (KICH-BAN-DEMO.md kịch bản 2 và Phần A bước 3.1): đơn bán SAL-ORD-2026-00027 (số hợp đồng HĐ-26/140/BVD), mẫu thanh toán *Cọc 30% – 70%*, ô Project = PROJ-0016, trạng thái Completed; phiếu thu cọc ACC-PAY-2026-00007 = 74.178.720 (30% × 247.262.400 có VAT). Câu nói khi demo: *"bấm Submit đơn bán là hệ thống tự mở một hồ sơ để gom mọi chi phí của đơn này"*.
Lệch so với thiết kế. (1) Thiết kế ghi người duyệt vượt hạn mức mặc định là Sales Master Manager; thực tế nếu ô credit_controller trong Accounts Settings để trống thì không ai Submit vượt hạn mức được, kể cả giám đốc; đã đặt ô này = Sales Master Manager. (2) Hóa đơn dự án chia cọc theo tỷ lệ 30/70 các kỳ thay vì trừ hết vào kỳ cọc: tổng nợ đúng, chỉ tuổi nợ khác. (3) Máy chỉ kiểm hạn mức lúc Submit đơn, không kiểm lại lúc xuất hàng; kế toán xem tay (K1.C7). (Nguồn: K1 trien-khai.md mục 5 số 1, 5; mục 1 chỗ còn nghi 4.)
(d) Trước / sau
[Bảng] Trước | Sau
- Điều khoản hợp đồng chỉ nằm trên giấy; hứa ngày dựa vào hỏi miệng; giữ hàng bằng tin Zalo — Đơn bán mang ngày giao từng đợt, mẫu thanh toán, phạt trễ (ghi số); hàng có tồn được giữ bằng phiếu giữ hàng; hết hạn mức thì máy chặn; hồ sơ lãi đơn tự mở
Nhu cầu đáp ứng: N1 Hứa ngày giao (yêu cầu con 1.1 tồn khả dụng; theo bảng ① còn 1.2 kế hoạch tuần và 1.3 năng lực giao hàng).
(e) Chỗ nối
[Bảng] Hướng | Khối | Dữ liệu
- Nhận — K1.C4 / K7.C4 — Báo giá đã duyệt
- Nhận — K3.C6, K2.C1 — Tồn khả dụng để giữ hàng; phần trống để hứa ngày
- Giao — K2 — Đơn đã chốt → kế hoạch tuần (Production Plan lấy từ Sales Order, lệnh mang sales_order)
- Giao — K7.C5 — Project hồ sơ lãi đơn
- Giao — K1.C6 — Đơn → phiếu giao từng đợt
(Nguồn: K1 thiet-ke.md mục 4.)

## PL-09

6.5 Giao hàng 3 bước duyệt (K1.C6 → K1.C7 → K3.C9) — Lập
(a) Bối cảnh
Kịch bản: 10/11 08:30 quản đốc xác nhận hàng đủ, 09:00 kinh doanh yêu cầu xuất 72 tủ cho Đơn 1, 09:30 kế toán xác nhận cọc; thủ kho xuất 11/11 07:45 (Đơn 1: 72 tủ 3 chuyến, 12/11 thêm 28 tủ 2 chuyến); Đại lý E 06/11 07:30 kiểm hạn mức; Đơn 3 giao 01/12 (48 tủ, 2 xe công ty) và 02/12 (32 tủ, 2 xe thuê) (Nguồn: K1 thiet-ke.md C6, C7; K3 thiet-ke.md C9).
Vấn đề hiện nay: yêu cầu xuất là tin Zalo, *"cả nhóm thấy cùng một tin … Hiện tin Zalo trôi, không số phiếu nối với dòng Excel / hóa đơn"* (K1 C6 #4). Thủ kho chỉ soạn khi kế toán đã "ok" trong nhóm; vượt hạn mức hoặc giao trước cọc thì giám đốc duyệt (K3 C9 #2).
(b) Quy trình nghiệp vụ hiện tại
[Bảng] # | Ai | Làm gì | Giấy tờ
- K1.C6.1 — Quản đốc — Xác nhận hàng làm theo đơn đã đủ trước khi kinh doanh hẹn ngày — Báo tồn
- K1.C6.2 — Kinh doanh — Yêu cầu xuất mỗi đợt: khách / số hợp đồng, hàng, ngày giao, số chuyến, người nhận. Đơn 1: 11/11 72 tủ 3 chuyến (24 tủ/chuyến, Giả định K6) — Tin báo xuất hàng (Zalo)
- K1.C7.1–2 — Kế toán — Kiểm điều kiện: dự án — cọc đúng hợp đồng đã về; đại lý — dư nợ + đơn mới ≤ hạn mức; lẻ — đã chuyển khoản hoặc thu khi giao. Đủ thì trả lời "ok". Ví dụ Đại lý E: 42.710.976 + 49.452.480 = 92.163.456 ≤ 100.000.000; Đơn 1 cọc 66.231.000 — Tin báo xuất (đã xác nhận)
- K1.C7.3 — Giám đốc — Vượt hạn mức hoặc giao trước cọc → duyệt. Chưa xảy ra trong kịch bản tháng 11 (4 lần đều không cần) — —
- K3.C9.3–4 — Thủ kho — Soạn hàng, so với yêu cầu bằng mắt; lập phiếu xuất 02-VT (3 liên) — Phiếu xuất kho
- K3.C9.5–6 — Lái xe + thủ kho — Giao hàng; khách kiểm và ký biên bản mỗi chuyến; lái xe mang bản gốc về kế toán — Biên bản giao nhận. Đơn 1: nghiệm thu 13/11 100/100, hiệu trưởng ký
(Nguồn: K1 thiet-ke.md mục 2 C6, C7; K3 thiet-ke.md mục 2 C9. 02-VT: mẫu phiếu xuất kho, Nguồn [86] của hồ sơ.)
(c) Quy trình trên hệ thống: một luồng duyệt, ba người bấm
Cả ba bước nằm trên một chứng từ Delivery Note (phiếu giao hàng) và một luồng duyệt Workflow "CKKLT Xuất hàng":
[Bảng] Trạng thái | Hành động đi tới | Ai bấm (vai trò)
- CKKLT Phiếu nháp — "Gửi yêu cầu xuất" → Chờ kế toán xác nhận — Kinh doanh (Sales User)
- CKKLT Chờ kế toán xác nhận — "Xác nhận đủ điều kiện xuất" → Đã xác nhận xuất — Kế toán (Accounts User)
- "Giám đốc duyệt xuất ngoại lệ" → Đã xác nhận xuất — Giám đốc (Sales Manager)
- "Chưa đủ điều kiện, trả kinh doanh" → Phiếu nháp — Kế toán
- CKKLT Đã xác nhận xuất — "Ghi xuất kho" → Đã ghi xuất (Submit, trừ tồn) — Thủ kho (Stock User)
(Nguồn: K1 trien-khai.md mục 2.1: 4 trạng thái, 5 hành động.)
[Bảng] # | Bước | DocType (nghĩa) | Chi tiết | Mức
- 1 — Kinh doanh kiểm hàng đủ, bấm Tạo → Giao hàng từ đơn; mỗi đợt một phiếu — Delivery Note (phiếu giao) — Phiếu nháp = tin báo xuất; số phiếu tự sinh, nối với đơn (hết "tin trôi") — Có sẵn
- 2 — Kinh doanh Gửi yêu cầu xuất — Workflow + Notification — Thông báo kế toán, thủ kho (thay nhóm Zalo "Kho – Giao hàng") — Cấu hình
- 3 — Kế toán xem điều kiện, bấm Xác nhận — Customer, Sales Order, Custom DocPerm — Xem advance_paid (cọc đã về) và dư nợ so hạn mức. Máy không tự chặn theo cọc; kế toán xem và quyết. Cần quyền ghi trên phiếu giao cho kế toán — Có sẵn + Cấu hình
- 4 — Thủ kho soạn, sửa số thực xuất nếu lệch, bấm Ghi xuất kho — Delivery Note — Máy Submit: trừ tồn kho thành phẩm, per_delivered của đơn tăng; hiện "To Bill" cho K1.C8 — Cấu hình
- 5 — In phiếu xuất 02-VT 3 liên — Print Format — Mẫu in tùy chỉnh — Cấu hình
- 6 — Xe đi — Delivery Trip (chuyến giao), Vehicle, Driver — Máy chặn Submit chuyến khi còn phiếu nháp hoặc chưa có lái xe; tick từng điểm đã giao → Completed — Có sẵn
- 7 — Đính kèm biên bản khách ký — Delivery Note — Tệp đính kèm có sẵn; chữ ký khách vẫn là giấy / scan — Có sẵn
(Nguồn: K1 thiet-ke.md mục 3 dòng C6 #1–2, C7 #1–3; K3 thiet-ke.md mục 3 dòng C9 #1–6.)
Số đo thật. K1 (kịch bản C, Đơn 1 Trường THPT B): hai phiếu giao 72 + 28 = 100 qua đủ chuỗi bằng ba tài khoản khác nhau. K3 KB-1 (50/50 mục khớp): 5 chuyến nháp lập trước ngày giao; thủ kho kho@ ghi xuất 72 tủ → trạng thái "CKKLT Đã ghi xuất", tồn 6N kho thử 98 − 72 = 26; chuyến Đơn 1: 24 + 24 + 24 + 24 + 4 = 100; per_delivered của đơn = 100; kinh doanh tự Submit phiếu giao qua REST bị chặn.
Trên đơn demo (KICH-BAN-DEMO.md kịch bản 6; LUONG-TRON.md dòng 49–52): phiếu giao MAT-DN-2026-00014 (60 tủ + dòng phụ phí) và MAT-DN-2026-00015 (40 tủ), đều "CKKLT Đã ghi xuất"; mỗi phiếu đi kinh doanh Gửi → kế toán Xác nhận → thủ kho Ghi xuất kho; tổng 100 tủ; đơn bán về Completed. Nói: *"kế toán kiểm tiền cọc rồi kho mới được xuất"*. Dòng phụ phí PHU-PHI-DON-GAP phải để nguyên ở phiếu đợt 1 (số lượng 1, không ra kho); xóa dòng này thì đơn bán kẹt "To Deliver" 99%.
Lệch so với thiết kế.
- Workflow không phải "cửa duy nhất" (K3 trien-khai.md mục 5 số 1): Workflow không chặn Submit qua REST; lần chạy đầu kinhdoanh@ Submit được phiếu giao. Xử lý: Custom DocPerm tắt submit của Sales User trên phiếu giao, bỏ Stock User khỏi kinhdoanh@. Rủi ro còn lại: Stock User vẫn Submit được ngoài Workflow (chính Workflow cần quyền này); khóa hẳn là việc mức Code, chưa làm.
- Thêm trạng thái cuối "Đã ghi xuất" (docstatus 1): khi Workflow bật, Submit chỉ hợp lệ qua một hành động có doc_status 1 (K1 trien-khai.md mục 5 số 4).
- Chuyến xe chỉ lập được khi phiếu ở "Đã xác nhận xuất", không phải "nháp" như thiết kế (K3 mục 5 số 2).
- Hai nhánh "giám đốc duyệt xuất ngoại lệ" và "trả kinh doanh" đã khai nhưng chưa chạy thử vì cả ba kịch bản đều đủ điều kiện (K1 trien-khai.md mục 1 chỗ nghi 3).
- Máy chỉ kiểm hạn mức lúc Submit đơn; lúc xuất hàng kế toán xem tay.
- Thông báo gửi cả 5 tài khoản mẫu vì tài khoản nào cũng có vai Stock User; chưa thu hẹp.
(d) Trước / sau
[Bảng] Trước | Sau
- Tin Zalo không số phiếu; "ok" bằng lời; không nối với đơn / hóa đơn — Phiếu giao có số, ba bước bấm có tên người và giờ; thủ kho không ghi xuất được khi kế toán chưa xác nhận; phiếu nối ngược về đơn bán
Nhu cầu đáp ứng: N1 (yêu cầu con 1.1 tồn khả dụng, 1.3 năng lực giao hàng) và N3 (3.1 nhập một lần, 3.2 công nợ một sổ, 3.3 yêu cầu xuất có số phiếu).
(e) Chỗ nối
[Bảng] Hướng | Khối | Dữ liệu
- Nhận (K1) — K2 — Hàng theo đơn đã làm đủ
- Nhận (K1) — K3 — Tồn, phiếu xuất đã ghi
- Giao (K3) — K1 — Phiếu giao "To Bill" → hóa đơn bán (K1.C8)
- Giao (K3) — K7 — Giá vốn xuất kho của phiếu giao (lãi thực)
- Giao (K3) — K9 — Phiếu xuất → xuất Excel MISA
(Nguồn: K3 thiet-ke.md mục 0; K1 thiet-ke.md mục 4.)

## PL-10

6.6 Lãi thực của đơn (K7.C5) — Lập
(a) Bối cảnh
Sau khi giao Đơn 3 (01–02/12), kế toán đọc lãi thực trong họp tháng ngày ⑧ (30/11 → 15/12) (Nguồn: K7 thiet-ke.md C5 "Neo"). Vấn đề hiện nay: báo cáo tháng *"có dòng tiền, không có lãi/lỗ"*; lãi thật *"chờ MISA khóa sổ quý (quý IV → cuối 01/2027), không tách theo đơn"* (NhuCau.md 2.3). Phiếu lĩnh vật tư ghi theo lệnh tuần, không theo đơn nên không biết một đơn thực tốn bao nhiêu thép.
Vì sao vẫn cần sau khi đã tính lãi dự kiến (K7.C4): C4 dùng số dự kiến để *quyết định nhận đơn*; C5 dùng số thật để bắt phần không lường trước (máy hỏng làm lại, tăng ca thực nhiều hơn, xe phát sinh, bảo hành) và kiểm xem ước có đúng không (Nguồn: K7 thiet-ke.md C5 đoạn đầu).
(b) Quy trình nghiệp vụ (cách tính hiện hành, thay bản 09/11 từ 09/12)
[Bảng] # | Ai | Làm gì | Giấy tờ
- 1 — Kế toán — Lấy doanh thu và giá vốn xuất kho của đơn từ báo cáo lãi gộp có sẵn nhóm theo dự án. Giá vốn tủ = giá tồn lúc xuất ở phiếu giao (vật tư + chuyển đổi); không cộng vật tư lĩnh lần nữa — Hóa đơn bán, phiếu giao
- 2 — Kế toán — Trừ chi phí phát sinh riêng của đơn: xe thuê (hóa đơn mua gắn dự án), tăng ca (từ K6), làm lại, bảo hành. Mỗi chi phí đúng một đường — Hóa đơn xe, bảng giờ, phiếu xuất làm lại
- 3 — Kế toán — Trừ chi phí ngoài sản xuất và công suất chưa dùng: 248.357 + 203.629 đ/tủ × số tủ (số chuẩn, không phải chi phí thật của tháng) — Giá thành đầy đủ (K7.C2)
- 4 — Giám đốc — So lãi thực với lãi dự kiến; chênh = phần không lường trước (xe thêm, tăng ca thêm, làm lại, bảo hành); chỉnh phụ phí lần sau — Báo cáo
(Nguồn: K7 thiet-ke.md C5, bảng "Thay bởi (Lập/Claude 09/12)".)
(c) Quy trình trên hệ thống
[Bảng] # | Ai / máy | Việc | DocType (nghĩa) | Chi tiết | Mức
- 1 — Máy — Chốt đơn dự án / gấp → tự tạo hồ sơ lãi đơn — Project (dự án = hồ sơ lãi đơn), Sales Order — Hook tu_tao_project (xem 6.2) — Code
- 2 — Kế toán — Hóa đơn xe thuê, gắn dự án của đơn — Purchase Invoice Item — Ô project → cộng vào tổng chi phí mua của dự án. Thép mua không gắn dự án — Có sẵn
- 3 — Máy — Tăng ca thực của đơn — Timesheet (bảng chấm giờ), Activity Type — 76.000 đ/giờ (Giả định K8) → tổng chi phí giờ công của dự án (xem 6.7) — Có sẵn (nguồn từ K6)
- 4 — Thủ kho — Vật tư làm lại / bảo hành — Stock Entry (phiếu kho) loại Material Issue — Ô project có sẵn trên phiếu — Có sẵn
- 5 — Kế toán — Doanh thu của đơn — Sales Invoice — Hóa đơn bán từ đơn, dòng hàng mang dự án — Có sẵn
- 6 — Kế toán — Giá vốn xuất kho thật — báo cáo Gross Profit — Lấy từ phiếu giao — Có sẵn
- 7 — Giám đốc, kế toán — Mở báo cáo "Lãi đơn" — Report (Script Report, 14 cột) — Gọi chính báo cáo Gross Profit rồi cộng xe thuê, tăng ca, làm lại, 2 phụ phí chuẩn; so với lãi dự kiến của báo giá nguồn; cột Chênh — Code
(Nguồn: K7 thiet-ke.md mục 3 dòng C5 #1–#7; K7 trien-khai.md mục 5 dòng L4.)
Số trên đơn demo 100 tủ, hồ sơ PROJ-0016 (LUONG-TRON.md mục 4; KICH-BAN-DEMO.md kịch bản 8):
[Bảng] Khoản | Lãi dự kiến (báo giá SAL-QTN-2026-00011) | Lãi thực (báo cáo "Lãi đơn")
- Doanh thu chưa VAT (200.700.000 + phụ phí 24.084.000) — 224.784.000 — 224.784.000 (ACC-SINV-2026-00008)
- Giá vốn xuất kho — 148.754.449 (100 × giá thành BOM 1.487.544,5) — 148.754.393,77 trong sổ kho (báo cáo ghi 148.754.396,01)
- Xe thuê — 6.000.000 — 6.000.000 (ACC-PINV-2026-00012)
- Tăng ca — 3.040.000 (40 giờ × 76.000) — 3.040.000 (10 Timesheet)
- Phụ phí ngoài sản xuất (100 × 248.357) — 24.835.700 — 24.835.700
- Phụ phí công suất (100 × 203.629) — 20.362.900 — 20.362.900
- Lãi — 21.790.950,50 — 21.791.003,99 (9,69% doanh thu)
- Chênh — +53,49
Phép kiểm của Claude (phép trừ): 224.784.000 − 148.754.396,01 − 6.000.000 − 3.040.000 − 24.835.700 − 20.362.900 = 21.791.003,99, khớp.
Đọc đúng ý nghĩa (LUONG-TRON.md mục 4): chênh +53,49 đ không chứa phát sinh thật nào (do FIFO làm tròn từng lớp tồn và Gross Profit làm tròn từng dòng). Lãi thực bằng lãi dự kiến vì báo giá đã nhập đúng Giả định tăng ca và xe thuê và thực hiện đúng bấy nhiêu. Khi xe hay tăng ca vượt, cột Chênh lớn lên đúng bằng phần vượt. Ví dụ minh họa (Giả định) trên đơn 80 tủ PROJ-0002: thêm hóa đơn xe 3.000.000 và 8 giờ × 76.000 = 608.000 → lãi thực 15.624.800 − 3.000.000 − 608.000 = 12.016.800, chênh −3.607.960,03 (K7 trien-khai.md mục B, B2).
Nếu thầy hỏi "sao không dùng lãi gộp có sẵn của ERPNext": Project có ô lãi gộp (gross_margin) khoảng 29% nhưng chưa trừ chi phí chung (hai phụ phí, 45,2 triệu), nên phải có báo cáo riêng (KICH-BAN-DEMO.md kịch bản 8). Quyền: kinhdoanh@ mở "Lãi đơn" bị chặn; chỉ giám đốc, kế toán xem.
Lệch so với thiết kế (K7 trien-khai.md mục 5). Bản MVP cũ lấy vật tư và chuyển đổi từ Project; nay đổi sang giá vốn xuất kho. "Lãi đơn" là Script Report gọi Gross Profit bên trong (L4). Phiếu giao có dòng phụ phí phải giữ dòng đó (đảo ngược lọc ở L7, quyết 10/12). Giá thành chuẩn tính theo bảng giá mua "Standard Buying", không theo giá tồn (L13). Chia phụ phí cho 5 mẫu mới làm 6V lỗ nhẹ (−12.496 đ/tủ ở giá bán bình quân): chờ Lập / Claude chính chốt cách chia (L1); không ảnh hưởng số đơn 6N ở trên.
(d) Trước / sau
[Bảng] Trước | Sau
- Lãi thật chỉ biết khi MISA khóa sổ quý, không tách theo đơn — Lãi thực từng đơn có ngay sau giao, từ chứng từ thật (tiền xe từ hóa đơn xe, tăng ca từ máy chấm công), so với lãi dự kiến
Nhu cầu đáp ứng: N2 Lãi từng đơn (yêu cầu con 2.3: lãi thực sau khi giao, so với dự kiến).
(e) Chỗ nối
[Bảng] Hướng | Khối | Dữ liệu
- Nhận — K1 — Doanh thu (hóa đơn bán), đơn đã ký, chi phí bảo hành
- Nhận — K3 — Giá vốn xuất kho của phiếu giao; chuyến xe thuê
- Nhận — K6 — Tăng ca thực theo đơn (Timesheet)
- Nhận — K4 — Hóa đơn xe thuê gắn dự án
- Nhận — K2 — Vật tư làm lại gắn đơn
- Giao — K8 — "Lãi đơn" gom vào báo cáo quý
(Nguồn: K7 thiet-ke.md mục 1.2, 1.3, 4.)

## PL-11

6.8 Máy hỏng làm giảm năng lực (K5.C4 + K5.C5) — Tuấn Anh
(a) Bối cảnh
Ngày loại ⑩ (khi có sự cố), thứ Năm 12/11 14:10: máy chấn 30 t số 2, mã MC-CH30-02, rò dầu thủy lực ở xi lanh, kêu khi gập nếp dài. Trước đó, sổ giao ca 03/11 đã ghi "kêu bất thường" và bảo trì thứ Bảy 07/11 ghi "kêu nhẹ khi gập nếp dài", hẹn kiểm kỹ lần sau. Sửa xong, giao máy 13/11 11:00. Trạm Chấn có 3 máy, giờ làm 07:30–22:00 (Giả định G5, G6) (Nguồn: K5 thiet-ke.md C3, C4, C5 "Neo" và mục 5 kịch bản B).
Vấn đề hiện nay: yêu cầu sửa nằm trên Zalo / điện thoại, nhật ký sửa nằm trong sổ tay; *"muốn cộng giờ dừng phải lật sổ"*; không ai tổng hợp (K5 thiet-ke.md C4 #2, C5 #4). Kế hoạch (K2) vì thế không thấy năng lực trạm giảm.
(b) Quy trình nghiệp vụ hiện tại
[Bảng] # | Ai | Làm gì | Giấy tờ
- C4.1 — Thợ đứng máy — Dừng máy, gọi bảo trì, nhắn nhóm Zalo xưởng — Phiếu báo máy hỏng (tin Zalo)
- C4.2 — Quản đốc — Ghi yêu cầu sửa: máy, lúc hỏng, hiện tượng, mức ảnh hưởng (dồn việc chấn sang chấn 110 t và chấn 30 t số 1) — Phiếu báo máy hỏng
- C4.3 — Quản đốc — Chuyển việc chấn còn lại sang máy khác, ghi bảng trắng 14:30 (thuộc K2) — Bảng trắng
- C4.4 — Bảo trì — Nhận việc, đến xem máy. Ca 2 không có bảo trì cơ–điện: hỏng sau 16:30 thì chờ sáng hôm sau — —
- C5.1–2 — Bảo trì — Tháo xi lanh: hỏng phớt; mua bộ phớt + dầu, hóa đơn 3.200.000 (tạm ứng 3.500.000, hoàn ứng 300.000 — việc của kế toán, ngoài K5) — Hóa đơn mua vào
- C5.3–4 — Bảo trì — Thay phớt, châm dầu, chạy thử, giao máy 13/11 11:00; ghi nhật ký sửa — Nhật ký bảo trì máy (sổ tay)
- C5.5 — Quản đốc — Nhận máy; ghi giờ máy không chạy được trong giờ làm của trạm: 12/11 từ 14:10 đến 22:00; 13/11 từ 07:30 đến 11:00; đêm không tính — Nhật ký
(Nguồn: K5 thiet-ke.md mục 2 C4, C5.)
(c) Quy trình trên hệ thống
[Bảng] # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức
- C4.1 — Quản đốc — Mở Yêu cầu sửa mới: máy, lúc hỏng, mô tả; lưu nháp = tin báo máy hỏng — Asset Repair (phiếu sửa tài sản) — asset = MC-CH30-02, failure_date 12/11 14:10; máy tự đặt tài sản sang "Out of Order" — Có sẵn
- C4.2 — Quản đốc — Assign to bảo trì — ToDo (việc cần làm) — Người bảo trì thấy việc ở trang mình (vẫn gọi điện khi gấp) — Có sẵn
- C5.1 — Bảo trì — Ghi việc đã làm và giờ giao máy — Asset Repair — actions_performed, completion_date 13/11 11:00 → máy tự tính ô giờ dừng liền — Có sẵn
- C5.2 — Kế toán — Lập hóa đơn phụ tùng 3.200.000 (mặt hàng dịch vụ "Phụ tùng sửa máy", không kho) rồi chọn vào yêu cầu sửa — Purchase Invoice (hóa đơn mua), Asset Repair — Hóa đơn phải đã Submit; repair_cost = tổng — Có sẵn
- C5.4 — Quản đốc — Ghi giờ dừng theo giờ làm của trạm: một dòng mỗi ngày làm việc bị dừng — Downtime Entry (phiếu giờ dừng máy) — Trạm Chấn, lý do "Machine malfunction", mã máy ghi ở remarks. 12/11: 470 phút; 13/11: 210 phút — Có sẵn
- C5.5 — Kế toán — Đổi Completed, Submit; không vốn hóa chi phí — Asset Repair — capitalize_repair_cost giữ 0 (vốn hóa là việc của MISA) — Có sẵn
- K2 — Quản đốc, kinh doanh — Mở báo cáo "CKKLT Năng lực còn trống theo tuần" — Report (K2) — Cột Dừng máy trừ vào khả dụng của trạm — Code
(Nguồn: K5 thiet-ke.md mục 3 dòng C4 #1–#3, C5 #1–#6; K5 trien-khai.md mục 2.)
Ghi chú nền: Asset ở đây chỉ để bảo trì, không để khấu hao (calculate_depreciation = 0); khấu hao, sổ tài sản ở MISA. 15 máy M01–M15 có nguyên giá tổng 6.543.400.000 (Giả định G10, G11), mỗi máy gắn một trạm qua trường thêm ckklt_tram (Nguồn: K5 trien-khai.md mục 1, 2).
Số đo thật (K5 trien-khai.md mục 3, kịch bản B; 56/56 mục khớp), yêu cầu sửa ACC-ASR-2026-00001, hóa đơn ACC-PINV-2026-00010, giờ dừng DT-00001, DT-00002:
[Bảng] Mục | Phép tính | Số
- Giờ dừng liền (ô downtime) — 12/11 14:10 → 13/11 11:00 — 20,83 giờ ("20 giờ 50"; kịch bản ghi "≈ 21 giờ")
- Phút mất trong giờ làm — 470 + 210 — 680 phút
- Đối chiếu — 1.250 phút liền − đêm 570 — 680
- Khả dụng trạm Chấn tuần 46 — 6 ngày × 654 phút × 3 máy — 11.772 phút-máy
- Sau khi trừ dừng máy — 11.772 − 680 — 11.092
- Năng lực trạm giảm — 680 ÷ 11.772 — 5,78%
- Quy ra tủ 6N ở chấn — 680 ÷ 24 — ≈ 28,3 tủ (năng lực mất, chưa phải sản lượng mất)
- Chi phí sửa — 1 hóa đơn — 3.200.000 (bút toán sổ cái từ yêu cầu sửa: 0; nguyên giá máy vẫn 450.000.000)
Trên demo (KICH-BAN-DEMO.md kịch bản phụ P): ACC-ASR-2026-00001, máy MC-CH30-02, hỏng 12/11 14:10, giao 13/11 11:00, dừng 20,83 giờ, phụ tùng 3.200.000; báo cáo "Năng lực còn trống theo tuần", trạm Chấn CNC, 09/11 → 15/11/2026 cột Dừng máy 680 phút.
Lệch so với thiết kế (K5 trien-khai.md mục 5).
- L2 Thiết kế cho bảo trì chọn hóa đơn vào yêu cầu sửa; thực tế kế toán chọn, đổi Completed và Submit; bảo trì chỉ ghi việc đã làm và giờ giao máy. Lý do: mã ERPNext đòi quyền đọc Purchase Invoice mỗi lần lưu, bảo trì không có (và không nên lộ hóa đơn nhà cung cấp).
- L3 Thiết kế ghi khả dụng 15.660 và giảm 4,34% (theo giờ treo tường 14,5 giờ); đã tính lại theo giờ hiệu dụng của K2: 11.772 và 5,78%. Số 680 phút treo tường được trừ vào năng lực hiệu dụng: trừ nhẹ hơn thực tế một chút (chỗ còn nghi).
- L4 K2 đã dựng sẵn hai dòng giờ dừng; K5 nhận lại, chỉ sửa remarks; ghi thêm hai dòng thì K2 trừ hai lần (1.360 phút).
- L1 Bảo trì tuần: ERPNext chỉ giữ một bản ghi chờ làm mỗi lần; con số "13/13 thứ Bảy" chỉ đo được bằng phép đếm lịch (Quý IV có 13 thứ Bảy: 5 + 4 + 4).
- Hóa đơn phụ tùng tạo bằng REST không có thuế; trên form thật mẫu thuế mua mặc định sẽ làm hóa đơn thành 3.520.000 nếu giữ đơn giá 3.200.000. Chưa chốt hóa đơn thật 3.200.000 đã gồm VAT chưa (Giả định của kịch bản).
- Chưa có tài khoản cho thợ; thợ báo miệng / Zalo cho quản đốc, quản đốc lập yêu cầu.
- Hook tự sinh giờ dừng khi nộp yêu cầu sửa đã hoãn: hiện nhập hai nơi (yêu cầu sửa + giờ dừng).
(d) Trước / sau
[Bảng] Trước | Sau
- Báo hỏng trên Zalo; giờ dừng nằm sổ tay; kế hoạch không thấy năng lực giảm — Một yêu cầu sửa có số, giờ dừng tự tính, giờ dừng trong giờ làm trừ thẳng vào năng lực trạm trong báo cáo kế hoạch; chi phí sửa theo từng máy / quý
Nhu cầu đáp ứng: N1 Hứa ngày giao (yêu cầu con 1.2: kế hoạch thấy phần trống thật) và N3 (3.4: báo cáo tự tổng hợp sự cố, giờ dừng, chi phí).
(e) Chỗ nối
[Bảng] Hướng | Khối | Dữ liệu
- Nhận — K4 — Hóa đơn phụ tùng (Purchase Invoice) vào yêu cầu sửa
- Nhận — K9 — Chi phí chung (khấu hao, điện, thuê) vào chi phí giờ trạm (K5.C2)
- Giao — K2 — Workstation (số máy, giờ làm), Downtime Entry → năng lực thực
- Giao — K8 — Giờ dừng, sự cố, chi phí sửa (báo cáo quý)
- Giao — K7 — Giá giờ trạm (hour_rate); chi phí sửa thật không cộng vào giờ trạm
(Nguồn: K5 thiet-ke.md mục 0 và mục 4.)

## PL-12

6.9 Bảng công tháng → bảng lương, phiếu lương (K6.C7 → K6.C8; nối K9.C3) — Tuấn Anh
> Việc này được Lập thêm 12/12; chưa có kịch bản riêng trong KICH-BAN-DEMO.md. Nội dung dưới đây lấy từ thiết kế và nghiệm thu của K6 và K9.
(a) Bối cảnh
Kịch bản ngày ⑧: thứ Ba 01/12 → thứ Năm 03/12 lập bảng công tháng 11 của 47 người (25 ngày làm; quản đốc xác nhận ngày quên quét); 03/12 → 05/12 kế toán lập bảng lương; thứ Ba 15/12 giám đốc ký, chuyển khoản (lương tháng 11 trả ngày 15 tháng sau, K20) và gửi phiếu lương (Nguồn: K6 thiet-ke.md C7, C8 "Neo").
Vấn đề hiện nay: quản đốc xác nhận quên quét *"hỏi muộn, đầu tháng sau"*; kế toán *"không kiểm lại giờ vào / ra"*; giám đốc *"kiểm tổng, không kiểm từng người"*; *"hiện không ai kiểm phiếu [lương] với bảng"*; hành chính gửi phiếu lương bằng Zalo / giấy (K6 thiet-ke.md C7 #2, #4; C8 #2, #4). Mỗi bộ phận một kiểu Excel; nhập bảng công đầu tháng (03–05) tốn công (NhuCau.md 3.1).
(b) Quy trình nghiệp vụ hiện tại
[Bảng] # | Ai | Làm gì | Giấy tờ
- C7.1 — Hành chính – nhân sự — Xuất file máy chấm công cuối tháng; tổng hợp ngày công từ chấm công, phép, tăng ca. Ví dụ NV-031: 23 ngày công + 2 phép + 1 ngày quên quét (03/11) + 4 giờ tăng ca — Bảng công (mẫu 01a-LĐTL, Nguồn [88])
- C7.2 — Quản đốc — Xác nhận các ngày quên quét — Bảng công (đã xác nhận)
- C7.3 — Giám đốc — Duyệt bảng công (người lập: hành chính; người chấm công: quản đốc / tổ trưởng) — Bảng công (đã duyệt)
- C7.4 — Hành chính — Chuyển kế toán — —
- C8.1 — Kế toán — Tính lương từng người: lương theo công + tăng ca + phụ cấp + ăn ca − bảo hiểm người lao động 10,5%. Lương theo công = lương tháng ÷ 26 × số ngày công (NV-014: 11.500.000 ÷ 26 × 25 = 11.057.692); ăn ca 25.000 đ × số ngày làm — Bảng lương
- C8.2–3 — Giám đốc — Kiểm tổng bảng lương, ký; chuyển khoản 15/12 — Bảng lương đã ký
- C8.4 — Hành chính — Gửi phiếu lương từng người (Zalo / giấy) — Phiếu lương
- C8.5 — Kế toán — Chuyển số liệu lương sang MISA (xem K9.C3) — —
(Nguồn: K6 thiet-ke.md mục 2 C7, C8. Bảo hiểm: chỉ khấu trừ trên bảng lương; khai báo, nộp bảo hiểm nằm ngoài phạm vi.)
(c) Quy trình trên hệ thống
[Bảng] # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức
- 0 — Hành chính — Dựng 3 ca, nhập lượt quét từ file máy chấm công — Shift Type (ca), Employee Checkin (lượt quét) — Máy tự gộp lượt quét thành công ngày — Có sẵn
- C3.3 — Máy — Gộp công ngày — Attendance (chấm công ngày) — Quên quét ra → giờ làm 0, thành "Absent" — Có sẵn
- C3.4 — Hành chính — Hủy bản Absent, tạo lại Attendance Present, ghi ai xác nhận — Attendance — Bản cũ docstatus 2 (hủy, không xóa) — Có sẵn
- C7.1 — Hành chính — Mở báo cáo Monthly Attendance Sheet (bảng chấm công tháng), đối chiếu công — Report có sẵn của Frappe HR — Phép nghỉ có lương tự thành Attendance "On Leave" — Có sẵn
- C7.2 — Giám đốc — "Chốt công" = các Attendance đã Submit — — — Ký giấy 01a-LĐTL ngoài hệ thống — Có sẵn
- C8.1 — Kế toán — Dựng một lần: 4 thành phần lương (Lương công, Ăn ca, Tiền tăng ca, Bảo hiểm NLĐ 10,5%) và cấu trúc "CKKLT Lương theo công" — Salary Component, Salary Structure — Lương công = round(base / 26 * payment_days); Ăn ca = 25000 * ckklt_ngay_co_mat; Bảo hiểm = round(base * 0.105); lương không theo Timesheet — Cấu hình
- C8.2 — Máy — Đếm ngày có mặt trên phiếu lương — Server Script "CKKLT Đếm ngày có mặt", Custom Field — ckklt_ngay_co_mat — Cấu hình
- C8.4 — Kế toán — Tạo bảng lương kỳ: chọn kỳ → *Tạo phiếu tăng ca* → Submit → *Tạo phiếu lương hàng loạt* — Payroll Entry (chạy lương), Overtime Slip (phiếu tăng ca), Additional Salary (khoản lương thêm), Salary Slip (phiếu lương) — Submit phiếu tăng ca sinh Additional Salary vào phiếu lương cùng kỳ. Mã nhỏ ckklt.tang_ca.dat_gio_chuan đặt giờ chuẩn mỗi dòng phiếu tăng ca = 8 giờ — Cấu hình + Code
- C8.5 — Giám đốc — Kiểm tổng bằng báo cáo Salary Register, Submit phiếu lương — Salary Slip — Người lao động chỉ thấy phiếu của mình — Có sẵn
- K9.C3 — Kế toán (Accounts Manager) — Mở báo cáo "CKKLT Xuất Excel cho MISA - Bảng lương", chọn kỳ, Export Excel — Report (Query Report), Salary Slip — 9 cột: ngày hạch toán, số phiếu, mã NV, họ tên, bộ phận, lương gộp, khấu trừ, thực lĩnh, diễn giải. Điền ô ckklt_da_xuat_misa sau khi nhập MISA → báo cáo không liệt kê lần nữa — Code + Thêm trường
(Nguồn: K6 thiet-ke.md mục 3 dòng C3, C7, C8; K6 trien-khai.md mục 2; K9 trien-khai.md mục 2 dòng "C3 #1, #2".)
Số đo thật khi nghiệm thu (K6 trien-khai.md mục 3 kịch bản B; 76/76 mục khớp; ba người: NV-014, NV-022, NV-031; tháng 11/2026 có 25 ngày làm). Chứng từ: Payroll Entry HR-PRUN-2026-00001; phiếu lương Sal Slip/NV-014/00001, …/NV-022/00001, …/NV-031/00001.
[Bảng] Mã NV | Lương công (= base ÷ 26 × 25) | Tiền tăng ca | Ăn ca | Bảo hiểm 10,5% | Thực lĩnh (tính tay) | Máy ra
- NV-014 — 11.057.692 — 0 — 625.000 — 1.207.500 — 10.475.192 — 10.475.192
- NV-022 — 10.500.000 — 315.000 — 625.000 — 1.146.600 — 10.293.400 — 10.293.400
- NV-031 — 9.134.615 — 274.038 — 575.000 — 997.500 — 8.986.153 — 8.986.153,45
- Cộng — 29.754.745 — 29.754.745,45
(Phép cộng thực lĩnh 10.475.192 + 10.293.400 + 8.986.153 = 29.754.745 là của Claude, khớp nguồn. NV-031 có 23 công + 2 ngày phép có lương nên ăn ca tính 23 ngày.) Bảng công: Present 25 · 25 · 23 và giờ tăng ca 0 · 4 · 4. payment_days = 25 cho cả ba.
Chỗ nối sang K9.C3 (K9 trien-khai.md mục 3.1, 13/13 mục khớp): báo cáo xuất 3 phiếu lương; Σ lương gộp 33.106.345,45; Σ khấu trừ 3.351.600 (1.207.500 + 1.146.600 + 997.500); Σ thực lĩnh 29.754.745,45; mỗi dòng lương gộp − khấu trừ = thực lĩnh; điền ô đã xuất → 0 dòng, "Gồm cả phiếu lương đã xuất" → 3 dòng; kinhdoanh@ và hanhchinh@ mở báo cáo bị chặn (số lương nhạy cảm).
Lệch so với thiết kế.
- hrms bản v16.49.0; Frappe HR cài sau ERPNext và trước app ckklt (thứ tự cài quan trọng vì Custom Field nằm trên DocType của hrms) (K6 trien-khai.md mục 5 L1 và chỗ nghi 10).
- Làm tròn đồng: máy giữ 2 số lẻ ở tiền tăng ca (NV-031: 274.038,45) nên thực lĩnh 8.986.153,45 và Σ 29.754.745,45 so 29.754.745 của bảng tay; nghiệm thu dùng dung sai 1 đ; chưa chốt có làm tròn đồng khi xuất MISA không (K9.C3 xuất đúng số máy ra).
- Giờ chuẩn tăng ca = 8 giờ (không phải 9 giờ của ca), nhờ mã nhỏ trong app: tiền tăng ca NV-022 = 10.500.000 ÷ 25 ÷ 8 × 1,5 × 4 = 315.000.
- Chỉ 11 nhân viên, không phải 47 (những người kịch bản dùng); lương chỉ gán cho 3 người; NV-041 (nghỉ việc) và NV-048 (vào làm) không tạo vì bảo hiểm của hai người "chưa kiểm chứng" ở nguồn.
- Nhập file máy bằng Data Import chưa chạy: script tạo Employee Checkin từng dòng bằng REST (cùng DocType, cùng cột). Cầu nối máy chấm công thật ngoài phạm vi.
- Payroll Payable - CKKLT phải đổi loại sang Payable chỉ để Payroll Entry cho Submit; sổ sách thật ở MISA.
- Bảng lương tháng 12 chưa chạy nên tăng ca của đơn demo PROJ-0016 chưa nằm trong Excel lương gửi MISA lúc này; chi phí tăng ca của lãi đơn lấy từ Timesheet, không từ phiếu lương (LUONG-TRON.md mục 6 số 4).
- K9.C3: MISA SME 2026 không có mẫu nhập bảng lương riêng, nên bảng lương đi qua "Chứng từ NVK" (Giả định G-K9-2); file không có cột tài khoản Nợ / Có, kế toán chọn khi ghép cột; chưa thử nhập MISA thật.
(d) Trước / sau
[Bảng] Trước | Sau
- Gộp công, tính lương bằng Excel, kế toán không kiểm lại giờ; giám đốc chỉ kiểm tổng; lương gõ lại sang MISA — Công ngày do máy gộp từ lượt quét, ngày quên quét có người xác nhận ghi chú; phiếu lương sinh từ công + phép + tăng ca theo công thức cố định; bảng lương sang MISA bằng một file Excel, không gõ lại, không xuất trùng
Nhu cầu đáp ứng: N3 Nhập một lần (yêu cầu con 3.1: bảng công nhập một lần, tự sang MISA đúng mẫu nhập khẩu).
(e) Chỗ nối
[Bảng] Hướng | Khối | Dữ liệu
- Nhận — Máy chấm công — File quét vào / ra
- Nhận — K6.C4, K6.C5–C6 — Phép đã duyệt, tăng ca đã duyệt và giờ thực → công ngày
- Nhận — K2 — Xác nhận quên quét: lời quản đốc (sổ giao ca K2.C5 không ghi quên quét, nên chỗ nối này là bằng lời)
- Giao — K9.C3 — Salary Slip đã Submit (gross_pay, total_deduction, net_pay) → Excel MISA
- Giao — K7 — Lương theo trạm (không gồm tăng ca)
- Giao — K8 — Bảng công, tăng ca lũy kế, nghỉ phép
(Nguồn: K6 thiet-ke.md mục 0 và mục 4; K9 thiet-ke.md mục 0.)

## PL-13

6.10 Báo cáo theo nhịp họp (K8.C1 + K8.C3) — Kim
(a) Bối cảnh
Giám đốc họp theo ba nhịp: tuần (thứ Hai: công nợ phải thu, phải trả), tháng (báo cáo tháng làm thứ Sáu đầu tháng sau, họp thứ Bảy), quý (Chủ nhật ngay sau họp tháng cuối quý) (Nguồn: K8 thiet-ke.md mục 3 đoạn đầu; NhuCau.md 3.2, 3.4). Kịch bản chấp nhận: họp tuần T2 23/11.
Vấn đề hiện nay: công nợ lệch hai sổ — kinh doanh ghi Excel lúc giao, kế toán ghi MISA lúc xuất hóa đơn → 30/11 Đại lý E lệch 3,44 triệu (NhuCau.md 3.2); báo cáo quý *"gộp file của 5 người × 3 tháng, đếm tay sự cố, giờ dừng, giao đúng hạn, tăng ca lũy kế ≈ 1 ngày công kế toán/quý"* (NhuCau.md 3.4).
(b) Quy trình nghiệp vụ hiện tại
K8 thiết kế ghi rõ: *"Không có (khối hỗ trợ — báo cáo không tạo nghiệp vụ mới; nghiệp vụ họp tuần / tháng / quý giữ như hiện trạng)"*. Bảng dưới là hiện trạng lấy từ hồ sơ, không phải quy trình mới:
[Bảng] Nhịp | Ai lập → ai đọc | Giấy tờ (hiện trạng) | Nội dung
- Tuần (T2) — Kế toán → giám đốc — Báo cáo công nợ hằng tuần: phải thu (Excel; email / Zalo); sổ công nợ nhà cung cấp (Excel; MISA) — Số dư đầu tuần, phát sinh, đã thu / đã trả, số dư cuối; tuổi nợ
- Tháng — Kế toán → giám đốc — Báo cáo tháng (Excel) — Dòng tiền, tồn, nợ; không có lãi/lỗ (hồ sơ nói rõ)
- Quý — Kế toán → giám đốc, quản đốc — Báo cáo tổng kết quý (Excel) — Đơn hàng, sản xuất, nhân sự, bảo trì, mua, bảo hành, tài chính; sheet "Kết luận" là chữ do kế toán gõ
(Nguồn: K8 thiet-ke.md mục 1, mục 2, mục 3 dòng C3 #10; MucLuc_TaiLieu_ChungTu.md dòng QL1–QL3, MUA7, BH8; NhuCau.md 3.2, 3.4. Việc ghép bảng này từ các nguồn là của Claude.)
(c) Quy trình trên hệ thống
K8 chỉ đọc, không ghi chứng từ. Nguyên tắc: dùng báo cáo có sẵn của ERPNext, gom lại, không dựng lại báo cáo của khối khác.
[Bảng] # | Ai | Mở gì | DocType / báo cáo (nghĩa) | Chi tiết | Mức
- C1.1–2 — Kế toán — Workspace "CKKLT Họp tuần" → "Khách nợ theo tuổi nợ" (và bản tóm tắt) — Report phải thu theo tuổi nợ (accounts_receivable) — Cột còn nợ, hạn thanh toán, các khoảng tuổi nợ; bộ lọc lưu sẵn (Due Date, Age as on = Report Date, 30-60-90-120) — Cấu hình
- C1.3 — Kế toán — "Phải trả NCC theo tuổi nợ" — Report (accounts_payable) — Như trên, cho nhà cung cấp — Cấu hình
- C1.4 — Kế toán — "Số dư công nợ khách theo kỳ" — Report (trial_balance_for_party) — Chọn Từ ngày – Đến ngày = tuần: đầu kỳ, phát sinh nợ / có, cuối kỳ từng khách — Cấu hình
- C3.1 — Giám đốc — Workspace "CKKLT Tổng kết quý" (24 liên kết + 5 thẻ số) — Workspace, Number Card — Doanh thu theo mẫu tủ, theo kênh; giao hàng trễ hẹn; "Lãi đơn"; sản xuất; dừng máy; "NCC giao trễ"; bảo hành; tồn chậm; công nợ — Cấu hình
- C3.6 — Giám đốc — "CKKLT NCC giao trễ" — Report (Query Report) — Ngày nhận so ngày cần hàng của dòng đơn mua (ERPNext không có cột trễ theo nhà cung cấp) — Code
- C3.10 — Giám đốc — Dashboard "CKKLT Tổng kết quý" — Dashboard, Dashboard Chart — 5 thẻ + biểu đồ cột doanh thu theo tháng — Cấu hình
(Nguồn: K8 thiet-ke.md mục 3 dòng C1–C3; K8 trien-khai.md mục 2.) Cũng dựng sẵn Workspace "CKKLT Họp tháng" (5 thẻ: khách còn nợ, nợ nhà cung cấp, tiền thu, tiền chi, giá trị tồn) cho họp tháng.
Số đo thật (K8 trien-khai.md mục 1 và 3, 65/65 mục khớp, đọc ngày 09/12):
[Bảng] Mục | Mong đợi | Máy ra
- Còn nợ Đại lý E ngày 23/11 — 92.163.456 (= 42.710.976 + 49.452.480) — 92.163.456 (khớp số kịch bản K1)
- Còn nợ Trường THPT B — 154.539.000 — 154.539.000
- Còn nợ Bệnh viện D (cọc chưa trừ) — −59.342.976 — −59.342.976
- Tổng phải trả 23/11 — 36.400.420 (3.200.000 + 33.200.420) — 36.400.420
- Tuần 16–22/11, Bệnh viện D: đầu · có · cuối — 0 · 59.342.976 · −59.342.976 — giống
- Thẻ số quý (09/12): đơn bán · doanh thu · lệnh đang chạy · bảo hành mở · chi phí sửa máy — 14 · 689.096.160 · 16 · 1 · 3.200.000 — giống
- Doanh thu quý 4 theo mẫu tủ · theo kênh · cả năm — 2.055.758.400 (cả ba) — giống
Trên demo (KICH-BAN-DEMO.md kịch bản 9, sau khi đơn PROJ-0016 chạy xong): trang "CKKLT Tổng kết quý" của giamdoc@: đơn bán trong quý 15, doanh thu quý 913.880.160 (gồm 224.784.000 của đơn demo), lệnh đang chạy 16 (3 lệnh của đơn đã xong nên không tính); bấm liên kết Lãi đơn về đúng báo cáo của mục 6.6. Hai số 15 và 913.880.160 so với 14 và 689.096.160 lúc nghiệm thu 09/12: chênh một đơn và đúng 224.784.000 (689.096.160 + 224.784.000 = 913.880.160, phép cộng của Claude). kinhdoanh@ không thấy "Họp tuần", "Họp tháng".
Lệch so với thiết kế (K8 trien-khai.md mục 5).
- L1 Phải thu theo tuổi nợ không có cột đầu tuần / phát sinh; dùng trial_balance_for_party.
- L2 Báo cáo dòng tiền có sẵn (cash_flow) tính gián tiếp từ lãi lỗ và tồn kho: tháng 11 ra −166.125.084 trong khi tiền mặt thật là −18.059.404. Thay bằng sổ cái lọc tài khoản Cash - CKKLT. Tiền mặt cuối tháng ra âm vì ERPNext chưa có số dư tiền đầu kỳ: kế toán phải nhập số dư đầu từ MISA (chưa làm).
- L3 Bộ lọc "Age as on" mặc định là hôm nay: phải lưu sẵn "Report Date" thì tuổi nợ tính từ ngày báo cáo.
- L5 Doanh thu theo mẫu và theo kênh là hai báo cáo, không có bảng chéo mẫu × kênh.
- L7 Workspace phải để trống module: gắn module CKKLT thì mọi người dùng mẫu bị lỗi 403 vì module này không có DocType nào để đọc.
- L9 Báo cáo bảo trì chuẩn chỉ mở cho System Manager nên không gom; dùng hai báo cáo của K5.
- "Khớp sổ MISA (V6)": không đo được (sổ MISA ngoài ERPNext), chỉ đối chiếu sổ cái ERPNext.
- Lương, bảo hiểm chưa trả, nhân sự, VAT quý, kết luận quý nằm ngoài ERPNext lõi: giữ Trình bày; báo cáo tháng ghi "chưa gồm chi nhỏ tiền mặt (ở MISA)".
(d) Trước / sau
[Bảng] Trước | Sau
- Công nợ ở hai sổ lệch nhau; báo cáo quý gộp tay ≈ 1 ngày công kế toán — Một nguồn số; báo cáo tuần / tháng / quý là màn hình mở ra là có, theo vai trò; quý có một chỗ xem thay file Excel gộp
Nhu cầu đáp ứng: N3 Nhập một lần (yêu cầu con 3.2 công nợ khách một sổ; 3.4 báo cáo tự tổng hợp từ dữ liệu đã nhập).
(e) Chỗ nối
[Bảng] Hướng | Khối | Dữ liệu
- Nhận — K1 — Sales Invoice, Payment Entry → công nợ khách
- Nhận — K4 — Purchase Invoice → công nợ nhà cung cấp
- Nhận — K2, K3, K5, K6, K7, K9 — Báo cáo sản xuất, tồn, giờ dừng, tăng ca, "Lãi đơn", số kế toán
- Giao — Giám đốc, quản đốc — Báo cáo tuần, tháng, quý
(Nguồn: K8 thiet-ke.md mục 0 và mục 4.)

## PL-14

6.11 Xuất Excel sang MISA, chống xuất trùng (K9.C2) — Kim
(a) Bối cảnh
MISA SME (cài ở máy kế toán) giữ bản chính theo luật: sổ sách, thuế, hóa đơn điện tử. Lập chốt 23/11: không kết nối tự động; hóa đơn bán lập trong ERPNext, kế toán xuất Excel nhập MISA, phát hành hóa đơn điện tử ở MISA rồi chép số + ngày hóa đơn về ERPNext (Nguồn: K9 thiet-ke.md mục 0; K1 thiet-ke.md C8 #3). Kịch bản: hóa đơn Đơn 1 lập 13/11 sau nghiệm thu; Đại lý E 06/11 sau giao.
Vấn đề hiện nay: công nợ lệch vì thời điểm lập hóa đơn khác nhau giữa hai sổ; *"mỗi bộ phận một kiểu Excel, kế toán chuẩn hóa rồi nhập khẩu"*; khoảng 212 giờ/tháng nhập liệu của 4 người (Giả định G29) (NhuCau.md 3.1, N3). Thêm một ràng buộc từ MISA: chứng từ nhập từ Excel chỉ "Thêm mới", không ghi đè, nên nhập trùng thì phải xóa rồi nhập lại (xem (c)).
(b) Quy trình nghiệp vụ hiện tại
K9 thiết kế ghi: *"Không có quy trình nghiệp vụ mới (kế toán vẫn làm sổ sách ở MISA như hiện trạng); chỉ đổi cách đưa số sang."* Hiện trạng từ K1.C8:
[Bảng] # | Ai | Làm gì | Giấy tờ
- 1 — Kế toán — Nhận biên bản giao nhận / nghiệm thu, kiểm chữ ký khách và số lượng khớp phiếu xuất — Biên bản giao nhận, phiếu xuất kho
- 2 — Kế toán — Lập hóa đơn bán: dự án sau nghiệm thu, lẻ và đại lý cuối ngày sau giao. Đơn 1 13/11: 200.700.000 + 20.070.000 = 220.770.000; Đại lý E 06/11: 44.956.800 + 4.495.680 = 49.452.480, hạn 06/12 — Hóa đơn điện tử bán ra (ở MISA)
- 3 — Kế toán — Gửi khách (email); ghi dòng công nợ — Sổ công nợ khách (Excel kinh doanh)
(Nguồn: K1 thiet-ke.md mục 2 C8.) Thời điểm lập hóa đơn cho đơn dự án còn *"một chỗ nghi pháp lý"* (ghi ở hồ sơ chứng từ mục 7, dòng 4; chưa mở văn bản).
(c) Quy trình trên hệ thống
[Bảng] # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức
- 1 — Kế toán — Tạo → Hóa đơn bán hàng từ phiếu giao (lẻ, đại lý) hoặc từ đơn (dự án sau nghiệm thu); cọc tự trừ — Sales Invoice (hóa đơn bán), Property Setter — allocate_advances_automatically = 1 để dòng "Advances" tự điền — Thêm trường
- 2 — Kế toán — Mở báo cáo "CKKLT Xuất Excel cho MISA - Hóa đơn bán", chọn kỳ — Report (Query Report) — Lọc ngày hóa đơn, đã Submit, chưa có số hóa đơn MISA; cột: mã khách hàng, mã hàng MISA, % thuế GTGT, tiền thuế (chia theo tỷ lệ thành tiền dòng)… — Cấu hình
- 3 — Kế toán — Menu ⋯ → Export → Excel — — — Cần quyền export trên Sales Invoice (cấp thêm) — Cấu hình
- 4 — Kế toán — Trong MISA: Tệp → Nhập khẩu từ Excel, ghép cột, kiểm tra, thực hiện; phát hành hóa đơn điện tử — (ngoài ERPNext) — Chứng từ nhập xong ở trạng thái chưa ghi sổ, kế toán duyệt lần cuối — —
- 5 — Kế toán — Mở hóa đơn bán, chép số + ngày hóa đơn MISA về, Lưu — Sales Invoice + 2 Custom Field — ckklt_so_hoa_don_misa, ckklt_ngay_hoa_don_misa; lưu được dù hóa đơn đã Submit — Thêm trường
- 6 — Máy — Chạy lại báo cáo cùng kỳ — Report — Hóa đơn đã có số → 0 dòng (chống xuất trùng). Chọn "Gồm cả hóa đơn đã có số" thì hiện lại, mang số — Cấu hình
(Nguồn: K9 thiet-ke.md mục 3 dòng C2 #1–#2; K9 trien-khai.md mục 2; K1 thiet-ke.md C8 #2.)
Cơ chế chống trùng. MISA không chặn nhập trùng vì chỉ "Thêm mới" (nguyên văn nguồn MISA: chứng từ chỉ "Thêm mới", "chưa hỗ trợ hình thức Cập nhật hoặc Ghi đè"; sửa thì "xóa chứng từ đã nhập khẩu trước đó" rồi nhập lại) nên chống trùng phải làm ở phía ERPNext (K9 trien-khai.md mục 6.1). Với hóa đơn bán, chính ô số hóa đơn MISA là ô đánh dấu (*"số trống thì báo cáo lần sau vẫn liệt kê (nhắc việc, không cần ô đánh dấu riêng)"*). Với phiếu kho, hóa đơn mua, phiếu lương dùng ô riêng ckklt_da_xuat_misa (cùng cơ chế, mục 6.9 và K9.C1, C4).
Số đo thật (K9 trien-khai.md mục 3, kịch bản B; 58/58 sau sửa chiều 10/12): hóa đơn ACC-SINV-2026-00007 (Đơn 3, 80 tủ) ra 2 dòng (6N × 80 = 160.560.000; PHU-PHI-DON-GAP 19.267.200); Σ thành tiền 179.827.200 = net_total; Σ thuế 17.982.720; lưu số K9-THU-0001 sau Submit → báo cáo hết dòng; kinhdoanh@ mở báo cáo bị chặn.
Trên demo (KICH-BAN-DEMO.md Phần A bước 4 và kịch bản 10): ketoan@ mở báo cáo, từ 07/12 đến 10/12/2026 → 2 dòng (tủ, phụ phí) của ACC-SINV-2026-00008, Σ thành tiền 224.784.000, tiền thuế GTGT 22.478.400, % thuế GTGT 10, có Mã khách hàng (KH-BENH-VIEN-D) và Mã hàng MISA; Export Excel; điền Số hóa đơn MISA = DEMO-0001 và Ngày → chạy lại báo cáo ra 0 dòng. Dọn sau demo (bắt buộc): xóa hai ô vừa điền để lần sau demo lại được; thiếu bước này báo cáo ra 0 dòng ngay từ đầu.
Lệch so với thiết kế và chỗ chưa chắc (K9 trien-khai.md mục 5, 6).
- Frappe chỉ cho xuất báo cáo nếu có quyền export trên DocType gốc; Accounts User chuẩn không có → thêm Custom DocPerm (ngay cả báo cáo hóa đơn bán dựng 04/12 cũng chưa xuất được cho kế toán).
- Bộ lọc kiểu ô tích không chạy với Query Report SQL → dùng ô chọn có giá trị mặc định.
- Tên cột MISA ↔ cột Excel là Giả định (G-K9-1): chưa có tệp mẫu tải từ MISA; mã khách hàng và mã hàng đang là mã thử KH-… / MS-… (Giả định G-K9-3), kế toán phải ghi đè bằng mã MISA thật. Tài khoản Nợ / Có, hình thức thanh toán không thêm; kế toán chọn khi ghép cột.
- Chưa thử nhập vào MISA thật (khi bị hỏi "nhập được ngay chưa", trả lời đúng như vậy, KICH-BAN-DEMO.md Phần A bước 4).
- Hóa đơn bán lập từ đơn, không từ phiếu giao, nên cột "Phiếu giao" của Excel trống (tiền và giá vốn vẫn đúng).
- % thuế tính theo hóa đơn, không theo từng mặt hàng; hóa đơn không có dòng thuế ra 0 (không phân biệt "0%" với "không chịu thuế").
(d) Trước / sau
[Bảng] Trước | Sau
- Kế toán gõ / chuẩn hóa lại từng hóa đơn vào MISA; số hóa đơn điện tử không về hệ thống nên công nợ lệch — Hóa đơn nhập một lần ở ERPNext, xuất thành file đúng cột; số hóa đơn điện tử chép về; hóa đơn đã chuyển không xuất lần hai
Nhu cầu đáp ứng: N3 Nhập một lần (yêu cầu con 3.2: công nợ khách một sổ).
(e) Chỗ nối
[Bảng] Hướng | Khối | Dữ liệu
- Nhận — K1.C8 — Sales Invoice đã Submit
- Giao — K1 — Số + ngày hóa đơn điện tử (chép tay)
- Giao — K8 — Một nguồn công nợ
- Cùng cơ chế — K3, K4, K6 — Phiếu kho (K9.C1), hóa đơn mua (K9.C4), bảng lương (K9.C3, mục 6.9)
Một chiều dữ liệu duy nhất ngược về ERPNext là số hóa đơn điện tử (chép tay) và số chi phí chung (nhập tay) (Nguồn: K9 thiet-ke.md mục 4).

## PL-15

6.12 Tra cứu tài liệu (K10.C3 + K10.C4) — Kim
> Việc này không nằm trong demo (KICH-BAN-DEMO.md: *"K10 không nằm trong demo này: K1–K9 không đọc gì từ K10"*); giữ vì phủ nhu cầu N5. K10 do Kim và Tuấn Anh làm (PR #3 feat/rag-k10); Claude chỉ ghép thiết kế và dựng nạp tự động (Nguồn: K10 thiet-ke.md mục 3, mục 6).
(a) Bối cảnh
Khi nào: thợ mới vào · quên cách làm mẫu ít làm (1K, 1T theo đơn) · ca 2 không có quản đốc · máy báo lỗi cần tra hướng dẫn hãng (NhuCau.md 5.2). Vấn đề hiện nay: thợ hỏi tổ trưởng, quản đốc, kỹ thuật; ca 2 gọi điện quản đốc; bản vẽ và chương trình CNC nằm ở máy kỹ thuật, chép USB; giám đốc tự nhận *"quản đốc, kỹ thuật nghỉ là chậm"*. Hồ sơ ghi trung thực: đây là bằng chứng yếu nhất trong 5 nhu cầu — *"kịch bản không có việc làm sai vì không tra được; lý do chính là đề tài bắt buộc chatbot; phần đắt là viết tài liệu, không phải phần mềm"* (NhuCau.md 5.2).
RAG (viết tắt của Retrieval-Augmented Generation, tạm dịch "tạo sinh có tăng cường truy hồi" — giải nghĩa chung của Claude, không trích từ tài liệu dự án): thay vì để mô hình AI trả lời từ trí nhớ, hệ thống tìm các đoạn tài liệu liên quan trong kho của xưởng rồi bắt mô hình chỉ trả lời theo các đoạn đó, kèm tên nguồn; không có thì nói "không tìm thấy". Ví dụ: thợ hỏi "vành chắn máy mài có bắt buộc phải lắp không?" → hệ thống tìm quy trình vận hành máy mài và trả lời kèm tên tài liệu và trang.
(b) Quy trình nghiệp vụ hiện tại
K10 thiết kế ghi "Không có (khối hỗ trợ)". Hiện trạng từ hồ sơ (NhuCau.md 5.1, 5.2):
[Bảng] # | Ai | Làm gì | Giấy tờ
- 1 — Kỹ thuật — Giữ bản vẽ, chương trình CNC ở máy kỹ thuật; chép USB cho nơi cần — Mẫu tủ + định mức + bản vẽ
- 2 — Quản đốc — [suy luận] Chưa có quy trình vận hành viết thành văn bản chung (hồ sơ không ghi giấy tờ SOP riêng; hiện thợ hỏi người) — —
- 3 — Thợ — Cần tra thì hỏi tổ trưởng / quản đốc / kỹ thuật; ca 2 gọi điện quản đốc — Không có
(c) Quy trình trên hệ thống
[Bảng] # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức
- C1 — Kỹ thuật — Tạo bản ghi tài liệu, đính kèm tệp, gắn mẫu tủ / trạm / công đoạn, chọn vai trò được xem — Tai Lieu Xuong (tài liệu xưởng, DocType tự tạo của nhóm) — tieu_de, tep_tai_lieu, loai, vai_tro_duoc_xem, mau_tu (Link Item), tram_lam_viec (Link Workstation)… — Code
- C2 — Quản đốc — Viết SOP (quy trình vận hành) ngoài hệ thống (Word, theo mẫu), đưa kỹ thuật tải lên — File (tệp) — Có sẵn — Có sẵn
- C3 — Quản trị / máy — Lưu hoặc sửa Tai Lieu Xuong → máy tự nạp: trích chữ → chia đoạn → tạo vector (dãy số biểu diễn nghĩa) → ghi Doan Tai Lieu — Doan Tai Lieu (đoạn tài liệu, DocType tự tạo) — Chạy job nền trong ERPNext (từ 10/12); nút Nạp lại; đoạn không đổi thì lấy từ bộ đệm, không gọi lại dịch vụ AI — Code
- C4 — Thợ, tổ trưởng — Mở trang "Tra cứu tài liệu xưởng", gõ câu hỏi — Page (trang) tra-cuu-tai-lieu, API hoi_tai_lieu — Lọc đoạn theo vai trò người hỏi trước khi tìm; lấy các đoạn gần nghĩa nhất; dịch vụ AI (Google Gemini) trả lời kèm tên tài liệu nguồn; bấm tên mở tệp (có kiểm quyền); không có thông tin thì trả "KHÔNG TÌM THẤY" — Code
(Nguồn: K10 thiet-ke.md mục 3; K10 trien-khai.md mục 2, 7.1.) Dịch vụ AI: Google Gemini, embedding gemini-embedding-001 768 chiều, trả lời bằng model flash-lite, gọi bằng HTTP; khóa API chỉ ở site_config.json / rag/.env, không đưa vào mã (K10 thiet-ke.md mục 3, 6).
Số đo thật (K10 trien-khai.md mục 3, 7, 8; chấm 122 câu bằng Gemini thật 11/12; bản đang dùng là bản có xếp hạng lại):
[Bảng] Tiêu chí | Kết quả
- Truy hồi đúng tài liệu — 106/106
- Có căn cứ — 103/106
- Chính xác — 105/106
- Từ chối đúng (không có thông tin thì nói không có) — 12/12
- Chặn ngoài quyền — 4/4
- Thời gian — 9,7 giây/câu (trung vị 3,9)
- Nghiệm thu ERPNext 11/12 — 23/23 đạt
- Quyền — kinhdoanh@ hỏi manual máy chấn → bị chặn / "KHÔNG TÌM THẤY"; mở tệp manual → 403; danh sách Doan Tai Lieu → 403
Trung thực về điểm số (K10 trien-khai.md mục 8.3): xếp hạng lại không làm tổng điểm tăng: đạt trọn câu 120/122 (không xếp hạng lại) so 119/122 (bản đang dùng); nó sửa đúng hai câu truy hồi sai đã biết (22 và 117) nhưng mỗi lượt chấm lại hỏng một vài câu khác do dao động của mô hình, nên không được nói xếp hạng lại làm hệ thống chính xác hơn.
Trình diễn nếu cần (K10 trien-khai.md mục 4): totruong@ hỏi "Vành chắn bảo vệ của máy mài có bắt buộc phải lắp không?" → có câu trả lời và nguồn SOP; kinhdoanh@ hỏi "Theo manual máy chấn BP-3305CNC có được đặt tay vào vùng khuôn không?" → "KHÔNG TÌM THẤY", không nguồn. Hạn mức gói miễn phí 500 lượt sinh/ngày, một lượt chấm 122 câu tốn khoảng 244: không chấm lại trong 24 giờ trước demo.
Lệch so với thiết kế (đáng nói thật). Thiết kế K10 ban đầu (09/12) không đối chiếu với sơ đồ RAG chuẩn của giáo trình (mục 10.4.2–10.4.3, trang 63–64); hồ sơ ghi đó là lỗi của khâu thiết kế (K10 thiet-ke.md mục 7). Đã sửa: thêm xếp hạng lại (11/12); nạp thành job nền trong ERPNext thay vì script ngoài; bộ đệm ma trận vector trong Redis (1,054 giây → 0,002 giây); ghi bộ đệm vector sau từng lô để hết hạn mức giữa chừng không mất vector đã tạo. Còn thiếu: tìm kiếm lai (từ khóa + ngữ nghĩa), mở rộng câu hỏi (cố ý không làm, có lý do trong hồ sơ), CSDL vector thật (hiện so cosine bằng numpy trong bộ nhớ, đủ cho 648 đoạn), OCR cho PDF ảnh quét. Vai trò: dùng Manufacturing Manager, CKKLT Tổ trưởng, Manufacturing User vì site chưa có vai trò thợ chấn / thợ đột riêng. Tài liệu hóa chất và manual là bản "tương đương", không phải sản phẩm xưởng thật dùng; thiếu manual máy đột CNC. Lúc 10/12 tối còn nhiều tài liệu chưa nạp xong vì hết hạn mức embedding ngày (K10 trien-khai.md mục 7.4).
(d) Trước / sau
[Bảng] Trước | Sau
- Tài liệu ở máy một người; thợ hỏi người; ca 2 gọi điện — Tài liệu một chỗ có phân quyền; thợ gõ câu hỏi tại máy, nhận trả lời kèm nguồn, hoặc "không có"; tài liệu ngoài quyền không bao giờ đến tay mô hình
Nhu cầu đáp ứng: N5 Tri thức dùng chung (5.1 dữ liệu chính ở chỗ chung có phân quyền; 5.2 thợ tra tài liệu tại máy, trả lời có trích nguồn).
(e) Chỗ nối
[Bảng] Hướng | Khối | Dữ liệu
- Nhận — K7 — Bản vẽ, thông số mẫu tủ (gắn mau_tu)
- Nhận — K5 — Danh sách máy / trạm (gắn tram_lam_viec)
- Giao — Thợ, tổ trưởng — Câu trả lời kèm nguồn
Chỉ là liên kết để lọc tài liệu theo máy, không ghi ngược (K10 thiet-ke.md mục 4). K1–K9 không đọc gì từ K10 (KICH-BAN-DEMO.md).

## PL-16

H3. Phiếu tăng ca có trần → chấm công → bảng chấm giờ → hồ sơ lãi đơn
Đường đi (đơn demo, Nguồn: LUONG-TRON.md bước 37–42; 8.4):

[Hành chính]  Shift Assignment (phiếu tăng ca): 4 giờ, ô "đơn" = PROJ-0016 ── lưu: Server Script kiểm trần 4 / 40 / 200
│ Workflow "CKKLT Duyệt tăng ca"
[Giám đốc]    "Duyệt" (HR Manager)
[Máy chấm công] 20 lượt quét Employee Checkin ── tính giờ → Attendance (giờ tăng ca thực 4,0) ── Submit
│ Server Script "CKKLT Tăng ca vào đơn"
Timesheet TS-2026-00023…00032 (Activity Type "Tăng ca đơn hàng", 76.000 / giờ, ô project = PROJ-0016)
▼
Project PROJ-0016: chi phí 40 giờ × 76.000 = 3.040.000 → báo cáo "Lãi đơn"

Các tầng xây (Nguồn: 8.4; K6 trien-khai.md mục 2. Mã: fixtures/server_script.json):
[Bảng] Tầng | Xây gì (tên thật) | Làm bằng gì, nằm ở đâu | Cần có trước
- 0 Nền — Cài app hrms (Frappe HR, nhân sự – chấm công – lương) sau erpnext và trước ckklt, vì fixtures của ckklt có trường trên DocType của hrms. Bật server_script_enabled trong cấu hình site; thiếu dòng này thì kiểm trần im lặng không chạy — dev/setup.ps1, dev/container/02-tao-site.sh — Bench, site
- 1 Gạch danh mục — Employee (11 người) + Custom Field ckklt_tang_ca_dau_nam (giờ tăng ca cộng dồn từ 01/01). Shift Type Ca 1, Ca 2, "Ca 1 tăng ca". Overtime Type "Tăng ca ngày thường" (trần 4 giờ / ngày, hệ số 1,5). Activity Type "Tăng ca đơn hàng" (76.000 / giờ, Giả định K8). Project lấy từ H1 — k6_du_lieu.py (dữ liệu); Custom Field → fixtures — Tầng 0
- 2 Phòng chính — Shift Assignment (có sẵn trong hrms) + Custom Field ckklt_gio_tang_ca_du_kien, ckklt_project (Link → Project, ô trỏ phiếu tăng ca về hồ sơ đơn). Attendance, Timesheet dùng nguyên — fixtures custom_field.json — Project phải có (H1) thì ô Link mới chọn được
- 3 Logic gắn vào phòng — Server Script CKKLT Trần tăng ca (chạy trước khi lưu Shift Assignment): cộng giờ dự kiến của các phiếu khác chưa hủy, thay bằng giờ thực ở ngày đã có Attendance, cộng số đầu năm → vượt 4 giờ / ngày, 40 giờ / tháng hay 200 giờ / năm thì chặn và báo còn được bao nhiêu giờ. Query Report "CKKLT Tăng ca lũy kế" — fixtures server_script.json, report.json — Tầng 1 (Employee.ckklt_tang_ca_dau_nam), tầng 2
- 4 Cửa và khóa — Workflow "CKKLT Duyệt tăng ca": nháp → chờ giám đốc → đã duyệt; Duyệt và Trả lại chỉ HR Manager. hanhchinh@ thử Duyệt bị chặn — fixtures workflow.json
- 5 Hành lang sang phòng sau — Server Script CKKLT Tăng ca vào đơn (chạy sau khi Submit Attendance): giờ tăng ca thực > 0 thì tìm phiếu tăng ca cùng người, cùng ngày, đã duyệt, có ckklt_project → tạo và Submit một Timesheet có project = hồ sơ đơn; chống trùng bằng ghi chú "Tăng ca <mã chấm công>". Timesheet có ô project nên ERPNext tự cộng chi phí vào Project — fixtures server_script.json — Đọc Shift Assignment.ckklt_project (tầng 2) và Activity Type (tầng 1): đây là chỗ app hrms lắp vào app erpnext
- 6 Đóng gói — Server Script, Custom Field, Workflow, báo cáo → fixtures; Shift Type, Overtime Type, Employee, cơ cấu lương → script k6_du_lieu.py; thứ tự cài app ghi trong dev/README.md
- 7 Đi thử — K6 76/76: 5 giờ bị chặn "vượt trần 4 giờ/ngày"; dòng thứ 11 đạt 44 giờ / tháng bị chặn; 202 giờ / năm bị chặn. Đơn demo: 10 phiếu → 20 lượt quét → 10 Attendance → 10 Timesheet → PROJ-0016 3.040.000 — k6_nghiem_thu.py, luong_tron.py
Vì sao tăng ca vào đơn chỉ đi "một đường": chỉ có Attendance (giờ thực) mới sinh Timesheet; phiếu tăng ca không ghi đơn thì có giờ công nhưng không sinh chi phí đơn. Giờ dự kiến (trên phiếu) chỉ dùng để kiểm trần, không vào lãi. Nhờ vậy chi phí không bị tính hai lần (8.4).

## PL-17

H3. Phiếu tăng ca có trần → chấm công → bảng chấm giờ → hồ sơ lãi đơn
Đường đi (đơn demo, Nguồn: LUONG-TRON.md bước 37–42; 8.4):

[Hành chính]  Shift Assignment (phiếu tăng ca): 4 giờ, ô "đơn" = PROJ-0016 ── lưu: Server Script kiểm trần 4 / 40 / 200
│ Workflow "CKKLT Duyệt tăng ca"
[Giám đốc]    "Duyệt" (HR Manager)
[Máy chấm công] 20 lượt quét Employee Checkin ── tính giờ → Attendance (giờ tăng ca thực 4,0) ── Submit
│ Server Script "CKKLT Tăng ca vào đơn"
Timesheet TS-2026-00023…00032 (Activity Type "Tăng ca đơn hàng", 76.000 / giờ, ô project = PROJ-0016)
▼
Project PROJ-0016: chi phí 40 giờ × 76.000 = 3.040.000 → báo cáo "Lãi đơn"

Các tầng xây (Nguồn: 8.4; K6 trien-khai.md mục 2. Mã: fixtures/server_script.json):
[Bảng] Tầng | Xây gì (tên thật) | Làm bằng gì, nằm ở đâu | Cần có trước
- 0 Nền — Cài app hrms (Frappe HR, nhân sự – chấm công – lương) sau erpnext và trước ckklt, vì fixtures của ckklt có trường trên DocType của hrms. Bật server_script_enabled trong cấu hình site; thiếu dòng này thì kiểm trần im lặng không chạy — dev/setup.ps1, dev/container/02-tao-site.sh — Bench, site
- 1 Gạch danh mục — Employee (11 người) + Custom Field ckklt_tang_ca_dau_nam (giờ tăng ca cộng dồn từ 01/01). Shift Type Ca 1, Ca 2, "Ca 1 tăng ca". Overtime Type "Tăng ca ngày thường" (trần 4 giờ / ngày, hệ số 1,5). Activity Type "Tăng ca đơn hàng" (76.000 / giờ, Giả định K8). Project lấy từ H1 — k6_du_lieu.py (dữ liệu); Custom Field → fixtures — Tầng 0
- 2 Phòng chính — Shift Assignment (có sẵn trong hrms) + Custom Field ckklt_gio_tang_ca_du_kien, ckklt_project (Link → Project, ô trỏ phiếu tăng ca về hồ sơ đơn). Attendance, Timesheet dùng nguyên — fixtures custom_field.json — Project phải có (H1) thì ô Link mới chọn được
- 3 Logic gắn vào phòng — Server Script CKKLT Trần tăng ca (chạy trước khi lưu Shift Assignment): cộng giờ dự kiến của các phiếu khác chưa hủy, thay bằng giờ thực ở ngày đã có Attendance, cộng số đầu năm → vượt 4 giờ / ngày, 40 giờ / tháng hay 200 giờ / năm thì chặn và báo còn được bao nhiêu giờ. Query Report "CKKLT Tăng ca lũy kế" — fixtures server_script.json, report.json — Tầng 1 (Employee.ckklt_tang_ca_dau_nam), tầng 2
- 4 Cửa và khóa — Workflow "CKKLT Duyệt tăng ca": nháp → chờ giám đốc → đã duyệt; Duyệt và Trả lại chỉ HR Manager. hanhchinh@ thử Duyệt bị chặn — fixtures workflow.json
- 5 Hành lang sang phòng sau — Server Script CKKLT Tăng ca vào đơn (chạy sau khi Submit Attendance): giờ tăng ca thực > 0 thì tìm phiếu tăng ca cùng người, cùng ngày, đã duyệt, có ckklt_project → tạo và Submit một Timesheet có project = hồ sơ đơn; chống trùng bằng ghi chú "Tăng ca <mã chấm công>". Timesheet có ô project nên ERPNext tự cộng chi phí vào Project — fixtures server_script.json — Đọc Shift Assignment.ckklt_project (tầng 2) và Activity Type (tầng 1): đây là chỗ app hrms lắp vào app erpnext
- 6 Đóng gói — Server Script, Custom Field, Workflow, báo cáo → fixtures; Shift Type, Overtime Type, Employee, cơ cấu lương → script k6_du_lieu.py; thứ tự cài app ghi trong dev/README.md
- 7 Đi thử — K6 76/76: 5 giờ bị chặn "vượt trần 4 giờ/ngày"; dòng thứ 11 đạt 44 giờ / tháng bị chặn; 202 giờ / năm bị chặn. Đơn demo: 10 phiếu → 20 lượt quét → 10 Attendance → 10 Timesheet → PROJ-0016 3.040.000 — k6_nghiem_thu.py, luong_tron.py
Vì sao tăng ca vào đơn chỉ đi "một đường": chỉ có Attendance (giờ thực) mới sinh Timesheet; phiếu tăng ca không ghi đơn thì có giờ công nhưng không sinh chi phí đơn. Giờ dự kiến (trên phiếu) chỉ dùng để kiểm trần, không vào lãi. Nhờ vậy chi phí không bị tính hai lần (8.4).

## PL-18

8.1 K1 + K7: báo giá đơn gấp có lãi dự kiến, Workflow chặn phụ phí dưới hòa vốn
Nghiệp vụ. Doanh nghiệp nhận đơn lớn, hạn gấp (dưới 3 tuần). Trước đây "nhận đơn mà không biết lời hay lỗ" (slide 6: đơn bệnh viện không phụ phí lỗ 3,8 tr). Cần: báo giá tự ra lãi dự kiến; nếu lỗ thì tính phụ phí hòa vốn; giám đốc duyệt, không cho duyệt phụ phí thấp hơn mức hòa vốn nếu không ghi lý do. (Nguồn: 03-anh-xa-doctype.md hàng 5–9.)
DocType (nghĩa tiếng Việt). Quotation (báo giá) + Quotation Item (dòng hàng); Item (chứa giá thành); Customer/Customer Group (nhóm khách: lẻ, đại lý, dự án); Pricing Rule (quy tắc giảm giá theo kênh); Workflow trên Quotation; Project (hồ sơ lãi đơn).
Đã cấu hình gì (Nguồn: 03-anh-xa-doctype.md; K1 trien-khai.md mục 2; Mã: bao_gia.py, du_an.py, hooks.py):
[Bảng] Thành phần | Tên thật | Làm gì
- Custom Field trên Quotation — ckklt_don_gap, ckklt_ngay_giao_hua, ckklt_cp_tang_ca, ckklt_cp_xe_thue, ckklt_cp_cuoc_thep; ô chỉ đọc ckklt_gia_von_day_du, ckklt_lai_theo_bang, ckklt_lai_khong_phu_phi, ckklt_hoa_von_pct, ckklt_lai_du_kien; ô nhập ckklt_phu_phi_pct, ckklt_ly_do_duoi_hoa_von — Nhập chi phí phát sinh, xem lãi
- Custom Field trên Item — ckklt_phu_phi_ngoai_sx, ckklt_phu_phi_cong_suat, ckklt_gia_thanh_san_xuat, ckklt_gia_thanh_day_du — Giá thành đầy đủ của từng mẫu tủ
- Code Python — ckklt/bao_gia.py hàm tinh_lai_du_kien (móc vào Quotation.validate); ckklt/gia_thanh.py; public/js/quotation.js (thanh nhắc màu) — Tính lãi, hòa vốn, chèn dòng phụ phí
- Workflow — CKKLT Duyệt báo giá đơn gấp (3 Workflow State, 4 Action, 4 chuyển trạng thái): đơn gấp (doc.ckklt_don_gap == 1) đi qua giám đốc; đơn thường duyệt thẳng ("CKKLT Gửi khách") — Quy trình duyệt
- Vai trò — Sales User (kinh doanh), Sales Manager (giám đốc)
- Pricing Rule — 3 quy tắc CKKLT Giảm kênh … (lẻ −4%, đại lý −16%, dự án −10%, Giả định G3) — Giá theo kênh
- Hook — Sales Order.on_submit → ckklt.du_an.tu_tao_project — Tự mở Project khi đơn dự án / đơn gấp
Chặn phụ phí dưới hòa vốn nằm ở đâu — điểm cần nói đúng. Việc chặn không phải một "ô" của Workflow mà là mã Python trong bao_gia.py: nếu ckklt_don_gap bật, workflow_state = "CKKLT Đã duyệt", phụ phí chọn < mức hòa vốn và chưa nhập lý do thì frappe.throw báo "Phụ phí …% thấp hơn mức hòa vốn …%. Nhập 'Lý do duyệt dưới hòa vốn' nếu vẫn muốn duyệt." Workflow lo *ai duyệt*, mã lo *điều kiện duyệt* (Mã: bao_gia.py dòng 56–66).
Mức xây. Có sẵn (Quotation, Project, Pricing Rule) + Thêm trường + Cấu hình (Workflow) + Code (hook tính lãi).
Công thức (Nguồn: bao_gia.py đầu file; K7 thiết kế C4):
lãi theo bảng = doanh thu − giá thành đầy đủ × SL · lãi không phụ phí = lãi theo bảng − (tăng ca + xe thuê + cước lô thép) · phụ phí hòa vốn % = lỗ ÷ doanh thu (0 nếu không lỗ) · lãi dự kiến cuối = lãi không phụ phí + doanh thu × phụ phí chọn.
Số nghiệm thu — đơn demo 100 tủ (Nguồn: LUONG-TRON.md bước 1–10, SAL-QTN-2026-00011): doanh thu 100 × 2.007.000 = 200.700.000 · giá thành đầy đủ × SL 193.953.049,50 · lãi theo bảng 6.746.950,50 · lãi không phụ phí −2.293.049,50 (trừ tăng ca 3.040.000 và xe 6.000.000) · phụ phí hòa vốn 1,14% · phụ phí chọn 12% = 24.084.000 · lãi dự kiến cuối 21.790.950,50 · tổng có VAT 10% 247.262.400. Cả 10 mục khớp.
Nghiệm thu từng khối: K1 40/40 (K1 trien-khai.md), K7 71/71 (K7 trien-khai.md); trong đó kịch bản A (đơn 80 tủ, SAL-QTN-2026-00004) cho hòa vốn 2,27%, phụ phí 12% = 19.267.200, và phụ phí 0,5% bị chặn khi giám đốc duyệt. Lệch ≤ 40 đ ở vài số do làm tròn giá thành 1.939.530,495 đ/tủ.
Đổi nghiệp vụ thì sửa ở đâu (ví dụ cụ thể, Nguồn: 03-anh-xa-doctype.md hàng 4, 5, 6, 8, 9):
[Bảng] Muốn đổi | Sửa ở | Cần mã không
- % giảm kênh đại lý từ 16% thành 14% — Desk → Pricing Rule (giám đốc, vai trò Sales Manager) — Không
- Thêm bước duyệt hoặc đổi vai trò duyệt — Desk → Workflow "CKKLT Duyệt báo giá đơn gấp" (cột Allowed, điều kiện) — Không
- Thêm khoản phát sinh mới (ví dụ phí bốc xếp) — Thêm Custom Field trên Quotation và cộng vào biến phat_sinh trong bao_gia.py — Một dòng mã
- Đổi công thức hòa vốn — ckklt/bao_gia.py hàm tinh_lai_du_kien — Có
- Đổi ngưỡng "hạn < 3 tuần = gấp" — hằng SO_NGAY_GAP (hiện 21) trong bao_gia.py — Có
- Đổi phụ phí/tủ ngoài sản xuất — Desk → Item LOCKER-6N → mục "Giá thành CKKLT (K7)" — Không
Lưu ý nghiệp vụ: "đơn gấp" hiện là ô tick tay. Phần "vượt phần năng lực trống" cần K2 nên chưa tự xét; hạn dưới 21 ngày mà chưa tick thì chỉ nhắc, không chặn (03-anh-xa-doctype.md hàng 9).
Màn hình demo (K1 trien-khai.md mục 4; LUONG-TRON.md mục 8): kinhdoanh@ mở báo giá SAL-QTN-2026-00011 — ô "Đơn lớn/gấp", lãi dự kiến, thanh nhắc hòa vốn, trạng thái "CKKLT Đã duyệt"; giamdoc@ mở một báo giá mới ở "Chờ GĐ duyệt", nhập phụ phí 0,5%, bấm Duyệt → thấy thông báo chặn; kinhdoanh@ mở đơn SAL-ORD-2026-00027 thấy ô Project = PROJ-0016.
8.1b K1.C5: chốt đơn, giữ hàng, mở hồ sơ lãi đơn, thu cọc
Nghiệp vụ. Khách đồng ý → kinh doanh chốt đơn, ghi điều khoản hợp đồng (mốc thanh toán, mức phạt trễ), giữ hàng nếu hàng đã có tồn (hứa ngày giao lần 2), kế toán theo dõi cọc. Đơn dự án / đơn gấp phải có hồ sơ lãi đơn để gom chi phí. (Nguồn: K1-ban-hang/thiet-ke.md mục 2, C5, bước 1–5.) Quy tắc đáng nhớ: cọc 30% trong 3 ngày kể từ ký; phạt trễ 0,1%/ngày, tối đa 5% giá trị phần trễ (Giả định K14); hàng chưa làm thì không giữ được, ngày giao = delivery_date và K2 xếp lịch (thiết kế C5 #5).
DocType. Sales Order (đơn bán) + Sales Order Item; Stock Reservation Entry (phiếu giữ tồn); Stock Settings (cài đặt kho, loại DocType "Single" — một bản ghi duy nhất); Project (hồ sơ lãi đơn); Payment Entry (phiếu thu cọc); Payment Terms Template (mẫu điều khoản thanh toán); Customer.credit_limit (hạn mức nợ).
Đã cấu hình gì (Nguồn: K1 trien-khai.md mục 2; Mã: du_an.py, hooks.py):
[Bảng] Việc | Cách làm | Tên thật
- Điều khoản thanh toán — Payment Terms Template "Cọc 30% – 70% sau nghiệm thu" (30% hạn 0 ngày, 70% hạn 30 ngày) gắn vào khách — dữ liệu, tạo bằng k1_du_lieu.py
- Phạt trễ hợp đồng — 2 Custom Field trên Sales Order (chỉ ghi số, chưa tự tính phạt) — ckklt_phat_tre_pct_ngay (0,1), ckklt_phat_tre_tran_pct (5)
- Giữ hàng — Bật 3 ô trong Stock Settings; từ đó Submit đơn thì ERPNext tự sinh Stock Reservation Entry cho hàng có tồn — enable_stock_reservation, auto_reserve_stock, allow_partial_reservation = 1 (mức Cấu hình, không mã)
- Kiểm hạn mức nợ — Có sẵn của ERPNext khi Submit đơn; phải đặt Accounts Settings.credit_controller = Sales Master Manager, nếu để trống thì không ai (kể cả giám đốc) Submit được đơn vượt hạn mức (K1 mục 5 số 1) — cấu hình
- Tự mở hồ sơ lãi đơn — Hook Sales Order.on_submit → hàm tu_tao_project trong apps/ckklt/ckklt/du_an.py; chỉ mở cho đơn thuộc nhóm khách "Dự án" hoặc có báo giá nguồn tick ckklt_don_gap; đã có Project thì bỏ qua (không tạo trùng) — Mức Code, 1 dòng trong doc_events
- Thu cọc — Nút Tạo → Thanh toán từ đơn; số tiền đã thu ghi ngược lên đơn ở ô advance_paid — Payment Entry — có sẵn
Cho tồn khả dụng: báo cáo "CKKLT Tủ thiếu cho đơn" (K2). Báo cáo (Script Report trong app) đọc Bin (tồn), phần "khách khác đang chờ" (reserved_qty — số đã giữ cho đơn khác), phần "làm sẵn còn phải làm" từ Production Plan, rồi ra khả dụng và thiếu cho một đơn; "khách chờ" trừ chính đơn đang xét (K2 trien-khai.md mục 2 C1 #4, L1). Nối với giữ hàng: tồn đã được Stock Reservation Entry giữ cho đơn khác thì không tính là khả dụng cho đơn mới. Ví dụ đơn 80 tủ 6N (KB-1): tồn 21, khách chờ 11, làm sẵn 104 trừ bán thường 92 → khả dụng 22, thiếu 58 (80 − 22). Phép ghép 21 − 11 + (104 − 92) = 22 là cách tôi tự khớp từ các cột báo cáo [suy luận]. kinhdoanh@ (Sales User) cũng chạy ra 58.
Số nghiệm thu (K1 trien-khai.md, tổng 40/40):
- Giữ hàng: Stock Reservation Entry MAT-SRE-2026-00001…00004 sinh tự động (80, 24, 24 rồi hủy khi đơn thử bị hủy, 100) — K1 mục 1.
- Hồ sơ lãi đơn tự mở: PROJ-0002 (Bệnh viện D, đơn gấp), PROJ-0003 (Trường THPT B, nhóm Dự án); đơn Đại lý E (không gấp, không dự án) không mở.
- Cọc: đơn Trường THPT B tổng 220.770.000 → cọc 30% = 66.231.000, advance_paid đúng sau thu (ACC-PAY-2026-00004); hóa đơn bán sau đó tự trừ cọc, còn nợ 154.539.000.
- Hạn mức: Đại lý E dư nợ 92.163.456 ≤ hạn mức 100.000.000 → đơn thứ nhất qua; đơn thứ hai (141.615.936 > 100.000.000) kinhdoanh@ bị chặn "Credit limit has been crossed…", giamdoc@ Submit qua.
- Đơn demo (LUONG-TRON.md bước 11–14): SAL-ORD-2026-00027 tổng 247.262.400; cọc 30% = 74.178.720 (dòng 1 lịch thanh toán); Project tự mở = PROJ-0016; advance_paid sau ACC-PAY-2026-00007 = 74.178.720. Đơn demo là hàng làm mới nên không có bước giữ hàng; bằng chứng giữ hàng là các đơn K1 ở trên. [suy luận: tài liệu luồng trọn không nhắc Stock Reservation Entry của đơn demo]
Đổi nghiệp vụ thì sửa ở đâu:
[Bảng] Muốn đổi | Sửa ở
- Mức cọc 30/70 thành 40/60 — Desk → Payment Terms Template "Cọc 30% – 70% sau nghiệm thu"
- Hạn mức nợ một đại lý — Desk → Customer → bảng Credit Limit
- Tắt giữ hàng tự động — Desk → Stock Settings → bỏ auto_reserve_stock
- Đơn nào được tự mở hồ sơ lãi đơn (ví dụ thêm nhóm khách "Nhà máy") — apps/ckklt/ckklt/du_an.py (hàm _thuoc_dien, hằng NHOM_DU_AN); phương án không mã: nút Tạo → Project trên đơn
- Mức phạt trễ — Sửa ô trên từng đơn (ckklt_phat_tre_pct_ngay) — hệ thống chỉ ghi số, chưa tính phạt
Màn hình demo (KICH-BAN-DEMO.md kịch bản 2; K1 mục 4): kinhdoanh@ mở đơn SAL-ORD-2026-00027 → mẫu thanh toán Cọc 30% – 70%, số hợp đồng HĐ-26/140/BVD, ô Project = PROJ-0016 (nói: "bấm Submit đơn bán là hệ thống tự mở một hồ sơ gom mọi chi phí của đơn"); ketoan@ mở phiếu thu ACC-PAY-2026-00007 = 74.178.720; K2: chạy "CKKLT Tủ thiếu cho đơn" để cho tồn khả dụng.
Chưa kiểm: nhánh "giám đốc duyệt xuất ngoại lệ" và "trả kinh doanh" của Workflow xuất hàng; hạn mức chỉ kiểm lúc Submit đơn, không kiểm lại lúc xuất hàng; ô Địa chỉ giao chưa làm (K1 mục 6).

## PL-19

8.3 K2: kế hoạch → lệnh → phiếu công đoạn có trạm máy
Nghiệp vụ. Quản đốc lập kế hoạch sản xuất tuần (80% làm sẵn, 20% theo đơn), biết đơn gấp còn thiếu bao nhiêu tủ và trạm còn trống bao nhiêu, sinh lệnh sản xuất; tổ trưởng ghi số lượng từng công đoạn; thủ kho nhập kho thành phẩm. (Nguồn: K2 trien-khai.md mục 1.)
DocType. Production Plan (kế hoạch sản xuất) → Work Order (lệnh sản xuất) → Job Card (phiếu công đoạn: mỗi công đoạn × mỗi lô một phiếu, gắn Workstation); BOM (định mức, nay có batch_size); Operation (công đoạn); Workstation (trạm); Stock Entry (lĩnh vật tư Material Transfer for Manufacture, nhập kho Manufacture); Downtime Entry (giờ dừng máy); Bin (tồn kho).
Đã cấu hình gì (Nguồn: K2 trien-khai.md mục 2; Mã: san_xuat.py, hooks.py):
[Bảng] Thành phần | Tên thật
- Báo cáo (Script Report, code) — "CKKLT Tủ thiếu cho đơn" · "CKKLT Năng lực còn trống theo tuần" (thư mục ckklt/ckklt/report/)
- Báo cáo (Report view lưu) — "CKKLT Việc ngày theo trạm" · "CKKLT Giao ca - việc dở"
- Role — CKKLT Tổ trưởng + user mẫu totruong@; Custom DocPerm cho Job Card (đọc, sửa, nộp), Work Order
- Notification — "CKKLT Kế hoạch sản xuất đã nộp" (→ Sales User, Stock User, Accounts User)
- Property Setter — Work Order.update_consumed_material_cost_in_project mặc định 0 (vật tư không cộng thẳng vào Project, tránh tính hai lần)
- Code — LenhSanXuatMixin trong san_xuat.py (~12 dòng), gắn bằng extend_doctype_class trong hooks.py
- Cấu hình — Operation.create_job_card_based_on_batch_size = 1; lô theo ngày ở BOM Operation.batch_size (6N 18, 4N 10, 3N 7, 6V 4, 1T 3, 2K 11); Workstation.working_hours 391 phút/ca; Manufacturing Settings
Vì sao cần mã nhỏ (K2 L2): ERPNext xếp lịch mỗi Job Card theo thời gian của cả lệnh dù thẻ chỉ làm một lô → lệnh 63 tủ 2K 6 lô bị xếp lùi đến 04/12. Mixin nhân giờ theo tỷ lệ lô rồi trả lại thời gian của lệnh. Sau sửa, tải hàn MIG đo 10.958 phút = số tính tay.
Mức xây. Có sẵn là chính (kế hoạch, lệnh, phiếu công đoạn, nhập kho đều của ERPNext); Cấu hình (Role, Notification, báo cáo lưu); Code (hai báo cáo + mixin).
Số nghiệm thu (Nguồn: K2 trien-khai.md mục 3, 52 mục, 51 khớp, 1 lệch có chủ ý):
- KB-1 đơn gấp 80 tủ: khả dụng 22, thiếu 58; dồn làm sẵn 40 tủ 6N, bớt 4 mẫu 40 tủ → còn thiếu 18; tải hàn MIG tăng 216,9 phút; giờ tăng ca cần 2,47; khả dụng hàn MIG 12 ngày = 13.716 phút.
- KB-2: lô 6N chia 6 thẻ × 18 + 1 thẻ × 2 mỗi công đoạn; nhập kho 19 khi mới xong 18 bị chặn (OperationsNotCompleteError); giá nhập kho 1.487.545 so giá thành BOM 1.487.544.
- Lệch có chủ ý: phôi lĩnh cả ngày thiết kế 1.165,5 kg (22,2 kg/tủ) so máy 1.185,1 kg (22,573 kg/tủ).
- Đơn demo 100 tủ (LUONG-TRON.md bước 15–19, 31–34, 44–47): MFG-PP-2026-00047 sinh 3 lệnh (100 tủ, 100 thân, 600 cánh); 78 Job Card (24 + 36 + 18), mọi thẻ có trạm; lệnh tủ Completed.
Đổi nghiệp vụ thì sửa ở đâu:
[Bảng] Muốn đổi | Sửa ở
- Đổi số tủ mỗi lô (ví dụ 6N từ 18 lên 20) — Desk → BOM (tạo bản mới, Submit) → BOM Operation.batch_size
- Đổi phút công đoạn / chi phí giờ máy — Desk → BOM / Workstation → bảng Workstation Cost, rồi BOM Update Tool (03-anh-xa-doctype.md hàng 1)
- Cho tổ trưởng thêm quyền — Desk → Role Permission Manager (sinh Custom DocPerm) rồi export-fixtures
- Đổi cách tính "năng lực còn trống" (hệ số 0,85, phút cố định/ngày) — ckklt/ckklt/report/ckklt_năng_lực_còn_trống_theo_tuần/*.py hoặc bộ lọc "phút cố định" trên báo cáo
Màn hình demo (K2 trien-khai.md mục 4; LUONG-TRON.md mục 8): quandoc@ mở Production Plan MFG-PP-2026-00047 → 3 Work Order Completed; báo cáo "Năng lực còn trống theo tuần" Hàn MIG, 16–29/11, số tủ thiếu 18 → giờ tăng ca cần 2,47; totruong@ mở một Job Card, bảng Time Logs chỉ có số lượng, không giờ; kho@ thử nhập kho vượt số công đoạn xong → thấy lỗi.
Cần nói trung thực: mô hình "phiếu công đoạn chỉ ghi số lượng, không ghi giờ" (Lập chọn 09/12) nên giá nhập kho dùng chi phí giờ trạm định mức, nhờ thiết lập Company.default_operating_cost_account (K2 L7). Chỉ mẫu 6N chạy chuỗi lĩnh → ghi → nhập kho bằng máy; 4 mẫu còn lại cùng cơ chế nhưng chưa chạy (K2 L10).

## PL-20

K4 mua hàng (báo cáo mục 6.4):
6.4 Mua vật tư thiếu (K4.C2 → C3 → C4) — Lập
(a) Bối cảnh
Hai chuỗi trong kịch bản tháng 11: thép tuần (thứ Hai 02/11 09:30 lập đề nghị mua; 11:00–11:40 lập đơn mua; giám đốc "ok" qua Zalo sau 30 phút; hàng về thứ Sáu 06/11) và thép bổ sung cho Đơn 3 (17/11 15:30 đề nghị; 16:30 đơn; 17:00 duyệt; về 21/11) (Nguồn: K4 thiet-ke.md mục 2).
Vấn đề hiện nay: đơn mua là một tin trong nhóm Zalo "Mua hàng – Kho"; *"tin Zalo trôi, tra lại phải lướt"*, số đơn DH-26/1102-01 gõ tay không nối với dòng Excel hay hóa đơn (K4 thiet-ke.md C3 #4). Ví dụ lệch: hóa đơn 3.956 kg so với đơn ước 3.950 kg, lệch 137.400 đ, phải lướt nhóm tìm đơn (NhuCau.md 3.3).
(b) Quy trình nghiệp vụ hiện tại
[Bảng] # | Ai | Làm gì | Giấy tờ
- C2.1–2 — Thủ kho; kế toán kiểm — Thứ Hai cộng thép đã xuất tuần trước từ sổ xuất. Tuần 44: phôi 6N 2.489 kg + phôi 4N, 3N, 6V, 1T 3.206 kg = 5.695 kg (Giả định G28) — Sổ xuất kho
- C2.3 — Thủ kho — Lập đề nghị mua = đúng lượng đã xuất tuần trước (chính sách tồn); cần về T6 06/11 — Đề nghị mua
- C2.4–5 — Quản đốc; thủ kho + kế toán — Đơn lớn / gấp: quản đốc chỉ báo nhu cầu, không duyệt. Đơn 3: hông 119 · lưng 60 · khay 415 · cánh 355 = 949 cái ≈ 1.316 kg — Kế hoạch tuần → đề nghị mua
- C3.1–2 — Kế toán kiêm mua hàng — Hỏi giá nhà cung cấp qua Zalo, chốt 22.900 đ/kg (Giả định G8: thép cuộn 21.000 + xả băng 600 + cắt 300 + chở 1.000); lập đơn: 5.695 × 22.900 = 130.415.500; VAT 13.041.550; cộng 143.457.050. Đơn 3: 1.316 × 22.900 = 30.136.400; VAT 3.013.640; cộng 33.150.040 — Đơn đặt hàng nhà cung cấp
- C3.3–4, C4.1 — Kế toán; giám đốc — Đưa đơn giám đốc xem, giám đốc trả lời "ok" (người trả tiền nên người duyệt; quản đốc không duyệt); rồi gửi nhà cung cấp qua Zalo và gửi bản đơn vào nhóm "Mua hàng – Kho" — Đơn đặt hàng đã ok
- C4.2 — Giám đốc — Không ok (giá cao, khối lượng lệch quy tắc): nhắn kế toán sửa hoặc hủy. Chưa có ví dụ trong kịch bản — —
(Nguồn: K4 thiet-ke.md mục 2 C2, C3, C4.)
(c) Quy trình trên hệ thống
[Bảng] # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức
- C2.1 — Thủ kho — Mở báo cáo lượng đã xuất tuần trước — Report "Item Wise Consumption" (tiêu hao theo mặt hàng) — Có sẵn — Có sẵn
- C2.2 — Thủ kho — Lập Đề nghị mua — Material Request (đề nghị vật tư) loại Purchase — schedule_date = ngày cần về. Không gắn dự án (Claude quyết 09/12: thép không gắn project, để tránh cộng hai lần vào lãi đơn) — Có sẵn
- C3.1–2 — Kế toán — Tạo → Đơn đặt mua từ đề nghị; chọn nhà cung cấp — Purchase Order (đơn mua) — Đơn giá lấy từ bảng giá "Standard Buying" (22.900); mẫu thuế "CKKLT VAT 10% mua" đặt mặc định; hạn trả lấy từ nhà cung cấp — Có sẵn + dữ liệu
- C3.3 — Máy — Số đơn tự sinh — Purchase Order + Property Setter — Dạng DH-.YY.-.MM.DD.-.##, nối với đề nghị — Thêm trường
- C4.1 — Kế toán — Gửi giám đốc duyệt đơn mua — Workflow "CKKLT Duyệt đơn mua" + Notification — Nháp → Chờ giám đốc duyệt; giám đốc nhận thông báo (thay "ok" qua Zalo) — Cấu hình
- C4.2 — Giám đốc — Duyệt đơn mua (Submit) hoặc Trả lại — Purchase Order — Chỉ giám đốc (Purchase Manager) bấm được — Cấu hình
- C4.3 — Quản trị — Cài một lần — Buying Settings — po_required và pr_required = Yes: hóa đơn mua không Submit được nếu thiếu đơn mua hoặc phiếu nhập — Cấu hình
(Nguồn: K4 thiet-ke.md mục 3 dòng C2–C4; K4 trien-khai.md mục 2 dòng C2–C4, 2.1.)
Số đo thật (K4 trien-khai.md mục 1): kịch bản A, chuỗi MAT-MR-2026-00003 → DH-26-1209-02 → MAT-PRE-2026-00009 → ACC-PINV-2026-00003 → ACC-PAY-2026-00006: đề nghị 5.695 kg, đơn 130.415.500 + VAT = 143.457.050, nhập 5.702 kg, hóa đơn 143.633.380, công nợ về 0 sau trả. Kịch bản B (thép Đơn 3): đề nghị 1.316 kg, đơn 33.150.040, nhập 1.318 kg, hóa đơn 33.200.420. Kế toán không tự duyệt, không tự Submit được (Submit qua REST bị chặn). Hóa đơn không nối đơn bị chặn *"Purchase Order Required"*. 59/59 mục khớp.
Trên đơn demo 100 tủ (KICH-BAN-DEMO.md kịch bản 4; LUONG-TRON.md mục 3 dòng 20–26): đề nghị MAT-MR-2026-00005 có 12 dòng (phụ kiện, bao bì, bột sơn), hệ thống tự tính từ định mức × 100 trừ tồn bằng nút "Get Raw Materials for Purchase" của kế hoạch sản xuất; không có thép vì tồn 13.027 kg ≥ nhu cầu 2.257 kg. Đơn mua DH-26-1210-01 = 34.533.088, qua giám đốc duyệt (kế toán chỉ có nút gửi duyệt); phiếu nhập MAT-PRE-2026-00015; hóa đơn mua ACC-PINV-2026-00011 có ô Project trống (vật tư vào lãi đơn qua giá vốn xuất kho; gắn thêm là cộng hai lần).
Lệch so với thiết kế (K4 trien-khai.md mục 5).
- Thiết kế ghi Workflow "chỉ ẩn nút Submit" là sai: Workflow chỉ kiểm chuyển trạng thái, không chặn PUT docstatus = 1 qua REST. Đã thêm Custom DocPerm tắt submit của kế toán trên đơn mua.
- Số đơn lấy ngày lập thật, không phải ngày lùi trong kịch bản: đơn lập 09/12 mang số DH-26-1209-02, bỏ dấu /.
- Thủ kho không đọc được Account, Cost Center, mẫu thuế nên lập phiếu nhập từ đơn có VAT báo PermissionError; thêm 3 quyền đọc.
- Báo cáo K2 "nhu cầu thép 58 tủ" ra 1.309,2 kg so với 1.316 kg tính tay của kịch bản B (chênh 6,8 kg, 0,5%); kịch bản B làm theo kịch bản (thủ kho lập đề nghị 1.316 kg bằng tay).
- Đơn demo không lặp "thép bổ sung" của kịch bản B vì tồn thép đủ (LUONG-TRON.md mục 6 số 3).
- Quy tắc "đặt đúng lượng xuất tuần trước" không tự động hóa: thủ kho đọc báo cáo rồi lập đề nghị, đúng việc thật đang làm (FIT-GAP.md mục C).
(d) Trước / sau
[Bảng] Trước | Sau
- Đơn mua = tin Zalo, "ok" bằng lời, số đơn gõ tay, khớp 3 giấy bằng mắt — Đề nghị → đơn → duyệt → nhập → hóa đơn là một chuỗi chứng từ nối nhau, có số tự sinh, giám đốc duyệt bằng nút, máy chặn hóa đơn thiếu đơn / phiếu nhập
Nhu cầu đáp ứng: N3 Nhập một lần (yêu cầu con 3.3: đơn mua, yêu cầu xuất có số phiếu, tra lại được, nối với hóa đơn).
(e) Chỗ nối
[Bảng] Hướng | Khối | Dữ liệu
- Nhận — K3 — Tồn, xuất tuần trước; phiếu nhập; kết quả kiểm nghiệm
- Nhận — K2 — Nhu cầu vật tư theo kế hoạch, đơn dự án lớn
- Giao — K3 — Đơn mua (để nhập, đối chiếu số lượng)
- Giao — K7 — Giá mua gần nhất (đã gồm tiền chở thép, Giả định G8)
- Giao — K9 — Hóa đơn mua → xuất Excel MISA
- Giao — K8 — Công nợ phải trả theo nhà cung cấp
(Nguồn: K4 thiet-ke.md mục 0 và mục 4.)

## PL-21

8.5 K5: máy hỏng → báo cáo năng lực giảm
Nghiệp vụ. Máy chấn 30 tấn số 2 hỏng 12/11 lúc 14:10, giao lại 13/11 lúc 11:00. Cần: ghi hỏng, giao việc, ghi chi phí phụ tùng không vốn hóa (khấu hao chỉ ở MISA), và số giờ dừng trừ vào năng lực của trạm (để K2 hứa ngày giao đúng). (Nguồn: K5 trien-khai.md mục 1, 3 B.)
DocType. Asset (máy, 15 máy M01–M15, mỗi máy gắn một Workstation); Asset Maintenance (lịch bảo trì); Asset Maintenance Log (nhật ký); Asset Repair (yêu cầu sửa); Purchase Invoice (hóa đơn phụ tùng); Downtime Entry (giờ dừng máy); Workstation (trạm); ToDo (việc giao).
Đã cấu hình gì (K5 trien-khai.md mục 2, 2.1):
[Bảng] Thành phần | Tên thật
- Custom Field — Asset.ckklt_tram (Link tới Workstation)
- Custom DocPerm — Workstation (Accounts Manager đọc, sửa), Asset Repair (Manufacturing User, Accounts User), Asset (Manufacturing User đọc)
- Báo cáo (Query Report) — CKKLT Sửa chữa theo máy · CKKLT Bảo trì định kỳ theo máy (báo cáo chuẩn "Asset Maintenance" chỉ mở cho System Manager nên không dùng được)
- Dữ liệu (script k5_du_lieu.py) — Location, Item Group "Máy sản xuất", Asset Category (non_depreciable_category = 1: không khấu hao), 9 Item loại máy, 15 Asset, 2 user bảo trì baotri1@, baotri2@, Asset Maintenance Team, 5 Asset Maintenance tuần
- Không thêm — Role, Workflow, Property Setter, Notification, hook
Mức xây. Có sẵn là chính + 1 Custom Field + Custom DocPerm + 2 Query Report. Không có mã Python mới.
Số nghiệm thu: 56/56 (K5 mục 3):
- 15 Asset, tổng nguyên giá 6.543.400.000; 0 máy bật khấu hao; 0 dòng sổ cái do Asset.
- Bảo trì thứ Bảy 07/11: 5 máy, baotri1@ hoàn thành 5 log, hạn kế tiếp 14/11 (= 07/11 + 7), log mới tự sinh.
- Máy hỏng ACC-ASR-2026-00001: máy tự sang "Out of Order"; giờ dừng liền (ô downtime) 20,83 giờ; hóa đơn phụ tùng ACC-PINV-2026-00010 3.200.000 vào repair_cost, capitalize_repair_cost = 0, nguyên giá máy giữ 450.000.000.
- Nối sang K2: Downtime Entry DT-00001 (470 phút) + DT-00002 (210 phút) = 680 phút. Báo cáo năng lực trạm Chấn tuần 46: Khả dụng = 6 ngày × 3 máy × 654 phút = 11.772; Dừng máy 680; khả dụng còn lại 11.092; năng lực giảm = 680 ÷ 11.772 = 5,78%; quy ra tủ 6N ở chấn = 680 ÷ 24 = 28,3 tủ. (Phép chia ghi theo K5 mục 3; thiết kế cũ ghi 15.660 / 4,34% đã tính lại, K5 L3.)
Đổi nghiệp vụ thì sửa ở đâu:
[Bảng] Muốn đổi | Sửa ở
- Thêm lịch bảo trì tuần cho máy khác — Desk → Asset Maintenance (tạo mới) — "Chờ SX8 thật của bảo trì", chưa bịa lịch cho cắt, hàn, phosphat, sơn, lò (K5 mục 6)
- Đổi chu kỳ (tuần → tháng) — Desk → Asset Maintenance → trường chu kỳ (Weekly)
- Ai được tạo / nộp yêu cầu sửa — Desk → Role Permission Manager → Asset Repair
- Đổi cách trừ giờ dừng vào năng lực — báo cáo K2 "Năng lực còn trống theo tuần" (cột "Dừng máy" đọc Downtime Entry)
Hai điều cần nói thẳng: (1) hệ thống hiện nhập giờ dừng ở hai nơi (Asset Repair.downtime và Downtime Entry); hook tự sinh Downtime Entry khi nộp yêu cầu sửa được "đề xuất hoãn" (K5 mục 6, Đ5); (2) vì baotri1@ không có quyền đọc Purchase Invoice, kế toán (không phải thợ bảo trì) chọn hóa đơn vào yêu cầu sửa (K5 L2).
Màn hình demo (K5 mục 4): quandoc@ mở Asset Repair ACC-ASR-2026-00001 → Downtime 20.83 Hrs, hóa đơn 3.200.000, Completed; báo cáo "CKKLT Năng lực còn trống theo tuần", Chấn CNC, 09–15/11/2026 → Khả dụng 11.772, Dừng máy 680.

## PL-22

8.4 K6: Frappe HR là app riêng, kiểm trần tăng ca, tăng ca vào lãi đơn
Nghiệp vụ. Tăng ca có trần pháp lý của xưởng: 4 giờ/ngày, 40 giờ/tháng, 200 giờ/năm. Hành chính lập phiếu, giám đốc duyệt, máy chấm công cho giờ thực, giờ tăng ca của đơn phải vào chi phí đơn một lần, không tính hai lần. (Nguồn: K6 trien-khai.md mục 1.)
DocType. Của app hrms (Frappe HR, cài như một app riêng, cùng site): Employee (nhân viên), Shift Type (loại ca), Employee Checkin (lượt quét), Attendance (bản chấm công), Shift Assignment (phiếu tăng ca), Overtime Type, Overtime Slip, Leave Application (đơn nghỉ), Payroll Entry (kỳ lương), Salary Slip (phiếu lương). Của ERPNext: Timesheet (bảng chấm giờ), Activity Type, Project.
Vì sao là app riêng. Ở v16, "nhân sự – lương là app riêng hrms, không thuộc ERPNext" (Nguồn: báo cáo 3 sơ đồ mục 3.1). Cài hrms tag v16.49.0; bản 16.52.0 theo thiết kế đòi frappe >= 16.50.0 còn site là 16.35.0 (K6 L1). Máy mới phải cài theo thứ tự erpnext → hrms → ckklt vì fixture trên DocType của hrms chỉ nhập được khi hrms đã có (K6 chỗ còn nghi 10).
Đã cấu hình gì (Nguồn: K6 trien-khai.md mục 2, 2.1; Mã: fixtures/server_script.json, tang_ca.py):
[Bảng] Thành phần | Tên thật | Làm gì
- Server Script (mã chạy ở máy chủ, cấu hình trên giao diện, nằm trong fixtures) — CKKLT Trần tăng ca (Shift Assignment, Before Save) · CKKLT Tăng ca vào đơn (Attendance, After Submit) · CKKLT Đếm ngày có mặt (Salary Slip, Before Validate) — Chặn quá trần · tạo Timesheet vào Project · đếm ngày công cho lương
- Workflow — CKKLT Duyệt tăng ca (nháp → chờ giám đốc → đã duyệt; Duyệt và Trả lại do HR Manager) — hanhchinh@ thử Duyệt bị chặn
- Custom Field — Shift Assignment.ckklt_gio_tang_ca_du_kien, ckklt_project, Employee.ckklt_tang_ca_dau_nam (giờ cộng dồn 01/01), Salary Slip.ckklt_ngay_co_mat, Salary Slip.ckklt_da_xuat_misa
- Báo cáo — Query Report CKKLT Tăng ca lũy kế (giờ tháng, còn tháng, cộng dồn năm, còn năm, cảnh báo)
- Notification — CKKLT Hợp đồng sắp hết hạn (30 ngày), CKKLT Sắp đến ngày nghỉ việc (7 ngày)
- Mã Python — apps/ckklt/ckklt/tang_ca.py hàm dat_gio_chuan (móc vào Overtime Slip.validate): giờ chuẩn mỗi dòng = 8 — khớp bảng lương xưởng chia 8 giờ
- Dữ liệu (script, không fixtures) — Shift Type Ca 1 / Ca 2 / "Ca 1 tăng ca", Overtime Type "Tăng ca ngày thường" (trần 4 giờ/ngày, hệ số 1,5), Salary Component ×4, Salary Structure "CKKLT Lương theo công", 11 Employee
Điều kiện chạy (K6 chỗ còn nghi 9): Server Script chỉ chạy khi bật server_script_enabled trong common_site_config.json; máy mới thiếu thì "trần tăng ca và H3 im lặng không chạy" (dev/container/02-tao-site.sh đã thêm dòng này).
Mức xây. Có sẵn (Frappe HR) + Thêm trường + Cấu hình (Server Script, Workflow, báo cáo) + một hàm Code nhỏ.
Số nghiệm thu: 76/76 (K6 trien-khai.md mục 3):
- Thử vượt ngày: 5 giờ → bị chặn "vượt trần 4 giờ/ngày". Thử vượt năm: NV-014 cộng dồn 198 (minh họa) + 4 = 202 → chặn, báo "còn được thêm 2 giờ". Thử vượt tháng: 9 dòng × 4 giờ = 36, dòng 10 → 40 lưu được, dòng 11 → 44 bị chặn.
- Giờ thực từ máy chấm công (file 07:30 → 20:30 của 10 người): giờ làm 13, giờ chuẩn 9, giờ tăng ca thực 4,0 cả 10 người.
- Tăng ca vào đơn một đường: mỗi người một Timesheet 4 giờ × 76.000 = 304.000; 10 người 3.040.000 = chi phí của hồ sơ đơn; phiếu không ghi đơn thì Attendance có giờ tăng ca nhưng không sinh Timesheet.
- Bảng lương tháng 11: thực lĩnh NV-014 10.475.192; NV-022 10.293.400; NV-031 8.986.153,45 (máy giữ số lẻ, dung sai 1 đ).
- Trong luồng trọn đơn demo: 10 Shift Assignment HR-SHA-26-12-00102…00111 → 20 lượt quét → 10 Attendance → 10 Timesheet TS-2026-00023…00032 → PROJ-0016; chi phí 40 giờ × 76.000 = 3.040.000 (LUONG-TRON.md bước 37–42).
Đổi nghiệp vụ thì sửa ở đâu:
[Bảng] Muốn đổi | Sửa ở
- Trần ngày 4 giờ — Desk → Overtime Type "Tăng ca ngày thường" (và hằng số trong Server Script CKKLT Trần tăng ca) [suy luận: số 4 cũng nằm trong script, cần mở script xem]
- Trần tháng 40 giờ / năm 200 giờ — Desk → Server Script → CKKLT Trần tăng ca
- Đơn giá giờ tăng ca vào đơn — Desk → Activity Type "Tăng ca đơn hàng" (76.000, Giả định K8)
- Ai được duyệt tăng ca — Desk → Workflow "CKKLT Duyệt tăng ca"
- Giờ chuẩn 8 giờ — tang_ca.py (hằng GIO_CHUAN_NGAY)
Màn hình demo (K6 mục 4): hanhchinh@ lập phiếu tăng ca giờ 5 → hộp báo đỏ "vượt trần 4 giờ/ngày"; giamdoc@ thấy nút Duyệt tăng ca / Trả lại phiếu tăng ca (hành chính không thấy nút Duyệt); báo cáo "CKKLT Tăng ca lũy kế" đến 30/11/2026; Project PROJ-0016 chi phí 3.040.000.
8.4b K6.C7–C8: bảng công tháng → bảng lương → phiếu lương, nối sang K9.C3
Nghiệp vụ. Cuối tháng hành chính tổng hợp ngày công từ chấm công + phép + tăng ca (C7), quản đốc xác nhận ngày quên quét, giám đốc duyệt; kế toán tính lương từng người, giám đốc kiểm tổng bảng lương rồi ký, phiếu lương gửi từng người, số liệu sang MISA (C8). Bảo hiểm: chỉ khấu trừ trên bảng lương; khai báo, nộp bảo hiểm nằm ngoài phạm vi. (Nguồn: K6-nhan-su/thiet-ke.md mục 2, C7, C8.) Quy tắc tính (K6 thiết kế C8 bước 1): lương theo công = lương tháng ÷ 26 × số ngày công; ăn ca 25.000 đ × số ngày làm; bảo hiểm người lao động 10,5%.
DocType (của hrms, trừ khi nói khác): Attendance (công ngày; "chốt công" = đã Submit), Leave Application (đơn nghỉ), Payroll Entry (bảng lương kỳ), Overtime Slip (phiếu tăng ca của kỳ), Additional Salary (khoản lương cộng thêm), Salary Slip (phiếu lương), Salary Structure / Salary Structure Assignment (cấu trúc lương và mức lương từng người), Salary Component (thành phần: Lương công, Ăn ca, Tiền tăng ca, Bảo hiểm NLĐ), Payroll Settings; báo cáo có sẵn Monthly Attendance Sheet (bảng công tháng) và Salary Register (sổ lương).
Đã cấu hình gì (K6 trien-khai.md mục 2, 2.1):
[Bảng] Thành phần | Tên thật
- Công thức lương — Salary Structure "CKKLT Lương theo công": Lương công = round(base / 26 * payment_days); Ăn ca = 25000 * ckklt_ngay_co_mat; Bảo hiểm = round(base * 0.105); lương không theo Timesheet (salary_slip_based_on_timesheet = 0) để tăng ca không tính hai lần
- Custom Field + Server Script — Salary Slip.ckklt_ngay_co_mat, Server Script CKKLT Đếm ngày có mặt (đếm Attendance Present của người trong kỳ)
- Payroll Settings — lương theo chấm công, không tính ngày nghỉ vào ngày làm, bật tạo phiếu tăng ca khi chạy lương
- Quyền — Custom DocPerm cho Accounts Manager trên Payroll Entry, Overtime Slip, Salary Slip, Additional Salary (đọc, sửa, tạo, Submit…); đọc Employee, Attendance, Salary Structure, Salary Structure Assignment; HR Manager sửa, Submit Salary Slip
- Mã nhỏ — apps/ckklt/ckklt/tang_ca.py đặt giờ chuẩn mỗi dòng phiếu tăng ca = 8
- Kế toán — Account "Payroll Payable - CKKLT" đổi loại Payable chỉ để Payroll Entry cho Submit; sổ sách thật ở MISA (K6 L8)
- Dữ liệu (script, không fixtures) — 11 Employee; 3 Salary Structure Assignment (NV-014 11.500.000; NV-022 10.920.000; NV-031 9.500.000)
Mức xây. Có sẵn (toàn bộ hrms: chấm công, phép, bảng lương, phiếu lương, báo cáo) + Cấu hình (công thức lương, quyền, 1 Server Script) + một hàm Code nhỏ.
Quy trình trên hệ thống (K6 thiết kế C8 bước 4): kế toán tạo Payroll Entry kỳ 01–30/11 → bước Tạo phiếu tăng ca → Submit → Tạo phiếu lương hàng loạt; giám đốc kiểm tổng bằng Salary Register rồi Submit phiếu lương; Email / In từng phiếu.
Số nghiệm thu — kịch bản B bảng công → lương tháng 11 (K6 trien-khai.md mục 3 B, tổng K6 76/76):
- Công tháng 11 (Present · nghỉ phép · giờ tăng ca): NV-014 (25, 0, 0) · NV-022 (25, 0, 4) · NV-031 (23, 2, 4). NV-031 quên quét 03/11: máy gộp thành Absent → hành chính hủy (docstatus 2, không xóa) rồi tạo Attendance Present có ghi chú ai xác nhận. Monthly Attendance Sheet (Present) 25 · 25 · 23.
- Bảng lương: Payroll Entry HR-PRUN-2026-00001 → phiếu tăng ca HR-OT-SLIP-00001/2 (chỉ NV-022, NV-031, không NV-014) → 3 phiếu lương Sal Slip/NV-014/00001, …/NV-022/00001, …/NV-031/00001.
- Khớp tính tay (từng thành phần, dung sai 1 đ): lương công 11.057.692 · 10.500.000 · 9.134.615; tiền tăng ca 0 · 315.000 · 274.038 (máy ra 274.038,45); ăn ca 625.000 · 625.000 · 575.000; bảo hiểm 1.207.500 · 1.146.600 · 997.500; thực lĩnh 10.475.192 · 10.293.400 · 8.986.153 (máy 8.986.153,45); cộng 3 người 29.754.745 (máy 29.754.745,45).
- Kiểm lại một con số bằng phép tính đơn giản: NV-022 = 10.500.000 + 315.000 + 625.000 − 1.146.600 = 10.293.400 (đúng số trên).
- giamdoc@ kiểm bằng Salary Register: 3 dòng, tổng thực lĩnh 29.754.745,45, rồi Submit 3 phiếu; kinhdoanh@ đọc phiếu lương bị chặn.
Chỗ nối sang K9.C3 (phần của Kim): báo cáo "CKKLT Xuất Excel cho MISA - Bảng lương" (K9 trien-khai.md mục 2 C3, mục 3.1). Query Report trên Salary Slip, Accounts Manager mở; bộ lọc Từ ngày, Đến ngày, "Phiếu lương đã xuất"; 9 cột: ngày hạch toán (= ngày cuối kỳ), số phiếu, mã nhân viên, họ tên, bộ phận, lương gộp, khấu trừ, thực lĩnh, diễn giải "Lương tháng M/YYYY - tên". Chống xuất trùng bằng Salary Slip.ckklt_da_xuat_misa (ô Date sửa được sau Submit, nằm ở fixtures K9/K6). Nối hai khối: K9 đọc đúng 3 phiếu K6 đã Submit: Σ lương gộp 33.106.345,45; Σ khấu trừ 3.351.600; Σ thực lĩnh 29.754.745,45 (đọc độc lập từ từng phiếu, 13/13 mục khớp; k9_nghiem_thu_c3.py). Kiểm phép cộng: 33.106.345,45 − 3.351.600 = 29.754.745,45. File mẫu: docs/3-module/K9-dong-bo-misa/mau/bang-luong-thang-11.xlsx. kinhdoanh@ và hanhchinh@ (HR User) mở báo cáo bị chặn.
Hai điều cần nói thẳng: (1) tài liệu K9 ghi MISA nhận bảng lương qua "Chứng từ NVK" là Giả định G-K9-2; file xuất không có cột tài khoản Nợ/Có, kế toán chọn khi lập chứng từ; (2) trong luồng trọn đơn demo, tăng ca tháng 12 đã vào Attendance và Timesheet nhưng bảng lương tháng 12 chưa chạy, nên Excel bảng lương chưa có dòng của đơn demo (LUONG-TRON.md mục 6, chỗ 4). Tiền tăng ca của lãi đơn lấy từ Timesheet (76.000 đ/giờ), không từ phiếu lương.
Đổi nghiệp vụ thì sửa ở đâu:
[Bảng] Muốn đổi | Sửa ở
- Mức lương một người — Desk → Salary Structure Assignment (tạo bản mới, giám đốc Submit)
- Công thức lương công, ăn ca 25.000, bảo hiểm 10,5% — Desk → Salary Structure "CKKLT Lương theo công" / Salary Component
- Ngày công đếm cho ăn ca — Desk → Server Script CKKLT Đếm ngày có mặt
- Giờ chuẩn 8 giờ khi tính tiền tăng ca — apps/ckklt/ckklt/tang_ca.py (GIO_CHUAN_NGAY)
- Thêm / đổi cột Excel cho MISA — Desk → Report "CKKLT Xuất Excel cho MISA - Bảng lương" → Edit (SQL) → export-fixtures
- Làm tròn đồng tiền tăng ca — Chưa chốt (K6 L9): máy giữ 2 số lẻ, xuất MISA đúng số máy ra
Màn hình demo (K6 mục 4; K9 mục 4): hanhchinh@ mở Monthly Attendance Sheet tháng 11/2026 (NV-014 25; NV-022 25; NV-031 23 + 2 nghỉ phép); ketoan@ mở Payroll Entry HR-PRUN-2026-00001 rồi Salary Slip NV-022 → lương công 10.500.000, tiền tăng ca 315.000, ăn ca 625.000, bảo hiểm 1.146.600, thực lĩnh 10.293.400; giamdoc@ mở Salary Register 01–30/11/2026 (3 dòng, 29.754.745,45); ketoan@ mở "CKKLT Xuất Excel cho MISA - Bảng lương", Menu → Export → Excel.
Chưa kiểm: các nút trên form (Tạo phiếu tăng ca, Tạo phiếu lương); lương chỉ có 3 người (8 người còn lại chưa có cấu trúc lương vì không có nguồn); hủy công không tự hủy Timesheet (K6 chỗ còn nghi 8).

## PL-23

8.7 K8: ba Workspace theo nhịp họp, mỗi vai trò thấy bộ báo cáo khác
Nghiệp vụ. Giám đốc, kế toán, quản đốc họp theo nhịp tuần – tháng – quý; mỗi cuộc họp cần đúng bộ số và đúng quyền xem. K8 chỉ đọc: không thêm trường, không ghi chứng từ. (Nguồn: K8 trien-khai.md đầu file.)
DocType / thành phần của Frappe. Workspace (khu làm việc — trang gom đường dẫn báo cáo), Number Card (thẻ số), Dashboard, Dashboard Chart, Report (loại Custom Report: báo cáo có sẵn của ERPNext lưu lại với bộ lọc sẵn).
Đã cấu hình gì (K8 mục 2, 2.1):
[Bảng] Workspace | Gồm | Ai thấy (đo thật)
- CKKLT Họp tuần — 7 liên kết: công nợ khách theo tuổi nợ + tóm tắt, công nợ NCC theo tuổi nợ + tóm tắt, số dư công nợ khách / NCC theo kỳ, sổ thanh toán (payment_ledger) — Accounts User / Manager / giám đốc; kinh doanh, quản đốc, thủ kho không thấy
- CKKLT Họp tháng — 5 thẻ số (khách còn nợ, nợ nhà cung cấp, tiền thu trong tháng, tiền chi trong tháng, giá trị hàng tồn) + 5 liên kết (Tiền mặt thu chi theo kỳ, tồn kho…) + Dashboard "CKKLT Tháng" — Kế toán, giám đốc; thủ kho không thấy
- CKKLT Tổng kết quý — 5 thẻ (doanh thu bán trong quý, số đơn bán trong quý, lệnh sản xuất đang chạy, yêu cầu bảo hành đang mở, chi phí sửa máy trong quý) + 24 liên kết gom báo cáo K1–K7 và K8 — Giám đốc thấy đủ 24; quản đốc thấy 14 (đúng báo cáo của vai quản đốc); thêm mua hàng, kinh doanh trưởng
Tổng cấu hình (K8 mục 2.1): 12 báo cáo (10 Custom Report, 1 Query Report CKKLT NCC giao trễ, 1 Report Builder CKKLT Bảo hành) · 10 Number Card · 2 Dashboard Chart · 2 Dashboard · 3 Workspace · 1 dòng Custom DocPerm (Warranty Claim cho Sales Manager).
Cùng một nguồn số. Thẻ số không có số riêng: mỗi thẻ đọc tổng từ chứng từ (thẻ doanh thu quý đọc Sales Invoice, không phải Sales Order), và được nghiệm thu bằng một phép cộng độc lập từ GL Entry, hóa đơn, phiếu thu… (K8 mục 1; LUONG-TRON.md bước 70–80).
Mức xây. Cấu hình (không viết mã Python) + 1 Query Report SQL.
Số nghiệm thu: 65/65 (K8 mục 3). Ví dụ họp tuần 23/11: Đại lý E còn nợ 92.163.456 (= 42.710.976 + 49.452.480, cộng tay hai hóa đơn); Trường THPT B 154.539.000; Bệnh viện D −59.342.976 (cọc chưa trừ vào hóa đơn); tổng phải trả 36.400.420. Họp tháng (09/12): khách còn nợ 230.630.400 · nợ NCC 51.900.420 · thu tháng 401.801.400 · giá trị tồn 1.512.781.414. Trong luồng trọn đơn demo (10/12): số đơn bán trong quý 15; doanh thu quý 913.880.160 gồm hóa đơn của đơn demo; lệnh sản xuất đang chạy 16 (3 lệnh của đơn demo đã Completed nên không tính); công nợ Bệnh viện D 138.466.944 (nợ 70% của Đơn 3 cũ) — hóa đơn của đơn demo đã thu đủ nên không góp nợ (LUONG-TRON.md bước 70–80).
(Hai lần chạy cho hai số quý khác nhau — 14 đơn / 689.096.160 ngày 09/12 và 15 đơn / 913.880.160 ngày 10/12 — vì giữa hai ngày đã thêm đơn demo; mốc "quý này" tính theo ngày xem, K8 chỗ còn nghi 8.)
Đổi nghiệp vụ thì sửa ở đâu:
[Bảng] Muốn đổi | Sửa ở
- Thêm một báo cáo vào cuộc họp tuần — Desk → Workspace "CKKLT Họp tuần" → Edit → thêm Link
- Ai thấy Workspace nào — Desk → Workspace → mục vai trò (Roles); thẻ số/Dashboard còn tuân theo quyền đọc DocType của từng người (K8 chỗ còn nghi 7)
- Đổi mốc tuổi nợ (30-60-90-120) — Desk → báo cáo lưu sẵn "CKKLT Công nợ khách theo tuổi nợ" → bộ lọc lưu
- Thêm thẻ số mới — Desk → Number Card → chọn DocType + hàm (Count / Sum) + bộ lọc
Hạn chế đã thừa nhận (K8 mục 1 chỗ còn nghi): báo cáo dòng tiền có sẵn cash_flow cho số sai nghĩa (−166.125.084 trong khi tiền mặt thật −18.059.404) nên thay bằng sổ cái lọc tài khoản tiền mặt; tiền mặt cuối tháng ra âm vì chưa nhập số dư đầu kỳ từ MISA (việc của kế toán, chưa làm). Lương, bảo hiểm chưa trả, nhân sự, VAT quý giữ "Trình bày", không dựng. Workspace phải để trống module vì gắn module "CKKLT" thì mọi user mẫu bị 403 (K8 L7).
Màn hình demo (K8 mục 4; LUONG-TRON.md mục 8): ketoan@ mở "CKKLT Họp tuần" (7 ô liên kết) → "Khách nợ theo tuổi nợ", Report Date = 23/11/2026; giamdoc@ mở "CKKLT Tổng kết quý" → 5 thẻ số + 24 liên kết; kinhdoanh@ mở thanh bên: không có "Họp tuần", "Họp tháng", mở thử báo cáo công nợ bị báo không có quyền.

## PL-24

8.6 K9: xuất Excel đúng mẫu MISA, chống xuất trùng
Nghiệp vụ. Giữ MISA làm sổ sách, thuế, hóa đơn điện tử (pháp lý). ERPNext phải xuất ra Excel để kế toán nhập vào MISA không gõ lại, và không xuất trùng (MISA nhập chứng từ chỉ ở dạng "Thêm mới", chưa hỗ trợ cập nhật / ghi đè nên chống trùng phải làm ở phía ERPNext). (Nguồn: K9 trien-khai.md mục 6.1: "MISA không chặn nhập trùng (chỉ 'Thêm mới')".)
DocType. Sales Invoice (hóa đơn bán), Stock Entry (xuất vật tư), Purchase Invoice (hóa đơn mua), Salary Slip (phiếu lương), Item, Customer, Supplier (mã MISA); báo cáo (Query Report).
Đã cấu hình gì (K9 trien-khai.md mục 2, 2.1, 6.3):
[Bảng] Thành phần | Tên thật
- Query Report (4) — CKKLT Xuất vật tư tháng cho MISA · CKKLT Xuất Excel cho MISA - Hóa đơn bán · CKKLT Xuất Excel cho MISA - Hóa đơn mua · CKKLT Xuất Excel cho MISA - Bảng lương
- Custom Field chống trùng — Stock Entry.ckklt_da_xuat_misa, Purchase Invoice.ckklt_da_xuat_misa, Salary Slip.ckklt_da_xuat_misa (kiểu Date, sửa được sau Submit); Sales Invoice.ckklt_so_hoa_don_misa, ckklt_ngay_hoa_don_misa
- Custom Field mã MISA — Item.ckklt_ma_misa (dùng lại), Customer.ckklt_ma_misa, Supplier.ckklt_ma_misa
- Custom DocPerm — bật quyền xuất (export) trên Sales Invoice, Purchase Invoice, Stock Entry cho Accounts User / Manager; thêm write, submit cho Accounts User trên Stock Entry để điền ô sau Submit
- Mã Python — không có; mọi logic là SQL trong báo cáo
Chống xuất trùng hoạt động thế nào. Báo cáo mặc định chỉ liệt kê chứng từ có ô "đã xuất" trống. Kế toán xuất Excel, nhập vào MISA, rồi điền ngày vào ô → lần mở báo cáo sau chứng từ đó biến mất khỏi danh sách; chọn "Gồm cả …đã xuất" thì hiện lại. Với hóa đơn bán thì ô là số + ngày hóa đơn MISA. (K9 mục 1.)
Mức xây. Thêm trường + Cấu hình (Custom DocPerm) + Code (SQL của báo cáo).
Số nghiệm thu (đo thật):
- Đơn demo PROJ-0016 trong luồng trọn (LUONG-TRON.md bước 81–96, 16/16): hóa đơn bán ACC-SINV-2026-00008 ra 2 dòng (tủ + phụ phí), Σ thành tiền 224.784.000 = net_total, Σ thuế GTGT 22.478.400; sau khi điền số hóa đơn MISA báo cáo hết dòng; xuất vật tư 14 dòng nguyên vật liệu Σ 105.555.370 (≈ 100 tủ × vật tư 1.055.554 = 105.555.400, lệch 30 đ), không có thân/cánh; hóa đơn mua 13 dòng Σ 40.533.088, cước xe thuê xếp "Không qua kho".
- Nghiệm thu từng khối: k9_nghiem_thu.py 46/46 buổi sáng 10/12, 58/58 sau khi sửa khớp mẫu MISA chiều 10/12; k9_nghiem_thu_c3.py (bảng lương) 13/13; luong_tron.py k9 16/16 (K9 mục 3, 6.3).
- Một lỗi thật bắt được nhờ so với số độc lập: báo cáo xuất vật tư đã đếm hai lần thép vì phiếu lĩnh lệnh tủ chứa cả thân, cánh (bán thành phẩm): ra 216.907.598 đ thay vì 105.555.370 đ. Sửa một điều kiện SQL (bỏ nhóm "Bán thành phẩm") (LUONG-TRON.md mục 5 dòng 1; K9 L5).
Cần nói đúng về MISA (K9 mục 6, tra nguồn 10/12): theo trang trợ giúp MISA SME 2026 có nhập chứng từ từ Excel, gồm "Hóa đơn bán hàng", "Mua hàng qua kho", "Mua hàng không qua kho", "Xuất kho", "Chứng từ NVK"; bảng lương không có mẫu riêng nên đi qua "Chứng từ NVK" (Giả định G-K9-2). Chưa thử nhập vào MISA thật, chưa có tệp mẫu thật; tên cột là Giả định G-K9-1; mã MISA trong dữ liệu là mã thử (MS-…, KH-…, NCC-…, Giả định G-K9-3).
Đổi nghiệp vụ thì sửa ở đâu:
[Bảng] Muốn đổi | Sửa ở
- Đổi tên / thứ tự cột Excel cho khớp MISA thật — Desk → Report → mở báo cáo → Edit (SQL) → export-fixtures (03-anh-xa-doctype.md hàng 18)
- Ghi mã MISA thật — Trường Mã MISA trên Item / Customer / Supplier
- Mua hàng qua kho / không qua kho — Bộ lọc "Hình thức mua" của báo cáo hóa đơn mua (mỗi file một loại)
Màn hình demo (LUONG-TRON.md mục 8, 14–16): ketoan@ mở "CKKLT Xuất Excel cho MISA - Hóa đơn bán", kỳ 07–10/12, rồi Menu → Export → Excel → 2 dòng; điền số hóa đơn MISA → báo cáo hết dòng. File mẫu: docs/3-module/K9-dong-bo-misa/mau/luong-tron-hoa-don-ban.xlsx.

## PL-25

7.3 Bốn loại dữ liệu → DocType thật đang dùng
Slide 7 chia dữ liệu thành 4 loại: danh mục · kế hoạch · chứng từ · số tự tính (Nguồn: MoTa_Slide_NotebookLM.md slide 7). Việc xếp từng DocType vào loại là cách đọc của tôi [suy luận]; tên DocType đều có trong tài liệu dự án (đã đối chiếu 03-anh-xa-doctype.md, LUONG-TRON.md, các trien-khai.md).
[Bảng] Loại | Ý nghĩa | DocType đang dùng (nghĩa tiếng Việt) | Ví dụ ở xưởng
- Danh mục (dữ liệu nền, ít đổi, nhiều nơi dùng lại) — "Từ điển" của doanh nghiệp: có gì, của ai — Item (vật tư / sản phẩm) · BOM (định mức vật tư — Bill of Materials) · Customer (khách) · Supplier (nhà cung cấp) · Workstation (trạm / máy làm việc) · Operation (công đoạn) · Warehouse (kho) · Item Price (giá niêm yết) · Employee (nhân viên) · Asset (tài sản / máy) — 7 mẫu tủ; BOM 3 cấp: tủ 6N = THAN-01 × 1 + CANH-01 × 6 + phụ kiện; 10 trạm
- Kế hoạch (cái *dự định* làm, chưa phải sự thật đã xảy ra) — Kế hoạch sản xuất, lệnh, lịch bảo trì — Production Plan (kế hoạch sản xuất) · Work Order (lệnh sản xuất) · Asset Maintenance (lịch bảo trì máy) — Kế hoạch MFG-PP-2026-00047 sinh 3 lệnh
- Chứng từ (giấy tờ ghi nhận việc đã xảy ra, có Submit, khóa sửa) — Mỗi bước nghiệp vụ một giấy — Quotation (báo giá) · Sales Order (đơn bán) · Material Request (đề nghị mua) · Purchase Order (đơn mua) · Purchase Receipt (phiếu nhập kho) · Purchase Invoice (hóa đơn mua) · Stock Entry (phiếu kho nội bộ) · Delivery Note (phiếu giao) · Sales Invoice (hóa đơn bán) · Payment Entry (phiếu thu / chi tiền) · Job Card (phiếu công đoạn) · Shift Assignment (phiếu tăng ca) · Attendance (bản chấm công) · Timesheet (bảng chấm giờ) · Asset Repair (yêu cầu sửa máy) — Báo giá SAL-QTN-2026-00011, đơn SAL-ORD-2026-00027
- Số tự tính (không ai gõ, máy ra từ chứng từ) — Tồn kho, công nợ, lãi, giá thành — Bin (tồn kho từng mặt hàng ở từng kho) và sổ kho · GL Entry (sổ cái, nguồn của công nợ) · Project (hồ sơ lãi đơn, tổng chi phí) · các ô chỉ-đọc: Item.ckklt_gia_thanh_day_du, Quotation.ckklt_lai_du_kien, BOM.total_cost · báo cáo Lãi đơn, công nợ theo tuổi nợ — Tồn, công nợ, PROJ-0016
Chứng cứ cho từng ô "số tự tính" (Nguồn):
- Bin: báo cáo K2 "Tủ thiếu cho đơn" "đọc Bin"; K8 thẻ số "giá trị tồn 1.512.781.414 (Σ Bin)" (K2 trien-khai.md mục 1; K8 trien-khai.md mục 1, đo 09/12).
- Công nợ: K8 "số còn nợ từng khách = Σ(nợ − có) tài khoản phải thu trong GL Entry" (K8 trien-khai.md mục 1).
- Project: tự mở khi Submit đơn; Project.gross_margin, total_purchase_cost, total_costing_amount có sẵn (03-anh-xa-doctype.md hàng 11–16; LUONG-TRON.md bước 28, 42).
- BOM.total_cost 6N = 1.487.544 đ (vật tư 1.055.554 + chuyển đổi 431.991) (BAO-CAO 04/12).
Số bản ghi (chỉ những số có nguồn, kèm ngày):
[Bảng] Số | Nguồn
- 22 Item · 10 Workstation · 11 Operation · 3 BOM · 7 Item Price · 3 Customer · 4 Supplier · 10 Warehouse (khi nạp dữ liệu nền 04/12; về sau tăng lên khi các khối thêm) — BAO-CAO-MoiTruong-DuLieuNen-04-12.md
- 24 BOM đã gửi (09/12) — K7 trien-khai.md L13
- 15 Asset (máy M01–M15) — K5 trien-khai.md mục 1
- 11 Employee — K6 trien-khai.md mục 5 (chỗ còn nghi 5)
- 3 Work Order + 78 Job Card của đơn demo (24 + 36 + 18) — LUONG-TRON.md mục 2
Điều cần lưu ý: ranh giới giữa "kế hoạch" và "chứng từ" mờ (ví dụ Work Order vừa là kế hoạch vừa là lệnh đã Submit). Slide nên nói theo cách dễ hiểu: *danh mục = từ điển; kế hoạch = dự định; chứng từ = giấy đã xảy ra; số tự tính = kết quả cộng từ chứng từ.* [suy luận]

## PL-26

7.5 Đưa dữ liệu doanh nghiệp lên ERPNext
Có ba lớp, mỗi lớp một cách đưa lên:
[Bảng] Lớp | Là gì | Cách đưa lên | Nguồn
- Dữ liệu nền (danh mục: vật tư, 7 mẫu tủ, BOM, trạm, giá, khách, nhà cung cấp) — Bản ghi thường — Script Python gọi REST API: scripts/1_ERPNext/nap_du_lieu.py đọc số liệu từ scripts/1_ERPNext/du_lieu_xuong.py; chạy lại được nhiều lần ("cái gì đã có thì bỏ qua") — Mã: nap_du_lieu.py đầu file; BAO-CAO-MoiTruong-DuLieuNen-04-12.md mục "Các bước" 4
- Cấu hình (Custom Field, Workflow, Notification, Report, quyền…) — Cấu hình làm trên giao diện — fixtures: file xuất cấu hình (.json) nằm trong app ckklt, mang sang máy khác — Mã: apps/ckklt/ckklt/hooks.py (biến fixtures)
- Môi trường (bench, site, các app) — Cài đặt — Script dev/setup.ps1 dựng lại máy mới — dev/README.md
Dữ liệu nền. Luồng nạp (Nguồn: BAO-CAO 04/12 mục "Các bước" 4): đơn vị tính → nhóm vật tư → 5 kho → vật tư (13 vật tư, 2 bán thành phẩm, 7 mẫu tủ) → lịch nghỉ → thành phần chi phí → 10 trạm (kèm chi phí giờ) → 10 công đoạn → BOM CANH-01, THAN-01, LOCKER-6N → nhóm khách, khách, nhà cung cấp mẫu → bảng giá "Niêm yết" + 7 giá. Kết quả đo qua REST ngày 04/12: 22 Item, 10 Workstation, 11 Operation, 3 BOM, 7 Item Price, 3 Customer, 4 Supplier, 10 Warehouse. Giá thành 6N ra 1.487.544 đ (vật tư 1.055.554 + chuyển đổi 431.991), lệch so với 1.939.284 trong tài liệu mô hình vì hai phụ phí (≈ 248.357 và ≈ 203.629 đ/tủ) cố ý không vào BOM mà cộng khi tính lãi (BAO-CAO 04/12 mục "Lệch giá thành 6N"; hai số này là Giả định D4, D5, không phải số đo).
> Chỗ khác với yêu cầu đầu bài: đề bài nói dữ liệu nền nạp "từ CSV TaiLieu_MRP_Locker\07_MasterData". Tôi kiểm thấy thư mục 07_MasterData đang trống (0 tệp) và docs/1-ho-so-doanh-nghiep/MucLuc_TaiLieu_ChungTu.md dòng 22 cũng ghi "còn trống". Script nạp đọc số liệu từ tệp Python du_lieu_xuong.py, không đọc CSV. Báo cáo này viết theo thực tế đo được. (Mã: scripts/1_ERPNext/nap_du_lieu.py dòng 11 import du_lieu_xuong as d; kiểm bằng lệnh đếm tệp thư mục.)
> Nguồn gốc số liệu trong du_lieu_xuong.py được ghi ở docs/tham-khao/NguonDuLieu_MasterData.md (mỗi số ghi nguồn URL hoặc "Giả định + căn cứ"; tra cứu ngày 22/09/2026, một số mục có khối "Quyết định mới 20/10/2026 thay thế" nên file này không phải số đang chạy).
Cấu hình đóng trong app ckklt bằng fixtures. (Mã: hooks.py.) Mỗi loại cấu hình được lọc theo module "CKKLT" hoặc theo tiền tố tên CKKLT; làm xong trên giao diện, xuất ra file bằng lệnh bench --site ckklt.localhost export-fixtures --app ckklt (Nguồn: dev/README.md mục "Làm việc hằng ngày"). 10 loại đã khai trong hooks.py: Custom Field, Property Setter, Workflow, Workflow State, Workflow Action Master, Notification, Role, Custom DocPerm, Report, Server Script. Đếm số bản ghi trong các tệp apps/ckklt/ckklt/fixtures/*.json (đo bằng lệnh đọc JSON): 56 Custom Field · 8 Property Setter · 6 Workflow (CKKLT Duyệt tăng ca, Duyệt báo giá đơn gấp, Xuất hàng, Duyệt NCC mới, Duyệt đơn mua, Kiểm kê) · 10 Notification · 25 Report · 3 Server Script · 2 Role (CKKLT Kế toán giá thành, CKKLT Tổ trưởng) · 121 Custom DocPerm. Cấu hình viết bằng mã thì nằm thẳng trong app: bao_gia.py, du_an.py, gia_thanh.py, san_xuat.py, tang_ca.py, rag_api.py, rag_nap.py, ba báo cáo chuẩn trong ckklt/ckklt/report/ (Lãi đơn, Tủ thiếu cho đơn, Năng lực còn trống theo tuần) và các DocType Tai Lieu Xuong, Doan Tai Lieu (K10).
Dựng máy mới: dev/setup.ps1. (Nguồn: dev/README.md mục "Dựng từ đầu".) Chạy lại an toàn, "không xóa volume, không drop-site", làm lần lượt: tạo dev\.env mật khẩu ngẫu nhiên → docker compose up -d (MariaDB, Redis, container frappe) → dựng bench, cài erpnext v16.35.0, hrms v16.49.0, nối apps/ckklt → tạo site ckklt.localhost, cài ba app, bật developer_mode → khởi động → chạy Setup Wizard (công ty "Cơ khí Kim loại tấm", VND, năm tài chính 2026) và nạp dữ liệu nền. Lần đầu "khoảng 15–30 phút tùy mạng". Web tại cổng 8100.
Chưa kiểm: (a) setup.ps1 chưa thử từ máy sạch hoàn toàn, nhánh "người clone về đã có apps/ckklt" chưa thử (BAO-CAO 04/12, chỗ còn nghi 1); (b) cấu hình K8 (Workspace, Number Card, Dashboard, Dashboard Chart) được tài liệu K8 ghi là "fixture" nhưng hooks.py hiện không khai các loại này và thư mục fixtures/ không có tệp tương ứng → dựng lại từ máy sạch có thể thiếu (xem "Chỗ còn nghi").

## PL-27

7.5 Đưa dữ liệu doanh nghiệp lên ERPNext
Có ba lớp, mỗi lớp một cách đưa lên:
[Bảng] Lớp | Là gì | Cách đưa lên | Nguồn
- Dữ liệu nền (danh mục: vật tư, 7 mẫu tủ, BOM, trạm, giá, khách, nhà cung cấp) — Bản ghi thường — Script Python gọi REST API: scripts/1_ERPNext/nap_du_lieu.py đọc số liệu từ scripts/1_ERPNext/du_lieu_xuong.py; chạy lại được nhiều lần ("cái gì đã có thì bỏ qua") — Mã: nap_du_lieu.py đầu file; BAO-CAO-MoiTruong-DuLieuNen-04-12.md mục "Các bước" 4
- Cấu hình (Custom Field, Workflow, Notification, Report, quyền…) — Cấu hình làm trên giao diện — fixtures: file xuất cấu hình (.json) nằm trong app ckklt, mang sang máy khác — Mã: apps/ckklt/ckklt/hooks.py (biến fixtures)
- Môi trường (bench, site, các app) — Cài đặt — Script dev/setup.ps1 dựng lại máy mới — dev/README.md
Dữ liệu nền. Luồng nạp (Nguồn: BAO-CAO 04/12 mục "Các bước" 4): đơn vị tính → nhóm vật tư → 5 kho → vật tư (13 vật tư, 2 bán thành phẩm, 7 mẫu tủ) → lịch nghỉ → thành phần chi phí → 10 trạm (kèm chi phí giờ) → 10 công đoạn → BOM CANH-01, THAN-01, LOCKER-6N → nhóm khách, khách, nhà cung cấp mẫu → bảng giá "Niêm yết" + 7 giá. Kết quả đo qua REST ngày 04/12: 22 Item, 10 Workstation, 11 Operation, 3 BOM, 7 Item Price, 3 Customer, 4 Supplier, 10 Warehouse. Giá thành 6N ra 1.487.544 đ (vật tư 1.055.554 + chuyển đổi 431.991), lệch so với 1.939.284 trong tài liệu mô hình vì hai phụ phí (≈ 248.357 và ≈ 203.629 đ/tủ) cố ý không vào BOM mà cộng khi tính lãi (BAO-CAO 04/12 mục "Lệch giá thành 6N"; hai số này là Giả định D4, D5, không phải số đo).
> Chỗ khác với yêu cầu đầu bài: đề bài nói dữ liệu nền nạp "từ CSV TaiLieu_MRP_Locker\07_MasterData". Tôi kiểm thấy thư mục 07_MasterData đang trống (0 tệp) và docs/1-ho-so-doanh-nghiep/MucLuc_TaiLieu_ChungTu.md dòng 22 cũng ghi "còn trống". Script nạp đọc số liệu từ tệp Python du_lieu_xuong.py, không đọc CSV. Báo cáo này viết theo thực tế đo được. (Mã: scripts/1_ERPNext/nap_du_lieu.py dòng 11 import du_lieu_xuong as d; kiểm bằng lệnh đếm tệp thư mục.)
> Nguồn gốc số liệu trong du_lieu_xuong.py được ghi ở docs/tham-khao/NguonDuLieu_MasterData.md (mỗi số ghi nguồn URL hoặc "Giả định + căn cứ"; tra cứu ngày 22/09/2026, một số mục có khối "Quyết định mới 20/10/2026 thay thế" nên file này không phải số đang chạy).
Cấu hình đóng trong app ckklt bằng fixtures. (Mã: hooks.py.) Mỗi loại cấu hình được lọc theo module "CKKLT" hoặc theo tiền tố tên CKKLT; làm xong trên giao diện, xuất ra file bằng lệnh bench --site ckklt.localhost export-fixtures --app ckklt (Nguồn: dev/README.md mục "Làm việc hằng ngày"). 10 loại đã khai trong hooks.py: Custom Field, Property Setter, Workflow, Workflow State, Workflow Action Master, Notification, Role, Custom DocPerm, Report, Server Script. Đếm số bản ghi trong các tệp apps/ckklt/ckklt/fixtures/*.json (đo bằng lệnh đọc JSON): 56 Custom Field · 8 Property Setter · 6 Workflow (CKKLT Duyệt tăng ca, Duyệt báo giá đơn gấp, Xuất hàng, Duyệt NCC mới, Duyệt đơn mua, Kiểm kê) · 10 Notification · 25 Report · 3 Server Script · 2 Role (CKKLT Kế toán giá thành, CKKLT Tổ trưởng) · 121 Custom DocPerm. Cấu hình viết bằng mã thì nằm thẳng trong app: bao_gia.py, du_an.py, gia_thanh.py, san_xuat.py, tang_ca.py, rag_api.py, rag_nap.py, ba báo cáo chuẩn trong ckklt/ckklt/report/ (Lãi đơn, Tủ thiếu cho đơn, Năng lực còn trống theo tuần) và các DocType Tai Lieu Xuong, Doan Tai Lieu (K10).
Dựng máy mới: dev/setup.ps1. (Nguồn: dev/README.md mục "Dựng từ đầu".) Chạy lại an toàn, "không xóa volume, không drop-site", làm lần lượt: tạo dev\.env mật khẩu ngẫu nhiên → docker compose up -d (MariaDB, Redis, container frappe) → dựng bench, cài erpnext v16.35.0, hrms v16.49.0, nối apps/ckklt → tạo site ckklt.localhost, cài ba app, bật developer_mode → khởi động → chạy Setup Wizard (công ty "Cơ khí Kim loại tấm", VND, năm tài chính 2026) và nạp dữ liệu nền. Lần đầu "khoảng 15–30 phút tùy mạng". Web tại cổng 8100.
Chưa kiểm: (a) setup.ps1 chưa thử từ máy sạch hoàn toàn, nhánh "người clone về đã có apps/ckklt" chưa thử (BAO-CAO 04/12, chỗ còn nghi 1); (b) cấu hình K8 (Workspace, Number Card, Dashboard, Dashboard Chart) được tài liệu K8 ghi là "fixture" nhưng hooks.py hiện không khai các loại này và thư mục fixtures/ không có tệp tương ứng → dựng lại từ máy sạch có thể thiếu (xem "Chỗ còn nghi").

## PL-28

8.8 K10 (RAG): kiến trúc
RAG là gì, từ đầu
RAG (Retrieval-Augmented Generation — sinh câu trả lời có tăng cường truy hồi): trước khi mô hình ngôn ngữ lớn (LLM, ví dụ Gemini của Google) trả lời, hệ thống tự tìm các đoạn tài liệu liên quan nhất, đưa vào ngữ cảnh và yêu cầu mô hình chỉ trả lời dựa trên đó (Nguồn: rag/HUONG-DAN.md mục 2, trích giáo trình HTTTDN mục 10.4.1). Lý do: mô hình tự trả lời có thể bịa (hallucination); ép nó chỉ dùng đoạn tài liệu và nêu nguồn thì thợ kiểm lại được.
Ví dụ ở xưởng: thợ hỏi "Hàn MIG cần trang bị bảo hộ gì?" → hệ thống tìm đoạn trong QCVN hàn điện → mô hình trả lời kèm "nguồn ATLD_Han_QCVN-03-2011.pdf, trang …" (HUONG-DAN.md mục 1).
Hai giai đoạn (giáo trình 10.4.2–10.4.3, qua HUONG-DAN.md mục 2, 3):

NẠP (khi thêm / sửa tài liệu)
tệp (PDF, Word) → trích chữ theo trang → chia đoạn → embedding (đổi thành vector) → lưu kho đoạn
TRUY VẤN (mỗi câu hỏi)
câu hỏi + vai trò người hỏi → embedding câu hỏi → lọc đoạn theo vai trò → tìm đoạn gần nghĩa nhất
→ ghép vào prompt → LLM → trả lời + nguồn

Giải nghĩa các từ: chia đoạn (chunking) = cắt tài liệu thành các đoạn ngắn (ở đây 200 từ, chồng lấn 40 từ). Embedding / vector = biến một đoạn chữ thành một dãy số (ở đây 768 số) sao cho đoạn gần nghĩa thì dãy số gần nhau. Cosine = cách đo độ gần của hai dãy số. Truy hồi (retrieval) = chọn k đoạn gần nhất với câu hỏi. Xếp hạng lại (re-ranking) = bước thứ hai chấm lại các đoạn đã chọn. Prompt = lời nhắn gửi mô hình.
Đối chiếu sơ đồ RAG chuẩn
(Nguồn: docs/3-module/K10-tai-lieu-rag/thiet-ke.md mục 7, giáo trình mục 10.4.2–10.4.3 trang 63–64, Hình 10.3, 10.4. Hình 10.4 không vẽ xếp hạng lại; chữ mục 10.4.3 mới nhắc.)
[Bảng] Khối trong sơ đồ RAG chuẩn | Có / không | Nằm ở file nào | Lý do (nguồn)
- Thu nạp kèm siêu dữ liệu (vai trò được xem, khâu, ngày ban hành) — Có — DocType Tai Lieu Xuong; apps/ckklt/ckklt/rag_nap.py — Siêu dữ liệu quyền là yêu cầu cứng
- Làm sạch — Một phần — rag/rag_core/trich.py — Chỉ trích chữ và báo trang rỗng; không bỏ đầu trang / số trang, không OCR
- Chia đoạn — Có — rag/rag_core/chia_doan.py (200 từ, chồng 40; SOP chia theo mục) — Chốt sau phân tích 6 câu lệch nguồn
- Mô hình embedding — Có — rag/rag_core/gemini.py (gemini-embedding-001, 768 chiều) — rag/QUYET-DINH.md
- Vector + siêu dữ liệu trong CSDL vector — Một phần — Doan Tai Lieu.vector_json; cosine ở truy_hoi.py; ma trận trong cache Redis (rag_api._doc_kho_doan) — Không dùng CSDL vector thật: 648 đoạn, so bằng numpy chỉ vài mili giây
- Vector hóa câu hỏi bằng đúng model đã nạp — Có — truy_hoi.py (vector_cau_hoi) — Theo 10.4.3
- Lọc quyền trước khi truy hồi — Có (ngoài sơ đồ chuẩn) — truy_hoi.loc_theo_vai_tro; rag_api._doc_kho_doan (lọc lần hai) — Đoạn ngoài quyền không bao giờ đến tay mô hình
- Truy hồi k đoạn gần nghĩa — Có — truy_hoi.py: lấy 20 đoạn theo cosine — Theo 10.4.3
- Tìm kiếm lai (từ khóa + ngữ nghĩa) — Không — — — Hai câu truy hồi còn sai có đoạn đúng đã nằm trong 20 ứng viên đầu (hạng 8 và 9) nên không phải kiểu "ngữ nghĩa bỏ lỡ từ khóa"; thêm BM25 là thêm một thành phần phải bảo trì. Hướng phát triển
- Xếp hạng lại — Có từ 11/12 — truy_hoi.py (xep_hang_lai, chon_sau_xep_hang); dùng chung máy và ERPNext — Sửa lỗi câu 117; lỗi / hết hạn mức thì lùi về thứ tự cosine. Xem 8.10: không làm tổng điểm tăng
- Ghép prompt + chỉ dẫn hệ thống — Có — rag_core/hoi.py (SYSTEM_PROMPT: chỉ trả lời theo đoạn, "KHÔNG TÌM THẤY" khi không có) — 10.4.4
- LLM sinh câu trả lời kèm trích dẫn nguồn — Có — rag_core/hoi.py; rag_api.hoi_tai_lieu — 10.4.3
- Đánh giá trên bộ câu hỏi kiểm định — Có — rag/danh_gia/ (122 câu) — 10.4.5
- Mở rộng câu hỏi (Query Augmentation) — Không — — — Xem 8.10
Đường đi của một câu hỏi trong ERPNext (K10 thiet-ke.md mục 3, C4): người dùng mở trang Tra cứu tài liệu xưởng (Page tra-cuu-tai-lieu) → API ckklt.rag_api.hoi_tai_lieu → lọc đoạn theo vai trò → truy hồi → xếp hạng lại → Gemini → trả lời + nguồn; bấm tên nguồn mở tệp qua ckklt.rag_api.tai_tep (có kiểm quyền). Không có thông tin thì trả "KHÔNG TÌM THẤY".
Ba quyết định thiết kế nền (HUONG-DAN.md mục 3): (1) không dùng CSDL vector riêng; (2) lọc quyền trước truy hồi, không lọc sau khi mô hình đã đọc; (3) thư viện tối thiểu, không LangChain/LlamaIndex (vì mã chạy trong môi trường Python của ERPNext, phụ thuộc nặng dễ xung đột). Gọi Gemini bằng requests thay SDK vì SDK làm lệch google-auth mà Frappe ghim (K10 L3).

## PL-29

8.9 K10: dữ liệu và quyền
Số tài liệu, số đoạn (Nguồn: rag/THAY-DOI-2026-12-10.md mục 11.1, 11.9; K10 trien-khai.md mục 7.4):
- 648 đoạn trong kho cục bộ (sau khi giảm từ 1.035 bằng cách chỉ nhúng các trang cần; mục tiêu ≤ 500 chưa đạt). Tối 10/12 21:15–21:27: 44/44 tài liệu chữ nạp xong, 648 đoạn trong DocType Doan Tai Lieu (số bản ghi Tai Lieu Xuong ghi 45 lúc 17:25, trong đó có 1 ảnh).
- Thành phần tài liệu (bộ đầu, trien-khai.md mục 1): 3 QCVN · 10 SOP · 3 SDS (phiếu an toàn hóa chất: tẩy dầu, phosphat, bột sơn) · 3 manual (chấn, cắt, hàn MIG) · bản vẽ + thông số. Sau đó bổ sung văn bản pháp quy (Bộ luật Lao động, Luật ATVSLĐ, NĐ 39, NĐ 44, TT 25, TT 36…) theo kịch bản câu hỏi (rag/danh_gia/KICH-BAN-CAU-HOI.md: "có câu hỏi trước rồi mới đi tìm tài liệu"). Thiếu: manual đột CNC; SDS bột sơn là polyester, SDS tẩy dầu tiếng Pháp 2015 (ghi ở ghi_chu).
- Nguồn thật và giả định: văn bản pháp quy, SDS, manual là bản gốc tải về; SOP, thông số, bảng lỗi là giả định của nhóm (cột nguon ghi "Giả định — nhóm soạn"); manual và hóa chất là bản "tương đương", không phải thứ xưởng thật dùng (K10 thiet-ke.md mục 6). Khi đối chiếu văn bản gốc đã sửa sai ngày của QCVN 07 và QCVN 09 trong danh mục cũ (trien-khai.md mục 1).
Quyền và lọc vai trò trước truy hồi.
- Mỗi tài liệu có cột vai_tro_duoc_xem = tên vai trò thật trên site (cách nhau ;) hoặc Tat ca. Dùng Manufacturing Manager (quản đốc), CKKLT Tổ trưởng, Manufacturing User; xưởng chưa có vai trò "thợ chấn / thợ đột" riêng (K10 L2, việc "tách vai trò" chưa làm). Tai Lieu Xuong.validate chặn tên vai trò không tồn tại.
- Lọc trước truy hồi: đo trên bộ 526 đoạn (sáng 10/12): Sales User 170 đoạn (ATLĐ chung, SDS, SOP chung), Manufacturing User 517, CKKLT Tổ trưởng 526 (K10 mục 1). Khi chạy thật 274 đoạn, Sales User còn 166 đoạn (THAY-DOI mục 11.5).
- Quyền DocType: Tai Lieu Xuong, Doan Tai Lieu không còn vai trò All; kinhdoanh@, totruong@ đọc trực tiếp hai DocType này = 403; quandoc@ đọc Tai Lieu Xuong = 200, Doan Tai Lieu = 403. Người dùng chỉ đi qua hai hàm API có kiểm quyền (hoi_tai_lieu, tai_tep).
- Mở tệp nguồn theo quyền: totruong@ mở manual chấn = 200; kinhdoanh@ mở manual chấn = 403; kinhdoanh@ mở SDS dạng Tat ca = 200; khách chưa đăng nhập = 403 (K10 mục 1, 3).
- Khóa Gemini không lộ: chỉ ở site_config.json hoặc rag/.env (gitignore); thiếu khóa thì báo "Chưa cấu hình khóa Gemini…"; khóa đi trong header chứ không nằm ở URL (K10 mục 1). *(Báo cáo này không ghi khóa.)*
Nạp chạy nền trong ERPNext. (Nguồn: K10 trien-khai.md mục 7.1; HUONG-DAN.md mục 9.) Lưu hoặc sửa một bản ghi Tai Lieu Xuong (đổi tệp, trang nạp, vai trò…) → ckklt.rag_nap.yeu_cau_nap → frappe.enqueue (hàng đợi long) → trích chữ + chia đoạn → vector lấy từ bộ đệm Doan Tai Lieu.khoa_cache (đoạn không đổi thì không gọi Gemini lại), thiếu mới gọi → chỉ khi đủ vector mới ghi Doan Tai Lieu, xóa cache Redis, báo trạng thái Xong. Hết hạn mức Gemini giữa chừng → trạng thái Lỗi, đoạn cũ còn nguyên; từ 11/12 ghi bộ đệm sau từng lô 20 đoạn nên không mất vector đã nhúng. Kiểm: bỏ 1 trang khỏi trang_nap của SH-12010 → 19 → 16 đoạn, "16 đoạn: 0 gọi Gemini, 16 lấy từ bộ đệm"; nạp lại SH-12010 chỉ gọi Gemini cho 3 đoạn mới.
DocType là nguồn chuẩn. Tai Lieu Xuong (danh mục tài liệu: tệp, loại, khâu, vai trò được xem, trạng thái nạp…) và Doan Tai Lieu (từng đoạn: văn bản, vector, trang) là DocType của app ckklt (không qua fixtures). Tệp kho_doan.json và rag_core.nap chạy tay chỉ còn để chấm điểm ngoài hệ thống (HUONG-DAN.md mục 9). Cũng nhờ đó, K10 đúng với nguyên tắc ⑦: dữ liệu tài liệu một chỗ, hệ thống tự cập nhật khi tài liệu đổi.
Cache Redis. Ma trận vector giữ trong cache Redis của Frappe (rag_api._doc_kho_doan), chỉ dựng lại khi Doan Tai Lieu / Tai Lieu Xuong đổi. Đo trong bench, 274 đoạn: lần 1 1,054 giây, lần 2 0,002 giây, lần 3 0,001 giây (K10 mục 7.3). Chưa đo hai lần hỏi REST liên tiếp.
MariaDB có kiểu VECTOR (kiểm 10/12): MariaDB 11.8.10 trong container có VECTOR(3), VECTOR INDEX, VEC_DISTANCE_COSINE chạy được. Chưa dùng; Frappe Cloud dùng bản MariaDB nào thì chưa kiểm (K10 mục 7.5).

## PL-30

8.10 K10: đánh giá trung thực
Cách chấm (rag/danh_gia/cham.py, THAY-DOI-2026-12-10.md mục 4): bộ 122 câu (106 câu có thông tin, 12 câu không có trong tài liệu phải từ chối, 4 câu hỏi ngoài quyền). Mỗi câu có trích nguyên văn đúng trang (kiểm máy kiem_dap_an.py: 0 lỗi). Bốn thước đo theo giáo trình 10.4.5: truy hồi đúng (đúng tài liệu và đúng trang nằm trong k đoạn), có căn cứ (có trích dẫn và mọi trích dẫn nằm trong đoạn đã truy hồi), chính xác (chứa từ khóa đáp án — "thước thô", câu sai phải đọc lại), từ chối đúng / chặn ngoài quyền.
Kết quả — số mới nhất (Nguồn: trien-khai.md mục 8.3, chạy 11/12 trên kho đủ 648 đoạn; chạy thật bằng Gemini):
[Bảng] Lần | Truy hồi đúng | Có căn cứ | Chính xác | Từ chối | Chặn ngoài quyền | Giây/câu (trung vị)
- 10/12 sau (mã cũ) — 104/106 — 105/106 — 104/106 — 12/12 — 4/4 — không đo
- 11/12 truoc-rerank (tắt xếp hạng lại) — 104/106 — 106/106 — 105/106 — 12/12 — 4/4 — 3,4 (2,0)
- 11/12 rerank (tối đa 3 đoạn/tài liệu) — 105/106 — 105/106 — 105/106 — 12/12 — 4/4 — 9,1 (4,2)
- 11/12 rerank-trang (bản đang dùng) — 106/106 — 103/106 — 105/106 — 12/12 — 4/4 — 9,7 (3,9)
Đạt trọn câu (đủ các tiêu chí liên quan): truoc-rerank 120/122 · rerank 120/122 · rerank-trang 119/122 (121/122 câu có xếp hạng lại, 1 câu lùi về cosine vì Gemini báo quá tải 503). Nghiệm thu ERPNext 11/12 tối: 23/23 đạt (quyền, mở tệp, hỏi có nguồn, chặn ngoài quyền, nạp lại chỉ gọi Gemini cho đoạn đổi).
Điều phải nói thẳng — xếp hạng lại không làm chính xác hơn. Tổng điểm đi từ 120 xuống 119 trên 122 câu; chênh 1–2 câu nằm trong dao động của mô hình (mỗi lượt hỏng những câu khác nhau; câu 21 hỏi lại 3 lần đều đạt). Nguyên văn kết luận của tài liệu: *"không được nói xếp hạng lại làm hệ thống chính xác hơn"*. Chỉ nói được: nó sửa đúng hai câu truy hồi sai đã biết (22 và 117); đổi lại mỗi câu tốn thêm một lượt gọi Gemini và chậm hơn khoảng 2 giây (trung vị 2,0 → ~4 giây: truoc-rerank 2,0; rerank 4,2; rerank-trang 3,9). Nếu slide cần một câu: "Xếp hạng lại sửa được các câu truy hồi sai đã biết nhưng tổng điểm không tăng; đánh đổi là chậm gấp đôi."
Ba câu sai về cách tin cậy (trích trien-khai.md mục 8.2): câu 22, 30, 107 ban đầu tưởng là lỗi hệ thống, mở đúng trang kiểm lại thì (22) đáp án mẫu đúng, lỗi ở truy hồi; (30) hệ thống trả lời đúng, lỗi ở biểu thức chính quy nhận trích dẫn chỉ hiểu "trang N" không hiểu "tr.9, tr.27" — đã sửa; (107) đáp án mẫu đúng nhưng thiếu nguồn thứ hai (SOP) → bổ sung từ khóa, có căn cứ nguyên văn, không phải nới để lên điểm. Bài học cho slide: điểm thấp có thể do cách chấm sai, phải mở nguồn đọc lại.
Thừa nhận thiết kế ban đầu lệch chuẩn. (Nguồn: thiet-ke.md mục 7, nguyên văn mở đầu: *"Thẳng thắn: thiết kế K10 ban đầu (09/12) không đối chiếu với sơ đồ RAG chuẩn của giáo trình… Đó là lỗi của khâu thiết kế, không phải của người viết mã."*) Hậu quả đo được, không phải lý thuyết:
[Bảng] Chỗ lệch | Hậu quả | Đã sửa chưa
- Thiếu xếp hạng lại — Câu 117 sai: đoạn đúng đứng hạng 9 theo cosine, không vào top 6 — Thêm 11/12; câu 22, 117 đạt; tổng điểm không tăng
- Mỗi câu hỏi đọc lại toàn bộ vector từ CSDL — 1,05 giây/câu chỉ để dựng kho — Sửa 10/12: cache Redis 0,002 giây
- Nạp là script ngoài hệ thống — Tài liệu mới phải chạy tay, mất đồng bộ với ERPNext — Sửa 10/12: job nền, Tai Lieu Xuong là nguồn chuẩn
- Nạp dở hết hạn mức thì mất vector — Tốn lại lượt Gemini — Sửa 11/12: ghi bộ đệm theo lô
- Không có tìm kiếm lai — Chưa đo ảnh hưởng — Còn — hướng phát triển
- Không có Query Augmentation — Chưa đo ảnh hưởng — Còn, cố ý không làm
- Vector lưu chuỗi JSON, không dùng CSDL vector — Đủ cho 648 đoạn, không mở rộng đến hàng trăm nghìn — Còn; MariaDB 11.8 dev có VECTOR, chưa dùng
- PDF ảnh quét không OCR — Không nạp được (chỉ làm tệp đính kèm) — Còn
Kết quả cũ để so (nguồn thật, rag/danh_gia/KET-QUA-PR3.md): bản của nhóm trước khi sửa: truy hồi đúng tên tài liệu 14/20, chặn bịa / ngoài quyền 9/10. Hai bộ câu hỏi khác nhau nên không so thẳng được (K10 thiet-ke.md mục 5; cách chấm cũ không so trang, nhiều đáp án sai trang).
Query Augmentation (mở rộng / viết lại câu hỏi) là hướng phát triển, cố ý chưa làm. Lý do nguyên văn tóm tắt (thiet-ke.md mục 8): (1) tốn thêm một lượt gọi Gemini mỗi câu hỏi; (2) hai câu truy hồi sai (22, 117) có đoạn đúng ở hạng 8 và 9 theo cosine, tức câu hỏi đã đủ gần tài liệu — chỗ sai là thứ tự, việc của xếp hạng lại; (3) chưa có phép đo nào cho thấy cách diễn đạt câu hỏi làm truy hồi bỏ sót. Khi nào làm: nếu bộ câu hỏi thật của thợ (câu cụt, tiếng lóng) cho thấy truy hồi sai kiểu đó, rồi đo trước/sau trên cùng 122 câu. Ghi chú trung thực của tài liệu: khái niệm này không tìm thấy trong giáo trình trang 63–64 (chữ và hình), do Lập nêu ngày 10/12, nguồn đó chưa mở.
Các hạn chế còn lại (Nguồn: trien-khai.md mục 1, 7, 8.4): (a) bộ câu hỏi do Claude suy ra từ kịch bản, không phỏng vấn thợ thật; (b) tài liệu hóa chất và manual là bản "tương đương", thiếu manual đột CNC; (c) hạn mức gói miễn phí Gemini 500 lượt sinh/ngày, một lượt chấm 122 câu tốn ~244 → không chấm lại trong 24 giờ trước demo; (d) ba câu sai còn lại đều là nội dung đúng nhưng ghi nguồn sai khuôn hoặc từ chối nhầm (21, 87, 119) — mô hình dao động; (e) chưa chạy nhiều lượt để tách dao động của mô hình khỏi tác dụng thật của từng thay đổi; (f) kiểm bằng REST, chưa bấm giao diện.
Màn hình demo (K10 trien-khai.md mục 4): totruong@ hỏi "Vành chắn bảo vệ của máy mài có bắt buộc phải lắp không?" → có nguồn SOP mài; kinhdoanh@ hỏi "Theo manual máy chấn BP-3305CNC có được đặt tay vào vùng khuôn không?" → "KHÔNG TÌM THẤY", không nguồn (cùng câu totruong@ hỏi thì có đáp án); kinhdoanh@ gõ /app/doan-tai-lieu → báo không có quyền. Không chấm lại 122 câu và không hỏi liên tiếp nhiều câu khi demo (hết hạn mức → trang báo "Dịch vụ AI đang bận hoặc hết hạn mức").

## PL-31

Ảnh dự phòng khi demo trục trặc. Báo giá đơn demo SAL-QTN-2026-00011 đã duyệt (việc 1, tài khoản kinhdoanh@).

## PL-32

Ảnh dự phòng khi demo trục trặc. Đề nghị mua MAT-MR-2026-00005: 12 dòng, tự tính từ định mức × 100 trừ tồn; không có thép vì tồn 13.027 kg ≥ cần 2.257 kg (việc 4, kho@).

## PL-33

Ảnh dự phòng khi demo trục trặc. Phiếu nhập MAT-PRE-2026-00015, lập từ đơn mua DH-26-1210-01 (việc 4, kho@).

## PL-34

Ảnh dự phòng khi demo trục trặc. Hóa đơn mua ACC-PINV-2026-00011, nối đơn mua và phiếu nhập; thiếu một trong hai thì máy chặn (việc 4, ketoan@).

## PL-35

Ảnh dự phòng khi demo trục trặc. Phiếu kho MAT-STE-2026-00061: nhập kho 100 tủ thành phẩm, giá 1 tủ 1.487.544,50 = giá thành định mức (việc 3, kho@). Ảnh chụp lúc đang mở hộp thoại nên nền tối.

## PL-36

Ảnh dự phòng khi demo trục trặc. Phiếu giao đợt 1 MAT-DN-2026-00014 (60 tủ), đã qua kinh doanh gửi → kế toán xác nhận → thủ kho ghi xuất (việc 5, kho@).

## PL-37

Ảnh dự phòng khi demo trục trặc. Phiếu thu ACC-PAY-2026-00008: thu nốt 173.083.680 sau khi trừ cọc; hóa đơn về Paid (việc 2, 6, ketoan@).

## PL-38

Ảnh dự phòng khi demo trục trặc. Hồ sơ lãi đơn PROJ-0016: gom chi phí của đơn Bệnh viện D (việc 6, ketoan@).

## PL-39

Ảnh dự phòng khi demo trục trặc. Yêu cầu sửa máy ACC-ASR-2026-00001: giờ dừng 20,83 giờ, phụ tùng 3.200.000 không vốn hóa (việc 8, quandoc@).

## PL-40

Ảnh dự phòng khi demo trục trặc. Chạy lại báo cáo Xuất Excel cho MISA sau khi chép số hóa đơn MISA về: 0 dòng, không xuất trùng (việc 11, ketoan@).

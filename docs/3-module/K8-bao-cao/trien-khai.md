# K8 — Triển khai và nghiệm thu (bước ⑦ Dựng, bước ⑧ Nghiệm thu)

Ngày làm: 09/12/2026 · nhánh `feat/trien-khai-k4-k3-k7` · site `ckklt.localhost` (ERPNext/Frappe v16.35.0).
Thiết kế gốc: `thiet-ke.md` (mục 3 bảng ③, mục 5 kịch bản, mục 6). Nhật ký thao tác: `../../4-trien-khai/NhatKy_ThucHien.md` mục "09/12/2026 — Triển khai K8".
K8 **chỉ đọc**: không thêm trường, không ghi chứng từ, nên không có script dữ liệu (`k8_du_lieu.py` không cần). Số "máy ra" là **đo thật** từ `scripts/1_ERPNext/trien_khai/k8_nghiem_thu.py` (thô: `k8_nghiem_thu_ket_qua.json`). Số kỳ vọng đọc độc lập: `GL Entry`, hóa đơn, phiếu thanh toán, đơn bán, Bin… (không qua báo cáo).

## 1. Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) | Trạng thái |
|---|---|---|
| Kịch bản 1 (họp tuần 23/11): công nợ phải thu theo tuổi nợ, một nguồn số | `ketoan@` chạy "CKKLT Công nợ khách tóm tắt" ngày 23/11: 3 khách, số còn nợ từng khách = Σ(nợ − có) tài khoản phải thu trong `GL Entry` tới 23/11 (Đại lý E 92.163.456 · Trường THPT B 154.539.000 · Bệnh viện D −59.342.976 là cọc chưa trừ vào hóa đơn). Đại lý E = 42.710.976 + 49.452.480 (cộng tay hai hóa đơn) = số K1 BH8 ghi (92.163.456) | Khớp |
| Tuổi nợ đúng: hóa đơn quá hạn / chưa đến hạn | Bản chi tiết: hóa đơn 22/10 của Đại lý E (hạn 21/11, quá 2 ngày) ở cột 0-30 = 42.710.976; hóa đơn 06/11 (hạn 06/12) cột chưa đến hạn = 49.452.480; THPT B 154.539.000 chưa đến hạn (hạn 13/12). Mỗi dòng: Σ cột tuổi nợ = còn nợ | Khớp |
| Phải trả theo tuổi nợ | 23/11: cửa hàng thủy lực 3.200.000 (hạn 13/11, 10 ngày) cột 0-30; NCC thép 33.200.420 (hạn 02/12) chưa đến hạn; tổng **36.400.420**; hóa đơn thép 06/11 đã trả 17/11 nên vắng; từng NCC = Σ(có − nợ) sổ cái | Khớp với sổ cái ERPNext. **"Khớp sổ MISA (V6)" không đo được** (sổ MISA ngoài ERPNext) |
| QL1: số dư đầu tuần · phát sinh · đã thu · số dư cuối tuần | "CKKLT Số dư công nợ khách theo kỳ" tuần 16–22/11: 3 khách × 4 số khớp `GL Entry` (Bệnh viện D: đầu 0, đã thu 59.342.976 ngày 18/11, cuối −59.342.976; Đại lý E đầu = cuối 92.163.456; THPT B 154.539.000) | Khớp |
| C1 #5: lưu sẵn bộ lọc tuần, một chỗ xem | 4 báo cáo công nợ + 2 số dư kỳ + sổ thanh toán gom vào Workspace "CKKLT Họp tuần"; mở báo cáo lưu sẵn tự có bộ lọc tuổi nợ (Due Date, Age as on = Report Date, 30-60-90-120). `giamdoc@`, `ketoan@` mở thấy đủ 7 liên kết | Khớp |
| C2: tiền thu – chi tháng, tồn, nợ NCC trong Dashboard "Tháng" (không lãi lỗ) | 5 thẻ số, mỗi thẻ khớp tổng độc lập: khách còn nợ 230.630.400 · nợ NCC 51.900.420 · tiền thu tháng này 401.801.400 · tiền chi 0 · giá trị tồn 1.512.781.414 (Σ Bin). Tiền mặt tháng 11 (`Cash - CKKLT`): thu 125.573.976, chi 143.633.380, cuối −18.059.404 = đầu + thu − chi | Khớp |
| C2 tồn: "hàng tồn theo nhóm", tồn chậm | `stock_ageing`: số lượng 19 mặt hàng = Σ Bin từng mặt hàng. `stock_balance` là báo cáo chạy nền (Prepared Report) | Khớp; chưa bấm tạo báo cáo nền |
| C3: thẻ số quý và liên kết đủ báo cáo của K1–K7 | 5 thẻ: số đơn bán quý 14 · doanh thu quý 689.096.160 · lệnh sản xuất đang chạy 16 · bảo hành mở 1 · chi phí sửa máy 3.200.000 (khớp tổng độc lập). Workspace "Tổng kết quý": 24 liên kết (giám đốc thấy đủ), quản đốc thấy 14 (đúng báo cáo của vai quản đốc) | Khớp |
| C3 #1, C4: doanh thu theo mẫu tủ và theo kênh, quý, năm | Quý 4: mỗi mẫu (3) và mỗi kênh (3) = Σ `base_net_amount` các đơn (cộng từ chi tiết đơn), tổng **2.055.758.400** ở cả hai; cả năm 2026 cũng 2.055.758.400 | Khớp (hai báo cáo, **không có bảng chéo mẫu × kênh**) |
| C3 #2: giao đúng hạn | "CKKLT Giao hàng trễ hẹn" (6 dòng): số ngày trễ từng dòng = ngày giao thật − ngày hẹn | Khớp |
| C3 #6: NCC giao trễ | Query Report "CKKLT NCC giao trễ": 19 dòng phiếu nhập, số ngày trễ khớp tính tay (ngày nhận − ngày cần hàng của dòng đơn mua) | Khớp |
| C3 #7: bảo hành | Báo cáo "CKKLT Bảo hành" + thẻ số; `giamdoc@` đọc được (số yêu cầu 1 = sổ) | Khớp |
| C3 #4, #5: sản xuất, dừng máy | `downtime_analysis`: 2 phiếu, 11,33 giờ = 680 phút ÷ 60 (phiếu K5 lưu phút); `job_card_summary`, `production_analytics` có dữ liệu; `process_loss_report` 0 dòng (chưa lệnh nào khai hao hụt) | Khớp |
| C3 #3, K7: lãi đơn, giá thành | `giamdoc@` mở "Lãi đơn" (có `PROJ-0002`) và "Giá thành 7 mẫu" (7 dòng) | Khớp |
| Quyền thật | `kinhdoanh@` (Sales User) mở công nợ khách bị chặn; `kho@` mở công nợ NCC bị chặn; Workspace "Họp tuần" chỉ hiện cho Accounts User / Manager / giám đốc, "Tổng kết quý" cho thêm quản đốc, mua hàng, kinh doanh trưởng; kinh doanh, thủ kho không thấy | Khớp |

**Chỗ còn nghi / chưa làm**
1. **Chưa bấm trên giao diện**: bố cục Workspace (thứ tự khối, thẻ số 3 cột, màu), nút "Age as on", Dashboard "Tháng" / "Tổng kết quý" (biểu đồ cột 12 tháng) chỉ kiểm bằng REST (`get_desktop_page`, `number_card.get_result`). Danh sách màn hình ở mục 4.
2. **`cash_flow` có sẵn không dùng được** cho họp tháng: tháng 11 ra "Net Change in Cash" −166.125.084 trong khi tiền mặt thật −18.059.404 (báo cáo tính gián tiếp từ lãi lỗ + biến động tồn kho, công nợ; lãi lỗ chứa phiếu nhập tồn đầu). Thay bằng sổ cái lọc `Cash - CKKLT`. **Tiền mặt cuối tháng ra âm** vì ERPNext chưa có số dư tiền đầu kỳ: cần nhập số dư đầu từ MISA (M2) — việc của kế toán, chưa làm.
3. **Cột nhóm kênh × mẫu tủ không chéo** (`sales_analytics` một chiều mỗi lần). Bảng chéo cần xuất hai báo cáo.
4. **QL1 đủ số đầu / cuối tuần** nhờ `trial_balance_for_party`, không phải `accounts_receivable` (M1 giải).
5. Phần chưa có trong ERPNext, giữ **Trình bày** theo thiết kế: lương, bảo hiểm chưa trả (C2 #4), nhân sự (C3 #8), VAT quý, tăng ca, kết luận quý, kế hoạch năm ngoài sản lượng và dòng tiền (C4 #2); báo cáo tháng ghi "chưa gồm chi nhỏ tiền mặt (KT2, ở MISA)".
6. **Báo cáo bảo trì của K5** "CKKLT Bảo trì định kỳ theo máy", "CKKLT Sửa chữa theo máy" được gom vào Workspace; `giamdoc@` thấy đủ 24 liên kết quý nhưng `quandoc@` chỉ thấy 14 (vai Manufacturing Manager không có quyền xem vài báo cáo tài chính — đúng ý). `asset_maintenance` có sẵn là Report Builder chỉ cho `System Manager` nên **không gom** (K5 đã có báo cáo thay).
7. **Dashboard và thẻ số đọc theo quyền từng người**: thẻ "Bảo hành" cần quyền đọc `Warranty Claim`; giám đốc không có vai `Sales User` nên không thấy → đã thêm cho `Sales Manager`. Mọi người dùng khác phải được xem lại khi thêm vai.
8. Mốc thời gian của thẻ ("tháng này", "quý này") tính theo ngày xem (09/12/2026), không cố định.

## 2. Dòng thiết kế ③ → đã dựng gì → nằm ở đâu

Mức xây: Có sẵn · Thêm trường · Cấu hình · Code. Nơi: **fixture** = tạo trên site, Claude chính xuất bằng `export-fixtures` · **script** = `scripts/1_ERPNext/trien_khai/k8_cau_hinh.py` dựng lại từ site sạch.

| Dòng ③ | Đã dựng gì | Nằm ở đâu | Mức |
|---|---|---|---|
| C1 #1–#3 | Custom Report "CKKLT Công nợ khách theo tuổi nợ" (`accounts_receivable`), "…khách tóm tắt" (`_summary`), "CKKLT Công nợ NCC theo tuổi nợ" (`accounts_payable`), "…NCC tóm tắt"; bộ lọc lưu sẵn: Due Date, Age as on = Report Date, 30-60-90-120 | fixture (`Report`, loại Custom Report) | Cấu hình |
| C1 #4 | Custom Report "CKKLT Số dư công nợ khách theo kỳ", "…NCC theo kỳ" (`trial_balance_for_party`, năm 2026); Sổ thanh toán `payment_ledger` có sẵn | fixture | Cấu hình |
| C1 #5, C2 #5, C3 #10 | Workspace "CKKLT Họp tuần" (7 liên kết), "CKKLT Họp tháng" (5 thẻ + 5 liên kết), "CKKLT Tổng kết quý" (5 thẻ + 24 liên kết gom K1–K7 và K8); **module để trống** (xem mục 5) | fixture (`Workspace`) | Cấu hình |
| C2 #1 | Custom Report "CKKLT Tiền mặt thu chi theo kỳ" (`general_ledger`, tài khoản `Cash - CKKLT`, nhóm theo chứng từ) thay `cash_flow` | fixture | Cấu hình |
| C2 #2, #3 | Dùng thẳng `accounts_receivable_summary` (có cột Customer Group), `accounts_payable_summary`, `stock_ageing`, `stock_balance` (chạy nền) | — | Có sẵn |
| C2 #4 | Không dựng: Trình bày (lương, bảo hiểm ở K6, K9/MISA) | — | — |
| C2 #5 | 5 Number Card "CKKLT Khách còn nợ", "Nợ nhà cung cấp", "Tiền thu trong tháng", "Tiền chi trong tháng", "Giá trị hàng tồn"; Dashboard "CKKLT Tháng" (5 thẻ + biểu đồ "Tiền thu theo tháng") | fixture (`Number Card`, `Dashboard Chart`, `Dashboard`) | Cấu hình |
| C3 #1 | Custom Report "CKKLT Doanh thu theo mẫu tủ" và "…theo kênh" (`sales_analytics`, đơn bán, giá trị, theo quý); `sales_order_analysis` có sẵn | fixture | Cấu hình |
| C3 #2 | Custom Report "CKKLT Giao hàng trễ hẹn" (`delayed_order_report`, Delivery Note) | fixture | Cấu hình |
| C3 #3 | Gom "Lãi đơn" (K7), "Giá thành 7 mẫu", "Giá và lãi theo kênh" | — | Có sẵn |
| C3 #4, #5 | Gom `production_analytics`, `job_card_summary`, `process_loss_report`, "Năng lực còn trống theo tuần" (K2), `downtime_analysis`, "Bảo trì định kỳ theo máy", "Sửa chữa theo máy" (K5) | — | Có sẵn |
| C3 #6 | Query Report **"CKKLT NCC giao trễ"** (ref `Purchase Receipt`, lọc Từ ngày – Đến ngày); gom `purchase_analytics`, `purchase_order_analysis` | fixture (`Report`) | Code |
| C3 #7 | Report Builder "CKKLT Bảo hành" (`Warranty Claim`); Custom DocPerm cho `Sales Manager` đọc, báo cáo, xuất `Warranty Claim` | fixture (`Report`, `Custom DocPerm`) | Cấu hình |
| C3 #8 | Không dựng: Trình bày (K6) | — | — |
| C3 #9 | Gom `balance_sheet`, `stock_ageing`, công nợ, tiền mặt | — | Có sẵn |
| C3 #10 | 5 Number Card "CKKLT Doanh thu bán trong quý", "Số đơn bán trong quý", "Lệnh sản xuất đang chạy", "Yêu cầu bảo hành đang mở", "Chi phí sửa máy trong quý"; Dashboard "CKKLT Tổng kết quý" (5 thẻ + biểu đồ "Doanh thu bán theo tháng") | fixture | Cấu hình |
| C4 #1 | Cùng "CKKLT Doanh thu theo mẫu tủ" (đổi kỳ sang tháng / năm) | — | Có sẵn |
| C4 #2 | Trình bày: tăng ca, bảo trì lớn, trả gốc vay, tuyển người nằm ở K6, K5, K9 | — | — |

### 2.1 Cấu hình đã tạo trên site (danh sách để xuất fixtures)

Report (module CKKLT) 12: Custom Report 10 ("CKKLT Công nợ khách theo tuổi nợ", "…khách tóm tắt", "…NCC theo tuổi nợ", "…NCC tóm tắt", "Số dư công nợ khách theo kỳ", "Số dư công nợ NCC theo kỳ", "Tiền mặt thu chi theo kỳ", "Doanh thu theo mẫu tủ", "Doanh thu theo kênh", "Giao hàng trễ hẹn"), Query Report 1 ("CKKLT NCC giao trễ"), Report Builder 1 ("CKKLT Bảo hành") · Number Card 10 · Dashboard Chart 2 ("CKKLT Tiền thu theo tháng", "CKKLT Doanh thu bán theo tháng") · Dashboard 2 ("CKKLT Tháng", "CKKLT Tổng kết quý") · Workspace 3 ("CKKLT Họp tuần", "CKKLT Họp tháng", "CKKLT Tổng kết quý") · Custom DocPerm 1 dòng (`Warranty Claim` / `Sales Manager`: đọc, báo cáo, xuất).
Khi xuất fixtures: Workspace lọc theo tên (`CKKLT %`) vì module trống; Number Card, Dashboard, Dashboard Chart lọc theo `module = CKKLT`; Custom Report có `reference_report` trỏ báo cáo chuẩn của ERPNext (có sẵn khi `migrate`).

## 3. Kết quả nghiệm thu

Đăng nhập đúng user: `ketoan@` (công nợ, tiền), `giamdoc@` (thẻ số, báo cáo quý), `quandoc@` (sản xuất, dừng máy), `kinhdoanh@`, `kho@` (kiểm bị chặn); Administrator chỉ đọc số kỳ vọng. Tổng: **65/65 mục khớp**.

### Kịch bản 1 — họp tuần T2 23/11

| Mục | Mong đợi | Máy ra | Chứng từ |
|---|---|---|---|
| Còn nợ Đại lý E | 92.163.456 | 92.163.456 | `ACC-SINV-2026-00004`, `…00005` |
| Còn nợ Trường THPT B | 154.539.000 | 154.539.000 | `ACC-SINV-2026-00006` − cọc 66.231.000 |
| Còn nợ Bệnh viện D (cọc chưa trừ) | −59.342.976 | −59.342.976 | `ACC-PAY-2026-00003` |
| Đại lý E: cột 0-30 · chưa đến hạn | 42.710.976 · 49.452.480 | giống | bản chi tiết |
| Tổng phải trả (cửa hàng thủy lực + NCC thép) | 36.400.420 | 36.400.420 | `ACC-PINV-2026-00010`, `…00004` |
| Tuần 16–22/11 Bệnh viện D: đầu · nợ · có · cuối | 0 · 0 · 59.342.976 · −59.342.976 | giống | `GL Entry` |
| Tuần 16–22/11 Đại lý E, THPT B | đầu = cuối = 92.163.456, 154.539.000 | giống | |

### Họp tháng và quý

| Mục | Mong đợi | Máy ra |
|---|---|---|
| Khách còn nợ · Nợ NCC · Tiền thu tháng · Tiền chi tháng · Tồn | 230.630.400 · 51.900.420 · 401.801.400 · 0 · 1.512.781.414,09 | giống |
| Tiền mặt tháng 11: thu · chi · cuối kỳ | 125.573.976 · 143.633.380 · −18.059.404 | giống |
| Tồn chậm luân chuyển: mặt hàng có tồn · lệch số lượng so Bin | 19 · 0 | 19 · 0 |
| Số đơn quý · doanh thu quý · lệnh đang chạy · bảo hành mở · chi phí sửa máy | 14 · 689.096.160 · 16 · 1 · 3.200.000 | giống |
| Doanh thu quý 4 theo mẫu tủ · theo kênh · cả năm | 2.055.758.400 (cả ba) | giống |
| Giao trễ: 6 dòng, số ngày trễ đúng · NCC giao trễ: 19 dòng đúng | — | đúng |
| Dừng máy: 2 phiếu, giờ | 11,33 | 11,33 |
| Workspace theo quyền: `kinhdoanh@`, `quandoc@` không thấy Họp tuần; `kho@` không thấy Họp tháng; `giamdoc@` đủ 7 liên kết; `ketoan@` đủ 5 thẻ | — | đúng |

## 4. Màn hình Lập cần tự bấm và chụp khi bảo vệ

Địa chỉ `http://localhost:8100`. Mật khẩu user mẫu: `USER_MAU_PASSWORD` trong `dev/.env`.

| # | User | Mở đâu | Thấy gì (chụp) |
|---|---|---|---|
| 1 | `ketoan@` | Thanh bên → "CKKLT Họp tuần" | 7 ô liên kết báo cáo, hai nhóm (tuổi nợ; số dư theo tuần) |
| 2 | `ketoan@` | "Khách nợ theo tuổi nợ", đặt Report Date = 23/11/2026 | 4 dòng: 2 hóa đơn Đại lý E (42.710.976 cột 0-30; 49.452.480 cột <0), THPT B 154.539.000, cọc Bệnh viện D −59.342.976; cột Customer Group |
| 3 | `ketoan@` | "Phải trả NCC theo tuổi nợ", Report Date = 23/11/2026 | Cửa hàng thủy lực 3.200.000 (0-30), NCC thép 33.200.420 (<0); tổng 36.400.420 |
| 4 | `ketoan@` | "Số dư công nợ khách theo kỳ", Từ ngày 16/11, Đến ngày 22/11 | Cột đầu kỳ, phát sinh, cuối kỳ từng khách (QL1) |
| 5 | `ketoan@` | "CKKLT Họp tháng" | 5 thẻ số (khách nợ, nợ NCC, thu, chi, tồn) |
| 6 | `ketoan@` | "Tiền mặt thu chi theo kỳ", 01/11–30/11 | Opening 0, hai phiếu thu, một phiếu chi, Closing −18.059.404 (giải thích: chưa có số dư tiền đầu kỳ) |
| 7 | `giamdoc@` | "CKKLT Tổng kết quý" | 5 thẻ số + 24 liên kết; mở "Doanh thu theo mẫu tủ" (3 mẫu), "Doanh thu theo kênh" (3 kênh), "Lãi đơn", "NCC giao trễ", "Bảo hành" |
| 8 | `giamdoc@` | Danh sách Dashboard → "CKKLT Tháng" và "CKKLT Tổng kết quý" | Thẻ số và biểu đồ cột theo tháng |
| 9 | `kinhdoanh@` | Thanh bên | Không có "Họp tuần", "Họp tháng"; mở thử báo cáo công nợ báo không có quyền |

## 5. Lệch giữa thiết kế và lúc dựng

| # | Thiết kế nói | Dựng thấy | Xử lý |
|---|---|---|---|
| L1 | `accounts_receivable` có cột đầu / cuối tuần (M1) | Không; chỉ có Invoiced / Paid / Outstanding | `trial_balance_for_party` |
| L2 | `cash_flow` cho tiền thu – chi tháng | Gián tiếp, ra số sai nghĩa (−166.125.084 so −18.059.404); tiền mặt âm vì chưa có số dư đầu kỳ | Sổ cái lọc tài khoản tiền; nhập số dư đầu kỳ là việc kế toán |
| L3 | Báo cáo tuổi nợ tính tới ngày báo cáo | Bộ lọc "Age as on" mặc định là **Today** nếu không gửi (UI mặc định Report Date) | Lưu sẵn "Report Date" trong báo cáo lưu sẵn; ghi trong thiết kế |
| L4 | Bản tóm tắt có cột chưa đến hạn | Bản tóm tắt không điền cột `<0`; phần chưa đến hạn = còn nợ − Total Amount Due | Dùng bản chi tiết khi cần |
| L5 | `sales_analytics` nhóm Item × Customer Group | Một chiều mỗi lần | Hai báo cáo lưu sẵn |
| L6 | `purchase_order_analysis` có cột trễ (M3) | Không | Query Report "CKKLT NCC giao trễ" |
| L7 | Workspace gắn module CKKLT | 403 với mọi user mẫu: Frappe chỉ cho workspace của module mà user có DocType đọc được, module CKKLT không có DocType | Workspace để trống module (xin Claude chính xem nếu muốn gắn module khác, ví dụ "Accounts") |
| L8 | `Sales Master Manager` xem được bảo hành | Chỉ có `Sales User`, `Maintenance User` đọc `Warranty Claim` | Custom DocPerm cho `Sales Manager` |
| L9 | K5 giao K8 `asset_maintenance` | `asset_maintenance` chỉ `System Manager` xem | Không gom; dùng báo cáo của K5 |

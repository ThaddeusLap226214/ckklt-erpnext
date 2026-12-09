# K5 — Triển khai và nghiệm thu (bước ⑦ Dựng, bước ⑧ Nghiệm thu)

Ngày làm: 09/12/2026 · nhánh `feat/trien-khai-k4-k3-k7` · site `ckklt.localhost` (ERPNext/Frappe v16.35.0).
Thiết kế gốc: `thiet-ke.md` (mục 3 bảng ③, mục 5 kịch bản, mục 6 quyết định). Nhật ký thao tác: `../../4-trien-khai/NhatKy_ThucHien.md` mục "09/12/2026 — Triển khai K5".
Mọi số trong kịch bản là **Giả định** của mô hình doanh nghiệp; số "máy ra" dưới đây là **đo thật** từ `scripts/1_ERPNext/trien_khai/k5_nghiem_thu.py` (kết quả thô: `k5_nghiem_thu_ket_qua.json`).

## 1. Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) | Trạng thái |
|---|---|---|
| Máy có trong hệ thống, mỗi máy gắn một trạm, **không khấu hao** (khấu hao chỉ ở MISA) | 15 `Asset` (M01–M15) đã Submit; tổng nguyên giá 6.543.400.000 = 6.603,4 tr − 4 bàn lắp 60 tr (`NguonLuc_ChiTiet.md` mục 2.1); 0 máy bật `calculate_depreciation`; 0 máy thiếu trạm; **0 dòng sổ cái** từ `Asset` (đếm `GL Entry` loại `Asset`) | Khớp |
| Lịch bảo trì tuần cho 5 máy chấn / đột, máy tự giao việc và tự sinh log | 5 `Asset Maintenance` (mỗi máy một bản); mỗi máy 1 log hạn 07/11 chu kỳ Weekly; 5 `ToDo` mở của `baotri1@`, `baotri1@` tự thấy 5 việc | Khớp |
| Bảo trì thứ Bảy 07/11 làm xong, có nhật ký, hạn kế tiếp tự đẩy | `baotri1@` hoàn thành và Submit 5 log; `MC-CH30-02` ghi "kêu nhẹ khi gập nếp dài"; hạn kế tiếp 14/11 (= 07/11 + 7), log 14/11 tự sinh và bị đánh dấu **Overdue** (hôm nay 09/12) | Khớp |
| Máy hỏng: báo, giao việc, sửa, ghi giờ dừng liền | `ACC-ASR-2026-00001`: quản đốc lập nháp (máy tự sang "Out of Order"), giao `baotri1@`; sửa xong → "Completed", Submit; ô `downtime` = **20,83 giờ** (20 giờ 50) | Khớp |
| Phụ tùng mua ngoài đi vào chi phí sửa, không vốn hóa | Hóa đơn `ACC-PINV-2026-00010` (3.200.000, NCC không cần đơn mua, hàng dịch vụ không kho) chọn vào yêu cầu sửa: `repair_cost` = `total_repair_cost` = 3.200.000; `capitalize_repair_cost` = 0; 0 dòng sổ cái từ yêu cầu sửa; nguyên giá máy vẫn 450.000.000; tạm ứng 3.500.000 − 3.200.000 = 300.000 | Khớp |
| Giờ dừng trong giờ làm trừ vào năng lực K2 (một người ghi, không trừ hai lần) | `Downtime Entry` `DT-00001` (470) + `DT-00002` (210) = **680 phút** (K2 dựng trước; K5 nhận lại, ghi mã máy + số yêu cầu sửa vào `remarks`); báo cáo K2 trạm Chấn tuần 46: Dừng máy 680, Khả dụng 11.772, Trống = Khả dụng − Đã xếp − 680 | Khớp (số mong đợi thiết kế cũ 15.660 / 4,34% đã tính lại, L3) |
| Không phá K2 và K7 | 10 `Workstation`: giờ hiệu dụng, số máy, chi phí giờ so lúc bắt đầu = không đổi (đối chiếu với số đọc trước khi dựng K5; Chấn CNC 171.305 đ/giờ); K2: báo cáo năng lực vẫn đọc 680 | Khớp |
| Phân quyền: kế toán sửa trạm; bảo trì tạo / sửa yêu cầu sửa, xem tài sản | `ketoan@` sửa được `Workstation`, `kinhdoanh@` không; `kinhdoanh@` không tạo được yêu cầu sửa; `baotri1@` đọc được `Asset`, ghi được việc đã làm + giờ giao máy | Khớp, có **một chỗ lệch thiết kế** (L2: ai chọn hóa đơn) |
| Báo cáo sửa chữa theo máy; bảo trì định kỳ theo máy | "CKKLT Sửa chữa theo máy": dòng `ACC-ASR-2026-00001` (máy, trạm Chấn CNC, "20.83 Hrs", 3.200.000); "CKKLT Bảo trì định kỳ theo máy": 5 máy, mỗi máy đã làm 1, quá hạn 1, hạn chờ 14/11 | Khớp |

**Chỗ còn nghi**
1. Chưa bấm trên giao diện (form), chỉ chạy REST bằng user mẫu: quyền và logic máy chủ kiểm thật; nút hiện / ẩn, bố cục báo cáo, ô tự điền thuế khi lập hóa đơn mua chưa chụp (mục 4).
2. **Hóa đơn phụ tùng lập bằng REST không có thuế.** Khi kế toán lập trên form, mẫu thuế mua mặc định (VAT 10% do K4 đặt) sẽ tự điền và hóa đơn thành 3.520.000 nếu giữ đơn giá 3.200.000; muốn khớp 300.000 hoàn ứng thì nhập đơn giá 2.909.091 hoặc xóa dòng thuế. Chưa chốt hóa đơn thật 3.200.000 đã gồm VAT hay chưa (Giả định kịch bản).
3. **Nguyên giá, ngày mua** của 15 máy: nguyên giá Giả định G10, G11; ngày mua 01/01/2022 Giả định (doanh nghiệp chạy 4 năm), không có nguồn chính xác. Không ảnh hưởng số nào ở K5 (khấu hao tắt).
4. **"13/13 thứ Bảy"** (cuối quý) chỉ đo được bằng phép đếm lịch (13; 5 máy × 13 = 65), không đo trên máy: ERPNext chỉ giữ **một** log chờ làm mỗi lần, kỳ sau chỉ sinh khi kỳ trước Submit (L1). Cuối quý thật mới đếm được trên báo cáo.
5. **Cách trừ năng lực** 680 phút treo tường (14:10 → 22:00, 07:30 → 11:00) vào Khả dụng hiệu dụng (654 phút/ngày) là cách K2 đã chốt; hiệu dụng ≈ 75% của giờ treo tường nên trừ nhẹ hơn thực tế một chút khi quy đổi (L3). Cần Claude chính xác nhận.
6. Đã dựng 15 máy với mã máy **do tôi đặt** theo mẫu `MC-CH30-02` (cắt `MC-CAT-01`, đột `MC-DOT-01/02`, chấn 110 t `MC-CH110-01`, chấn 30 t `MC-CH30-01/02`, hàn điểm `MC-HD-01/02`, MIG `MC-MIG-01..03`, phosphat `MC-PHOS-01`, sơn `MC-SON-01/02`, lò `MC-LO-01`); chỉ `MC-CH30-02` có trong tài liệu gốc.

## 2. Dòng thiết kế ③ → đã dựng gì → nằm ở đâu

Mức xây: Có sẵn · Thêm trường · Cấu hình · Code. Nơi: **fixture** = tạo trên site, Claude chính xuất bằng `export-fixtures` · **script** = `scripts/1_ERPNext/trien_khai/` dựng lại từ site sạch.

| Dòng ③ | Đã dựng gì | Nằm ở đâu | Mức |
|---|---|---|---|
| C1 #1 | Dùng nguyên `Workstation` 10 trạm (K2/MVP đã nạp); chưa sửa | — | Có sẵn |
| C1 #2 | `Location` "Xưởng CKKLT"; `Item Group` "Máy sản xuất"; `Asset Category` "Máy sản xuất" (**`non_depreciable_category` = 1**, tài khoản tài sản cố định `Plants and Machineries`); 9 `Item` loại máy (`is_fixed_asset` = 1, không kho) | script `k5_du_lieu.py` (hàm `nen`) | Có sẵn (dữ liệu) |
| C1 #3 | `Custom Field` `Asset.ckklt_tram` (Link `Workstation`, hiện ở danh sách, lọc nhanh); 15 `Asset` loại **Existing Asset**, `calculate_depreciation` = 0, Submit, `maintenance_required` = 1 cho 5 máy có lịch | fixture (`Custom Field`) + script `k5_du_lieu.py` (hàm `tai_san`) | Thêm trường |
| C1 #4 | Báo cáo có sẵn "Fixed Asset Register": mở bằng Administrator, lọc Date Range 2022 → 2026, ra 15 máy + dòng tổng; chưa đối chiếu với bảng khấu hao MISA thật (K9) | — | Có sẵn |
| C1 #5 | Dùng ô `Workstation.disabled` có sẵn; chưa cần dùng | — | Có sẵn |
| C2 #1 | Dùng nguyên `workstation_costs` (K2/K7 đã nạp, 6 khoản) | — | Có sẵn |
| C2 #2 | `Custom DocPerm` `Workstation`: Accounts Manager đọc, sửa | fixture (`Custom DocPerm`) | Cấu hình |
| C3 #1 | 2 `User` mẫu `baotri1@`, `baotri2@` (`Manufacturing User`); `Asset Maintenance Team` "Đội bảo trì cơ–điện" (quản lý `quandoc@`, 2 thành viên) | script `k5_du_lieu.py` (hàm `nguoi_bao_tri`) | Có sẵn (dữ liệu) |
| C3 #2 | 5 `Asset Maintenance` (đột 1, 2; chấn 110 t, 30 t số 1, số 2): "Kiểm dầu, bôi trơn, kiểm dao", Preventive, **Weekly**, `start_date` 31/10/2026, giao `baotri1@` | script `k5_du_lieu.py` (hàm `lich_bao_tri`) | Có sẵn (dữ liệu) |
| C3 #3, #4 | Dùng nguyên `Asset Maintenance Log` (Planned / Completed / Overdue tự đặt) | — | Có sẵn |
| C3 #5 | Query Report "CKKLT Bảo trì định kỳ theo máy" (mỗi máy: đã làm, quá hạn, lần làm gần nhất, hạn đang chờ). **Báo cáo chuẩn "Asset Maintenance" chỉ mở cho System Manager** nên không dùng | fixture (`Report`) | Code |
| C4 #1, #2 | Dùng nguyên `Asset Repair` + nút "Assign to" (`ToDo`) | — | Có sẵn |
| C4 #3 | `Custom DocPerm`: `Asset Repair` cho `Manufacturing User` (đọc, sửa, tạo, nộp) **và `Accounts User` (đọc, sửa, nộp — thêm so thiết kế, L2)**; `Asset` cho `Manufacturing User` (đọc) | fixture (`Custom DocPerm`) | Cấu hình |
| C5 #1 | Dùng nguyên: `actions_performed`, `completion_date` → `downtime` tự tính | — | Có sẵn |
| C5 #2 | `Item` dịch vụ `DV-PHU-TUNG-MAY` "Phụ tùng sửa máy" (không kho); `Supplier` "Cửa hàng thủy lực (mẫu)" đi qua Workflow duyệt NCC của K4, bật `allow_purchase_invoice_creation_without_purchase_order` (việc K4 để lại, M4) | script `k5_du_lieu.py` (hàm `phu_tung`) | Có sẵn (dữ liệu) |
| C5 #3 | Dùng nguyên bảng `stock_items`; **chưa chạy** (kịch bản 12/11 không dùng phụ tùng kho) | — | Có sẵn |
| C5 #4 | Dùng nguyên `Downtime Entry` (2 dòng do K2 dựng; K5 sửa `remarks`) | — | Có sẵn |
| C5 #5 | Dùng nguyên: Completed → Submit, `capitalize_repair_cost` giữ 0 | — | Có sẵn |
| C5 #6 | Query Report "CKKLT Sửa chữa theo máy" (máy, trạm, lúc hỏng, lúc giao, dừng liền, tiền phụ tùng, phụ tùng kho, tổng chi phí; **không** phải Report view như thiết kế vì cần nối `Asset` lấy trạm) | fixture (`Report`) | Code |

### 2.1 Cấu hình đã tạo trên site (danh sách để xuất fixtures)

Custom Field **1** (`Asset-ckklt_tram`) · Custom DocPerm (Permission Manager chép cả quyền chuẩn của DocType khi thêm vai trò đầu tiên): `Workstation` 3 dòng (Accounts Manager mới; Manufacturing User, CKKLT Tổ trưởng đã có từ trước), `Asset Repair` 4 dòng (Quality Manager, Manufacturing Manager, **Manufacturing User**, **Accounts User**), `Asset` 3 dòng (Quality Manager, Accounts User, **Manufacturing User**) · Report (Query, module CKKLT) **2**: "CKKLT Sửa chữa theo máy", "CKKLT Bảo trì định kỳ theo máy". Không thêm Role, Workflow, Property Setter, Notification, hook. Dữ liệu **không** vào fixtures (script): `Location`, `Item Group`, `Asset Category`, 10 `Item` (9 loại máy + `DV-PHU-TUNG-MAY`), 15 `Asset` (`ACC-ASS-2026-00001` → `…00015`, `MC-CH30-02` = `…00006`), 2 `User`, `Asset Maintenance Team`, 5 `Asset Maintenance`, `Supplier` "Cửa hàng thủy lực (mẫu)".

## 3. Kết quả nghiệm thu

Ngày chứng từ theo kịch bản tháng 11/2026 (hỏng 12/11 14:10, giao 13/11 11:00, bảo trì 07/11); chứng từ ghi ngày 09/12. Đăng nhập đúng user: `quandoc@`, `baotri1@`, `ketoan@`, `kinhdoanh@`; Administrator chỉ để đọc đối chiếu. Thay: thợ không có tài khoản → quản đốc lập yêu cầu sửa (thiết kế C4.1); mua hàng K4 → hóa đơn thử của kế toán.
Tổng: **56/56 mục khớp**.

### A — Bảo trì thứ Bảy 07/11 (C1, C3)

| Mục | Mong đợi (tính tay) | Máy ra | Khớp? |
|---|---|---|---|
| Số `Asset` đã Submit | 15 (M01–M15) | 15 | Khớp |
| Tổng nguyên giá | 6.543.400.000 | 6.543.400.000 | Khớp |
| `Asset` bật khấu hao · thiếu trạm | 0 · 0 | 0 · 0 | Khớp |
| `MC-CH30-02`: trạm · nguyên giá | Chấn CNC · 450.000.000 | Chấn CNC · 450.000.000 | Khớp |
| Bút toán sổ cái do `Asset` | 0 | 0 | Khớp |
| Số `Asset Maintenance` · log chờ hạn 07/11, Weekly | 5 · 5 | 5 · 5 | Khớp |
| `ToDo` của `baotri1@` (bản thân thấy) | 5 · 5 | 5 · 5 | Khớp |
| `baotri1@` đọc được `Asset` | có | có | Khớp |
| Log hạn 07/11 đã Completed + Submit | 5 | 5 | Khớp |
| Nhật ký `MC-CH30-02` ghi "kêu nhẹ khi gập nếp dài" | có | có (`ACC-AML-2026-00005`) | Khớp |
| Hạn kế tiếp = 07/11 + 7 ngày | 14/11/2026 | 14/11/2026 | Khớp |
| Lần hoàn thành ghi vào lịch | 07/11/2026 | 07/11/2026 | Khớp |
| Log mới tự sinh: số lượng · hạn | 1 · 14/11 | 1 · 14/11 | Khớp |
| Log hạn 14/11, hôm nay 09/12: trạng thái | Overdue | Overdue | Khớp |
| Số thứ Bảy Quý IV (03/10 → 26/12), đếm lịch | 13 | 13 | Khớp (phép đếm, không phải máy — chỗ còn nghi 4) |
| 5 máy × 13 | 65 | 65 | Khớp (cùng phép đếm) |
| Báo cáo "Bảo trì định kỳ theo máy": số máy · đã làm / quá hạn / hạn chờ | 5 · 1/1/14-11 | 5 · 1/1/14-11 | Khớp |

### B — Máy chấn 30 t số 2 hỏng 12/11 (C4, C5 → K2)

Chứng từ: yêu cầu sửa `ACC-ASR-2026-00001`, hóa đơn `ACC-PINV-2026-00010`, `Downtime Entry` `DT-00001`, `DT-00002`.

| Mục | Mong đợi (tính tay) | Máy ra | Khớp? |
|---|---|---|---|
| Yêu cầu sửa nháp: trạng thái · máy sang trạng thái | Pending · Out of Order | Pending · Out of Order | Khớp |
| `baotri1@` tự thấy việc giao | 1 | 1 | Khớp |
| Hóa đơn phụ tùng: tổng · đã Submit | 3.200.000 · 1 | 3.200.000 · 1 | Khớp |
| `baotri1@` chọn hóa đơn vào yêu cầu sửa | bị chặn | bị chặn (thiếu quyền đọc `Purchase Invoice`) | Khớp — **lệch thiết kế, L2** |
| `repair_cost`, `total_repair_cost` | 3.200.000 · 3.200.000 | 3.200.000 · 3.200.000 | Khớp |
| `Downtime Entry` 12–13/11 (K2 đã dựng) | 2 dòng | 2 dòng | Khớp |
| Phút mất 12/11 (22:00 − 14:10) | 470 | 470 | Khớp |
| Phút mất 13/11 (11:00 − 07:30) | 210 | 210 | Khớp |
| Σ `Downtime Entry` | 680 | 680 | Khớp |
| Đối chiếu: 1.250 phút liền − đêm 570 | 680 | 680 | Khớp |
| Giờ dừng liền (ô `downtime`) | 20,83 | 20,83 ("20.83 Hrs") | Khớp |
| Máy sau khi Submit yêu cầu sửa | Submitted | Submitted | Khớp |
| Yêu cầu sửa: docstatus · trạng thái · vốn hóa | 1 · Completed · 0 | 1 · Completed · 0 | Khớp |
| Bút toán sổ cái từ yêu cầu sửa · nguyên giá máy | 0 · 450.000.000 | 0 · 450.000.000 | Khớp |
| Hoàn ứng = 3.500.000 − 3.200.000 | 300.000 | 300.000 | Khớp |
| Khả dụng trạm Chấn tuần 46 = 6 ngày × 3 máy × 654 phút | **11.772** | 11.772 | Khớp |
| Dừng máy (cột K2) | 680 | 680 | Khớp |
| Khả dụng còn lại sau trừ dừng máy | 11.092 | 11.092 | Khớp |
| Năng lực trạm giảm = 680 ÷ 11.772 | **5,78%** | 5,78% | Khớp |
| Quy ra tủ 6N ở chấn (680 ÷ 24) | 28,3 | 28,3 | Khớp |
| Trống = Khả dụng − Đã xếp − Chưa lệnh − 680 | 10.294 | 10.294 | Khớp |
| Báo cáo "Sửa chữa theo máy": máy · trạm · dừng liền · chi phí | `ACC-ASS-2026-00006` · Chấn CNC · 20.83 Hrs · 3.200.000 | giống | Khớp |

### C — Quyền và `Workstation` không đổi

| Mục | Mong đợi | Máy ra | Khớp? |
|---|---|---|---|
| `ketoan@` sửa được `Workstation` · `kinhdoanh@` không | có · không | có · không | Khớp |
| `kinhdoanh@` tạo yêu cầu sửa | bị chặn | bị chặn | Khớp |
| Quản đốc lập (owner) · bảo trì ghi việc đã làm + giờ giao | có · có | có · có | Khớp |
| Người nộp yêu cầu sửa có hóa đơn | `ketoan@` | `ketoan@` | Khớp |
| 10 `Workstation`: giờ hiệu dụng, chi phí giờ, số máy không đổi | 0 chỗ đổi | 0 | Khớp |
| Chi phí giờ Chấn CNC | 171.305 | 171.305 | Khớp |

## 4. Màn hình Lập cần tự bấm và chụp khi bảo vệ

Địa chỉ `http://localhost:8100`. Mật khẩu user mẫu (kể cả `baotri1@`, `baotri2@`): `USER_MAU_PASSWORD` trong `dev/.env`.

| # | User | Mở đâu | Thấy gì (chụp) |
|---|---|---|---|
| 1 | `ketoan@` | Danh sách `Asset` | 15 máy, cột **Trạm sản xuất (CKKLT)**; mở `MC-CH30-02`: Trạm Chấn CNC, nguyên giá 450.000.000, **không** có mục khấu hao |
| 2 | Quản trị | Báo cáo `Fixed Asset Register` (Date Range 01/01/2022 → 31/12/2026) | 15 máy, tổng 6.543.400.000 |
| 3 | `baotri1@` | Trang chủ → việc của tôi (`ToDo`) | 5 việc "Kiểm dầu, bôi trơn, kiểm dao" |
| 4 | `baotri1@` | `Asset Maintenance Log` `ACC-AML-2026-00005` | Completed, 07/11, ghi "kêu nhẹ khi gập nếp dài" |
| 5 | `quandoc@` | Báo cáo "CKKLT Bảo trì định kỳ theo máy" | 5 máy: đã làm 1, quá hạn 1, hạn chờ 14/11 |
| 6 | `quandoc@` | `Asset Repair` `ACC-ASR-2026-00001` | Máy `MC-CH30-02`, lúc hỏng 12/11 14:10, giao 13/11 11:00, **Downtime 20.83 Hrs**, hóa đơn 3.200.000, Completed |
| 7 | `ketoan@` | Hóa đơn mua `ACC-PINV-2026-00010` | NCC "Cửa hàng thủy lực (mẫu)", 1 dòng "Phụ tùng sửa máy" 3.200.000 |
| 8 | `quandoc@` | `Downtime Entry` `DT-00001`, `DT-00002` | 470 và 210 phút, trạm Chấn CNC, remark có mã máy + số yêu cầu sửa |
| 9 | `quandoc@` | Báo cáo "CKKLT Năng lực còn trống theo tuần", Chấn CNC, 09/11 → 15/11/2026 | Khả dụng 11.772, **Dừng máy 680** |
| 10 | `quandoc@` | Báo cáo "CKKLT Sửa chữa theo máy" | 1 dòng: 20.83 Hrs, 3.200.000 |
| 11 | `ketoan@` | `Workstation` Chấn CNC | Sửa được (`kinhdoanh@` sửa bị chặn — đã kiểm bằng REST, chưa chụp) |
| 12 | Quản trị | `Custom DocPerm` lọc `Asset Repair` | 4 dòng (Quality Manager, Manufacturing Manager, Manufacturing User, Accounts User) |

Khi lập lại hóa đơn mua trên form (màn 7) nhớ chỗ còn nghi 2 (thuế mua tự điền).

## 5. Lệch so với thiết kế và lý do

| # | Thiết kế | Thực tế dựng | Lý do |
|---|---|---|---|
| L1 | Kịch bản A: `start_date` = T7 03/10/2026; "log hạn 07/11"; cuối quý "13/13 = 65" | `start_date` = **31/10/2026**; hạn đầu 07/11; 13 và 65 chỉ là phép đếm lịch | `calculate_next_due_date` cho hạn đầu = `start_date` + 7 ngày; để log đầu hạn 07/11 phải bắt đầu 31/10. ERPNext chỉ giữ một log chờ làm mỗi lần (làm xong kỳ trước mới sinh kỳ sau, `asset_maintenance.py:update_maintenance_log`) nên không có 13 log cùng lúc. Đã sửa thiết kế |
| L2 | C5 #2: "Accounts User (hóa đơn) · Manufacturing User (chọn)" — bảo trì chọn hóa đơn vào yêu cầu sửa | **Kế toán** chọn hóa đơn, đổi Completed, Submit; bảo trì ghi việc đã làm + giờ giao máy. Thêm `Custom DocPerm` `Asset Repair` cho `Accounts User` (đọc, sửa, nộp) | `asset_repair.py:get_unallocated_repair_cost` gọi `frappe.has_permission("Purchase Invoice", "read", …, throw=True)` mỗi lần lưu có hóa đơn; `baotri1@` không đọc được hóa đơn mua (PermissionError, đã thử). Không cấp đọc `Purchase Invoice` cho bảo trì để khỏi lộ hóa đơn NCC. Hệ quả: khi yêu cầu sửa đã có hóa đơn, ai đọc được hóa đơn mới lưu / nộp được. Sửa không có phụ tùng mua ngoài thì bảo trì tự Completed + Submit (cấu hình có, **chưa chạy thử**) |
| L3 | Kịch bản B: khả dụng 15.660, giảm 4,34% (giờ treo tường 14,5 giờ) | 11.772 và **5,78%** (giờ hiệu dụng K2 A5: 654 phút/ngày/máy; 28,3 tủ không đổi) | Thiết kế mục 6 đã dặn tính lại. `Downtime Entry` vẫn ghi phút treo tường (470 + 210) như K2 đã chốt; khung hiệu dụng của Chấn CNC là 07:30 → 18:24:30 nên 14:10 → 22:00 vượt khung. Số 680 trừ vào năng lực hiệu dụng là cách K2 chốt; chỗ còn nghi 5 |
| L4 | C5 #4: quản đốc ghi hai dòng `Downtime Entry` | K2 đã dựng `DT-00001/2` (cùng giờ); K5 **nhận lại**, chỉ sửa `remarks` | Ghi thêm hai dòng thì K2 trừ 1.360 phút (hai lần, M3). Chuyển người ghi sang quản đốc là quyết định đã có (K5 mục 6); nhân viên thử "Thợ máy chấn (K2 thử)" vẫn là `operator` — thay khi có Frappe HR |
| L5 | C1 #3: "`is_existing_asset` = 1 (kiểm khi dựng)" | `asset_type` = "Existing Asset" (v16 không còn ô `is_existing_asset`); thêm `Asset Category` **`non_depreciable_category` = 1** | Đã kiểm: Existing Asset bỏ qua kiểm nguyên giá = giá trị mua; cờ không khấu hao của loại tài sản chặn bật khấu hao nhầm (`asset.py:validate_category`). Tài khoản cố định `Plants and Machineries` bắt buộc trong loại tài sản |
| L6 | C3 #5: báo cáo "Asset Maintenance" có sẵn, Manufacturing User mở | Dùng Query Report mới "CKKLT Bảo trì định kỳ theo máy" | Báo cáo chuẩn chỉ cho System Manager (`quandoc@` bị "không có quyền"); thêm vai trò vào báo cáo chuẩn là sửa dữ liệu chuẩn |
| L7 | C5 #6: Report view lưu | Query Report | Cần nối `Asset` lấy trạm |
| L8 | Mục 4: thợ báo qua quản đốc (Đ8) | Không tạo tài khoản thợ; tạo `baotri1@`, `baotri2@` | Thiết kế C3 #1 cần tài khoản người dùng cho hai người bảo trì |
| L9 | Log hạn 07/11 trạng thái "Planned" | Sinh ra đã **Overdue** | Hôm nay 09/12: `Asset Maintenance Log.validate` đánh dấu Overdue khi `due_date` đã qua; cho phép Completed với `completion_date` trong quá khứ |

## 6. Chưa làm / việc còn lại

| Việc | Ai | Ghi chú |
|---|---|---|
| Xuất fixtures (danh sách ở 2.1) | Claude chính | K5 không chạy `export-fixtures` |
| Chụp 12 màn hình ở mục 4; lập hóa đơn phụ tùng trên form (thuế mua tự điền) | Lập | Chỗ còn nghi 2 |
| Đ5 hook tự sinh `Downtime Entry` khi nộp yêu cầu sửa | Sau này | Đề xuất hoãn (thiết kế Đ5); hiện nhập hai nơi |
| Đ7 giờ dừng của bảo trì thứ Bảy | Sau này | Kịch bản không ghi; `stop_reason` không có "bảo trì có kế hoạch" |
| C1 #4 đối chiếu `Fixed Asset Register` với bảng khấu hao MISA | Kế toán, K9 | Báo cáo mở được, chưa có số MISA để so |
| Sửa không phụ tùng mua ngoài: bảo trì tự Completed + Submit | Nghiệm thu bổ sung | Cấu hình đã có, chưa chạy |
| Phụ tùng lấy từ kho (`stock_items`, nối K3) | Sau này | Kịch bản không dùng |
| Bảo trì định kỳ cho cắt, hàn, phosphat, sơn, lò | Chờ SX8 thật của bảo trì | Đ2: không bịa lịch |
| Thay nhân viên thử, hóa đơn thử bằng dữ liệu thật khi có Frappe HR / K4 | K6, K4 | Chứng từ thử remark "K5" |

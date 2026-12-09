# Fit-gap thô — ERPNext có gì, xưởng cần gì (bước 2 của `../3-module/README.md`)

Claude làm 09/12/2026. Lời thầy (ghi chú 10/11, tin 80–90%): "liệt kê tất cả module lõi của ERPNext, cái nào có thì dùng, không có thì tính cách tạo hoặc đi thuê".
Đầu vào: `ERPNext_ModuleLoi.md` (21 module, đếm từ mã v16.35.0) · `KienTruc_TongThe.md` mục 5.1 (mỗi khối chạy bằng gì, 27/10) · bảng phân rã 10 khối `../3-module/K*/thiet-ke.md` mục ① (Lập duyệt 09/12).
Tầng **thô** = cấp module / việc con; tầng **tinh** (trường, Workflow, quyền) làm ở bước ③ từng khối.

**Mức xây** (thứ tự ưu tiên): `Có sẵn` · `Thêm trường` (Custom Field, Property Setter — không mã) · `Cấu hình` (Workflow, Notification, quyền, báo cáo, Server/Client Script — mã ngắn lưu trong CSDL) ·
`Code` (mã trong app `ckklt`). Mức `Thêm trường` / `Cấu hình` xuất `fixtures` vào app để dựng lại được.

## A. 21 module ERPNext + Frappe HR → dùng / bỏ / vì sao

| Module | Quyết định | Dùng cho | Vì sao |
|---|---|---|---|
| Selling — Bán hàng | **Dùng** | K1 | Khách, báo giá, đơn bán đúng luồng bán của xưởng |
| Buying — Mua hàng | **Dùng một phần** | K4 | Dùng NCC, đơn mua. Bỏ hỏi giá NCC (`Request for Quotation`, `Supplier Quotation`): xưởng có 4 NCC quen, hỏi giá qua Zalo (`BoChungTu.md` ND2) — thêm bước là "cấn" |
| Stock — Kho | **Dùng** | K3, K4 (đề nghị mua), K7 (mẫu tủ, bảng giá) | Mọi nhập / xuất / tồn / kiểm kê / kiểm nghiệm / xuất giao / chuyến xe |
| Manufacturing — Sản xuất | **Dùng** | K2, K5 (trạm, giờ dừng), K7 (định mức) | Định mức 3 cấp, kế hoạch, lệnh, phiếu công đoạn |
| Accounts — Kế toán | **Dùng một phần** | K1, K4 (hóa đơn, thu / trả, công nợ) | Cần hóa đơn bán / mua, phiếu thu chi để có công nợ theo khách / NCC. **Không** dùng làm sổ sách, thuế — ERPNext không có hệ thống tài khoản, hóa đơn điện tử Việt Nam (module Regional chỉ Nam Phi, UAE) → MISA giữ bản chính (K9) |
| Projects — Dự án | **Dùng một phần** | K7.C5 lãi thực | `Project` gắn đơn bán gom chi phí của đơn (đã chạy 04/12). Việc (`Task`), bảng giờ (`Timesheet`): chờ kiểm ở câu tăng ca (H3) |
| Assets — Tài sản | **Dùng** (chờ kiểm chi tiết) | K5 | Bảo trì, sửa máy của xưởng; khấu hao chính thức vẫn ở MISA |
| Support — Hỗ trợ khách | **Dùng một phần** | K1.C11, K2.C7 | Chỉ yêu cầu bảo hành (`Warranty Claim`). Bỏ phiếu hỗ trợ, SLA — xưởng không có bộ phận chăm sóc khách |
| CRM | **Bỏ** | — | Yêu cầu khách (~6/ngày, qua Zalo) ghi thẳng thành báo giá nháp; khách tiềm năng, cơ hội là thêm 1–2 màn hình mà kinh doanh thật không làm. Hợp đồng ký = tệp đính kèm đơn bán |
| Quality Management | **Bỏ** | — | Kiểm nghiệm vật tư dùng `Quality Inspection` của Stock là đủ; xưởng không có hệ thống ISO |
| Maintenance | **Bỏ** | — | Bảo trì **cho khách** (`maintenance_schedule.json` có trường `customer`) — máy xưởng dùng Assets |
| Subcontracting — Gia công ngoài | **Bỏ** | — | Hồ sơ không có khâu thuê ngoài gia công (73 giấy tờ không có giấy nào) |
| Setup — Thiết lập | **Dùng** | mọi khối | Công ty, đơn vị tính, nhóm khách / hàng, `Employee`, xe `Vehicle`, lái xe `Driver` |
| Utilities, Portal, Communication, Telephony, Bulk Transaction, EDI, ERPNext Integrations | **Bỏ** | — | Công cụ phụ / tích hợp nước ngoài (Plaid Mỹ, tổng đài) — xưởng không có nhu cầu |
| Regional | **Bỏ** | — | Chỉ thuế Nam Phi, UAE |
| Frappe HR — HR, Payroll | **Dùng** (chờ kiểm cài được cạnh ERPNext 16.35.0) | K6 | Chấm công, ca, phép, tăng ca, lương — ERPNext lõi chỉ có `Employee` |

**Tự xây / bên ngoài:** K9 (xuất Excel cho MISA — `Code` nhỏ trong app, đã có báo cáo Excel 04/12) · K10 RAG (`Code` + dịch vụ AI — Kim, Tuấn Anh, PR #3).

## B. Khối → việc con → DocType chính, mức xây (thô)

Đường dẫn bằng chứng tính từ `ma-nguon-doc/` (ngoài repo): `E/` = `erpnext/erpnext/`, `H/` = `hrms/hrms/`, `F/` = `frappe/frappe/`. Kiểm 09/12 (agent chỉ đọc + Claude rà).

| Khối | Việc con → DocType chính | Mức | Chỗ không có sẵn |
|---|---|---|---|
| K1 | C1 `Customer` (nhóm, hạn mức `credit_limits`) · C2–C3 `Quotation` (nháp = ghi yêu cầu) · C4 Workflow duyệt báo giá · C5 `Sales Order` + giữ hàng `Stock Reservation Entry` · C6–C7 kiểm hạn mức có sẵn (`E/selling/doctype/customer/customer.py:619`, vai trò vượt `credit_controller`) · C8 `Sales Invoice` · C9 `Payment Entry` · C10 báo cáo phải thu · C11 `Warranty Claim` | Có sẵn + Cấu hình | Giữ **hàng chưa làm** (C5): chỉ giữ được tồn có thật (`stock_reservation_entry.py:577`) · bảo hành không có link hóa đơn (tủ không theo serial) → `Thêm trường` |
| K2 | C1 `Production Plan` · C2 `Work Order` (có `sales_order`) · C3 `Job Card` theo trạm · C4 `Job Card` (giờ, số lượng) · C5 ghi chú cuối ca trên `Job Card` · C6 `Stock Entry` loại lĩnh theo `Work Order` · C7 phiếu công đoạn sửa (corrective `Job Card`) — sửa 09/12 theo ③ K2 | Có sẵn | "Phần năng lực còn trống theo tuần" (C1): có xếp lịch theo công suất (`manufacturing_settings.json:73` `capacity_planning_for_days`) nhưng không có báo cáo giờ trống theo tuần → `Cấu hình` (báo cáo) |
| K3 | C1 `Item`, `Warehouse` · C2 `Purchase Receipt` · C3 `Quality Inspection` · C4 `Stock Entry` (Material Transfer for Manufacture) · C5 `Stock Entry` (Manufacture) · C6 sổ kho, tồn có sẵn · C7 `Stock Reconciliation` · C8–C10 `Delivery Trip` + `Vehicle`, `Driver` · C9 `Delivery Note` | Có sẵn | Phí chuyến không có trường trên `Delivery Trip` → xe thuê đi qua `Purchase Invoice` gắn `project` (có sẵn, `purchase_invoice_item.json:515`); phí xe công ty → `Thêm trường` |
| K4 | C1 `Supplier` · C2 `Material Request` · C3 `Purchase Order` · C4 Workflow duyệt đơn mua · C5 `Purchase Invoice` (khớp đơn – phiếu nhập có sẵn) · C6 `Payment Entry`, báo cáo phải trả | Có sẵn + Cấu hình | Quy tắc "đặt đúng lượng xuất tuần trước" không có (`E/stock/reorder_item.py:64-67` chỉ có mức đặt lại cố định) |
| K5 | C1 `Workstation` + `Asset` · C2 `Workstation` bảng `workstation_costs` (chi phí giờ theo thành phần, `workstation.json:215`) · C3 `Asset Maintenance` → `Asset Maintenance Log` · C4–C5 `Asset Repair` (giờ dừng `downtime`, phụ tùng, chi phí) + `Downtime Entry` (giờ dừng theo trạm) | Có sẵn | `Workstation` không nối `Asset` (đã grep) → `Thêm trường` để giờ dừng của máy về đúng trạm |
| K6 | Frappe HR: C1 `Employee` · C2 tuyển dụng (`Job Applicant`) · C3 `Employee Checkin` (API `add_log_based_on_employee_field`, `H/hr/doctype/employee_checkin/employee_checkin.py:133`) · C4 `Leave Application` · C5 `Overtime Slip` · C7 `Attendance` · C8 `Salary Slip`, `Payroll Entry` · C9 `Employee Separation` + nhắc hạn bằng `Notification` "Days Before" (`F/email/doctype/notification/notification.json:140`) · C10 `Appraisal` | Có sẵn + Cấu hình | **Trần 40 giờ/tháng, 200 giờ/năm (C6) không có** — chỉ có trần theo ngày (`overtime_type.json:53`) → `Cấu hình` (Server Script kiểm khi lưu) hoặc `Code` |
| K7 | C1 `BOM` 3 cấp · C2 giá thành từ `BOM` + `Workstation` · C3 `Price List`, `Item Price` · C4 lãi dự kiến trên `Quotation` · C5 `Project` gắn đơn (`project.py:305-312` `gross_margin`) | Có sẵn + Thêm trường (đã dựng 04/12) | Báo cáo "Lãi đơn" riêng vì `gross_margin` chưa trừ chi phí chung (đã làm 04/12) |
| K8 | Báo cáo có sẵn (phải thu / phải trả theo tuổi nợ, tồn kho, sản xuất) + Report Builder | Có sẵn + Cấu hình | Báo cáo quý gộp (C3) → `Cấu hình` |
| K9 | Xuất Excel từ báo cáo (đã có 04/12) · ô số hóa đơn điện tử trên `Sales Invoice` | Thêm trường + Code nhỏ | MISA SME có "Nhập khẩu từ Excel" cho chứng từ ([helpsme.misa.vn 2026](https://helpsme.misa.vn/2026/kb/html_10050000)); **từng loại** (hóa đơn bán, phiếu kho, bảng lương) chưa xác nhận → **Giả định** |
| K10 | `Tai Lieu Xuong`, `Doan Tai Lieu` (DocType mới của nhóm, PR #3) + trang tra cứu | Code + dịch vụ AI | — |

## C. Các chỗ "chưa kiểm" cũ (mục 5.1, 27/10) → kết quả 09/12

| Chỗ (27/10) | Kết quả | Quyết định (Claude quyết 09/12 — chờ xét lại khi làm ③ từng khối) |
|---|---|---|
| K2 bảng phần trống tuần ✘ | Có xếp lịch theo công suất; không có báo cáo giờ trống | Báo cáo tự tạo: giờ làm việc của trạm (`working_hours`) − giờ `Job Card` đã xếp, theo tuần — `Cấu hình` |
| K1 hứa lần 2: giữ chỗ | Giữ hàng có tồn: có sẵn (Stock Settings `enable_stock_reservation`); hàng chưa làm: không | Hàng có tồn → giữ bằng `Stock Reservation Entry`; hàng chưa làm → ngày hứa = `delivery_date` của đơn, kiểm bằng báo cáo phần trống, `Work Order` gắn `sales_order`. **Không tự xây cơ chế giữ chỗ** (thêm phức tạp, demo cấn) |
| K3 phí xe | Không có trường | Xe thuê: `Purchase Invoice` của hãng xe gắn `project` của đơn (có sẵn) · xe công ty: trường phí chuyến chỉ để theo dõi — chi phí xe công ty nằm trong chi phí ngoài sản xuất (K3 M5, 09/12) |
| K6 Frappe HR, trần tăng ca ◐ / ✘ | hrms 16.52.0 chỉ đòi `erpnext` (không ghim phiên bản), cùng nhánh 16 · trần chỉ theo ngày | Cài `hrms` nhánh 16 lên site (sao lưu site trước) · trần tháng/năm = Server Script — **thư mục `ma-nguon-doc/frappe` là nhánh develop 17.0.0-dev, không dùng để cài** |
| K6 nhắc hạn nghỉ việc ◐ | `Notification` có "Days Before / Days After" theo trường ngày | `Cấu hình` |
| K7 lãi thực: tăng ca, phí xe vào `Project` ✘ | `Project` cộng `Timesheet` (`total_costing_amount`), `Purchase Invoice` (`total_purchase_cost`), `Stock Entry` xuất (`total_consumed_material_cost`) | **Mỗi loại chi phí đi đúng một đường** để không tính hai lần: vật tư → **giá vốn xuất kho** (`Gross Profit`), thép mua **không** gắn `project` ở mọi chứng từ mua, lệnh / phiếu lĩnh không gắn `project`; dịch vụ (xe thuê) → `Purchase Invoice` gắn `project`; làm lại / bảo hành theo đơn → `Stock Entry` gắn `project` (sửa 09/12 sau ③ các khối). Tăng ca (H3) → xét ở ③ K6 |
| K9 MISA nhập Excel ✘ | SME 2026 có nhập khẩu chứng từ từ Excel (mỗi loại một mẫu, chỉ thêm mới) | Giữ thiết kế 23/11 (xuất Excel + chép số hóa đơn về) · loại chứng từ cụ thể: **Giả định** |
| K10 kho vector ✘ | Phần của Kim, Tuấn Anh (PR #3) | Ghép khi PR vào `main` |
| (mới) K5 máy ↔ trạm | `Workstation` không có `asset` | `Thêm trường` |
| (mới) K4 quy tắc đặt mua | Không có quy tắc "lượng xuất tuần trước" | Thủ kho xem báo cáo tiêu hao tuần (`item_wise_consumption`, có sẵn) rồi lập `Material Request` — đúng việc thật thủ kho đang làm; không tự động hóa (tránh code) |
| (mới) K1 bảo hành | `Warranty Claim` không có link hóa đơn; tủ không theo serial (`BoChungTu.md` BH10 "không serial") | `Thêm trường` link `Sales Invoice` |

**Đếm:** phần lớn `Có sẵn` / `Cấu hình`; `Thêm trường` 4 chỗ (bảo hành, phí xe công ty, máy ↔ trạm, số hóa đơn điện tử); `Code` (sửa 09/12 sau ③): K9 xuất Excel · K10 RAG · hook tự tạo `Project` khi chốt đơn (K1 Đ7) · tiền tăng ca chia 8 giờ (K6) · lãi dự kiến trên báo giá (đã có) +
Server Script trần tăng ca. Không chỗ nào phải sửa mã gốc ERPNext.

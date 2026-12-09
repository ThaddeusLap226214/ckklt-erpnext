# Module lõi ERPNext (nút 1.2 — đầu vào fit-gap)

Claude tra 13/11/2026. Nguồn: **mã nguồn**, không phải trang giới thiệu.
- `repo/erpnext` tag **v16.35.0** (đúng bản đang chạy Docker): `erpnext/modules.txt` + thư mục `<module>/doctype/`.
- `repo/hrms` (Frappe HR) tag **v16.52.0**: `hrms/hr/`, `hrms/payroll/`.
- Đếm bằng script `scripts/1_ERPNext/dem_doctype_theo_module.py` → kết quả đủ tên từng DocType: `scripts/1_ERPNext/kq_dem_doctype.md`.

## 1. Ba chữ dễ lẫn: App · Module · Workspace

| Chữ | Là gì | Ví dụ | Kiểm ở đâu |
|---|---|---|---|
| **App** | Gói mã cài vào site (sơ đồ 1 Frappe) | `frappe`, `erpnext`, `hrms` | thư mục `repo/` |
| **Module** | Nhóm DocType theo mã. Mỗi DocType ghi nó thuộc module nào | `Item` → module `Stock`; `BOM` → `Manufacturing`; `Employee` → `Setup` | trường `"module"` trong file `.json` của DocType |
| **Workspace** | Màn hình người dùng thấy (biểu tượng trên trang chủ), gom theo việc — không trùng 1-1 với module | ERPNext có 24 biểu tượng: Accounting, Banking, Budget, Taxes… đều lấy DocType của module `Accounts` | `erpnext/desktop_icon/*.json` |

→ "Module lõi" ở file này = **module theo mã** (`modules.txt`), vì fit-gap cần biết DocType nằm ở đâu.

## 2. ERPNext v16.35.0 — 21 module, 529 DocType, 184 báo cáo

(Sửa 18/11: trước ghi 185 vì đếm cả thư mục rỗng `stock/report/serial_`; nay chỉ đếm thư mục có file `<tên>.json`.)

Cột **DocType** = tổng (trong đó *chứng từ* = loại có nút Submit — ghi sổ, khóa sửa). Bảng con (dòng chi tiết, ví dụ dòng hàng trong đơn) chiếm 250/529.
Cột **Khối CKKLT** = đã ghi trong `2-kien-truc-tong-the/KienTruc_TongThe.md` mục 5.1 (27/10). "chưa xét" = mục 5.1 chưa nhắc → fit-gap 2.2 quyết.

### 2a. Module nghiệp vụ (12)

| Module | Làm gì (theo DocType chính có thật) | DocType (chứng từ) | Khối CKKLT |
|---|---|---|---|
| **Selling** — Bán hàng | Khách `Customer`, báo giá `Quotation`, đơn bán `Sales Order`, gói sản phẩm `Product Bundle` | 18 (3) | **K1** |
| **Buying** — Mua hàng | Nhà cung cấp `Supplier`, hỏi giá `Request for Quotation`, báo giá NCC `Supplier Quotation`, đơn mua `Purchase Order`, chấm điểm NCC | 20 (4) | **K4** |
| **Stock** — Kho | Vật tư/sản phẩm `Item`, kho `Warehouse`, bảng giá `Price List` / `Item Price`, đề nghị vật tư `Material Request`, nhập mua `Purchase Receipt`, phiếu kho `Stock Entry`, kiểm kê `Stock Reconciliation`, kiểm nghiệm `Quality Inspection`, giữ hàng `Stock Reservation Entry`, xuất giao `Delivery Note`, chuyến giao `Delivery Trip`, lô / số serial | 75 (15) | **K3**, K4 (đề nghị mua), K7 (Item, giá) |
| **Manufacturing** — Sản xuất | Định mức `BOM`, công đoạn `Operation`, quy trình `Routing`, trạm `Workstation`, kế hoạch `Production Plan`, lệnh `Work Order`, phiếu công đoạn `Job Card`, giờ dừng `Downtime Entry`; **mới ở v16:** `Master Production Schedule` (lịch sản xuất tổng), `Sales Forecast` (dự báo bán), `Plant Floor` (sơ đồ mặt bằng xưởng) | 48 (8) | **K2**, K5 (trạm, giờ dừng), K7 (BOM) |
| **Accounts** — Kế toán | Hệ thống tài khoản, bút toán `Journal Entry`, hóa đơn bán / mua `Sales Invoice` / `Purchase Invoice`, thu chi `Payment Entry`, thuế, ngân sách, ngân hàng, bán lẻ POS, thuê bao | 191 (27) | K1, K4 (công nợ). **Sổ sách chính thức ở MISA** |
| **Projects** — Dự án | Dự án `Project`, việc `Task`, bảng giờ `Timesheet`, chi phí hoạt động | 15 (2) | **K7** (`Project` gắn đơn → lãi thực) |
| **Assets** — Tài sản | Tài sản `Asset`, khấu hao, di chuyển, bảo trì `Asset Maintenance`, sửa `Asset Repair` | 26 (8) | **K5** |
| **Support** — Hỗ trợ khách | Phiếu yêu cầu `Issue`, cam kết dịch vụ SLA, bảo hành `Warranty Claim` | 11 (0) | K1 (bảo hành) |
| **CRM** — Quan hệ khách hàng | Khách tiềm năng `Lead`, cơ hội `Opportunity`, hợp đồng `Contract`, chiến dịch | 28 (2) | chưa xét |
| **Quality Management** — Quản lý chất lượng | Mục tiêu, quy trình chất lượng, họp, đánh giá, sự không phù hợp `Non Conformance` | 16 (0) | chưa xét |
| **Maintenance** — Bảo trì | Lịch bảo trì `Maintenance Schedule`, lượt bảo trì `Maintenance Visit` — **cho khách** (có trường `customer`), không phải cho máy xưởng | 5 (2) | chưa xét (máy xưởng dùng Assets — đã thấy 06/10) |
| **Subcontracting** — Gia công ngoài | Đơn gia công `Subcontracting Order`, nhận hàng gia công `Subcontracting Receipt` | 13 (3) | chưa xét |

### 2b. Module nền / dùng chung (9)

| Module | Làm gì | DocType | Khối CKKLT |
|---|---|---|---|
| **Setup** — Thiết lập | Công ty `Company`, đơn vị tính `UOM`, nhóm hàng / nhóm khách / nhóm NCC, nhân viên `Employee`, phòng ban, lịch nghỉ, xe `Vehicle`, lái xe `Driver` | 40 | nền cho mọi khối; K3 (xe), K6 (`Employee`) |
| **Utilities** | Công cụ đổi tên hàng loạt, video, người dùng cổng | 4 | — |
| **Portal** | Bộ lọc cho trang web công khai | 2 | — |
| **Communication** | Kênh liên lạc (khung giờ) | 2 | — |
| **Telephony** | Nhật ký cuộc gọi, cài tổng đài | 5 | — |
| **Bulk Transaction** | Nhật ký tạo chứng từ hàng loạt | 2 | — |
| **EDI** | Bộ mã dùng chung khi trao đổi dữ liệu điện tử | 2 | — |
| **ERPNext Integrations** | Nối ngân hàng qua Plaid (Mỹ) | 1 | — |
| **Regional** | Thuế riêng từng nước: **chỉ có Nam Phi, UAE** (+ chứng từ thuế kiểu Ấn Độ) — **không có Việt Nam** | 5 | khớp lý do giữ MISA |

## 3. Frappe HR (app `hrms`) — K6

`modules.txt` liệt kê 10 module, nhưng DocType thật chỉ thuộc **2 module**: **HR** 117 DocType · **Payroll** (lương) 43 DocType.
Chính: chấm công từng lần quét `Employee Checkin`, điểm danh `Attendance`, ca `Shift Type` / `Shift Assignment`, nghỉ phép `Leave Application`,
tăng ca `Overtime Type` / `Overtime Slip`, bảng lương `Salary Slip`, chạy lương `Payroll Entry`, tuyển dụng, đánh giá, nghỉ việc `Employee Separation`.

## 4. Phát hiện khi tra (dùng cho fit-gap 2.2 – 2.4)

| # | Phát hiện | Căn cứ đã kiểm | Hệ quả |
|---|---|---|---|
| 1 | Frappe HR giới hạn tăng ca **chỉ theo ngày** | `Overtime Type` có trường `maximum_overtime_hours_allowed`, nhãn "Maximum Overtime Hours Allowed **Per Day**"; `overtime_slip.py` dòng 117–126 chỉ so từng bản ghi | Trần 40 giờ/tháng, 200 giờ/năm (K6) vẫn **thiếu** — khớp ghi nhận 06/10, nay đã kiểm trên mã |
| 2 | `repo/hrms` **đã có** (tag v16.52.0) | `git describe` | Bảng mục 5.1 ghi "repo chưa clone" đã cũ → sửa khi làm fit-gap. ERPNext đang chạy **chưa cài Frappe HR** (13/11: chỉ có `frappe`, `erpnext` 16.35.0). Bản HR nào khớp ERPNext 16.35.0: **chưa kiểm** |
| 3 | v16 có `Master Production Schedule`, `Sales Forecast`, `Plant Floor` | thư mục `manufacturing/doctype/` | Có thể giúp K2 "phần trống tuần" (mục 5.1 đang ghi 🟧 tự xây, chưa kiểm kỹ) → **xét ở fit-gap** |
| 4 | Không có thuế / hóa đơn điện tử Việt Nam | `regional/doctype/` chỉ có Nam Phi, UAE | Giữ MISA là đúng (đã ghi 27/10) |
| 5 | Module `Maintenance` là bảo trì **cho khách** | `maintenance_schedule.json` có trường `customer` | Máy xưởng (K5) dùng `Assets` — như đã chọn |

## Repo và hệ thống đang chạy còn nguyên bản gốc (kiểm 13/11)

Lập nhớ đầu kỳ từng cho Claude cấu hình DocType → đã kiểm để chắc số liệu trên không bị ảnh hưởng (chi tiết: `docs/4-trien-khai/NhatKy_ThucHien.md` mục 13/11):
- 4 repo: 0 file sửa. Mã ERPNext trong container trùng 100% với `repo/erpnext` v16.35.0 (`scripts/1_ERPNext/so_ma_container_voi_repo.py`).
- CSDL: 0 DocType tự tạo, 0 Server/Client Script; 12 Custom Field + 181 Property Setter đều do hệ thống sinh lúc cài app và Setup Wizard (27/09).
- Thứ đã nạp đầu kỳ chỉ là **dữ liệu** (Item, BOM, Workstation, đơn hàng…), không phải cấu hình DocType.

## Chỗ còn nghi

- Cột "Làm gì" lấy từ **tên DocType có thật**, chưa mở từng biểu mẫu trên giao diện.
- Module "chưa xét" (CRM, Quality Management, Maintenance, Subcontracting) chưa quyết dùng / bỏ — để fit-gap 2.2.

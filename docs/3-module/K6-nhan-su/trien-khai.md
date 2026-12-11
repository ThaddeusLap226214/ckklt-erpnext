# K6 — Triển khai và nghiệm thu (bước ⑦ Dựng, bước ⑧ Nghiệm thu)

Ngày làm: 10/12/2026 · nhánh `feat/trien-khai-k4-k3-k7` · site `ckklt.localhost` (Frappe/ERPNext v16.35.0 + **Frappe HR `hrms` tag `v16.49.0`**).
Thiết kế gốc: `thiet-ke.md` (mục 3 bảng ③, mục 5 kịch bản, mục 6 quyết định). Nhật ký thao tác: `../../4-trien-khai/NhatKy_ThucHien.md` mục "10/12/2026 — Triển khai K6".
Mọi số lương, giờ cộng dồn trong kịch bản là **Giả định** của mô hình doanh nghiệp (G13, G30, K8); số "máy ra" dưới đây là **đo thật** từ `scripts/1_ERPNext/trien_khai/k6_nghiem_thu.py` (kết quả thô: `k6_nghiem_thu_ket_qua.json`). K9.C3 (xuất bảng lương sang MISA) nghiệm thu riêng: `../K9-dong-bo-misa/trien-khai.md`.

## 1. Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) | Trạng thái |
|---|---|---|
| Frappe HR chạy trên site, các khối khác không hỏng | `frappe.utils.change_log.get_versions` có `hrms` 16.20.1 (tag `v16.49.0`, xem L1); đọc được `Sales Order`, `Work Order`, `Asset`, `Purchase Invoice`; nghiệm thu lại K9 (46/46) và K8 (65/65) sau khi cài | Khớp |
| Trần tăng ca **4 giờ/ngày, 40 giờ/tháng, 200 giờ/năm** chặn đúng (C6) | `hanhchinh@` lưu phiếu `Shift Assignment` có `ckklt_gio_tang_ca_du_kien`: 5 giờ → bị chặn "vượt trần 4 giờ/ngày"; NV-014 cộng dồn 198 (minh họa) + 4 = 202 → bị chặn, báo "còn được thêm 2 giờ"; 9 dòng nháp × 4 giờ (36) rồi dòng 10 (40) lưu được, dòng 11 (44) bị chặn; dòng nhiều ngày bị từ chối. Dòng nháp thử đã xóa | Khớp (cả 3 trần, mỗi trần một ca thử) |
| Workflow duyệt tăng ca (C5) | `hanhchinh@` lập 10 dòng phiếu, bấm Gửi giám đốc; `hanhchinh@` thử Duyệt → bị chặn; `giamdoc@` Duyệt → 10 dòng `docstatus` 1, trạng thái "CKKLT Tăng ca đã duyệt" | Khớp |
| Giờ thực tăng ca từ máy (C6 bước 3) | File máy 07:30 → 20:30 của 10 người → `Attendance` ca "Ca 1 tăng ca": giờ làm 13, giờ chuẩn 9, `actual_overtime_duration` = **4,0** cả 10 người | Khớp |
| H3: tăng ca vào chi phí đơn **một đường**, không tính hai lần | Mỗi người một `Timesheet` 4 giờ × 76.000 = 304.000; 10 người = **3.040.000** = chi phí `Project` thử (`total_costing_amount`); phiếu không ghi đơn → `Attendance` có 4 giờ nhưng **không** sinh `Timesheet`; lương không theo Timesheet (`salary_slip_based_on_timesheet` = 0) nên phiếu lương không cộng lần hai | Khớp |
| Báo cáo tăng ca lũy kế so trần (C6 bước 2) | "CKKLT Tăng ca lũy kế" đến 30/11: giờ tháng 4, còn trong tháng 36; giờ năm = [35, 28, 22, 44, 16, 26, 19, 13, 40, 24]; còn năm = [165, 172, 178, 156, 184, 174, 181, 187, 160, 176] (10 người, đúng mục 5 thiết kế); cột "Cảnh báo" ra "Từ 80% trần" khi cộng dồn 198 | Khớp |
| K2 xem tăng ca đã duyệt để xếp năng lực thêm | `quandoc@` lọc `Shift Assignment` "Ca 1 tăng ca" đã duyệt 17–21/11 của đơn: 10 dòng, 40 giờ | Khớp |
| Phép (C4) | `hanhchinh@` lập đơn nghỉ NV-031 23–24/11; `quandoc@` (Leave Approver) duyệt → `Attendance` "On Leave" 23, 24/11; sổ phép 12 − 2 = 10 ngày | Khớp |
| Quên quét (C3 bước 3, 4) | NV-031 03/11 chỉ có lượt vào → máy gộp thành `Absent`, giờ làm 0; `hanhchinh@` hủy bản đó (docstatus 2, không xóa), tạo `Attendance` Present, ghi chú ai xác nhận | Khớp |
| Bảng công tháng 11 (C7) | Monthly Attendance Sheet (`hanhchinh@`): Present 25 · 25 · 23 cho NV-014 · NV-022 · NV-031; đếm trực tiếp `Attendance`: thêm 2 ngày On Leave của NV-031; giờ tăng ca 0 · 4 · 4 | Khớp |
| **Bảng lương tháng 11 đúng phép tính tay** (C8) | `ketoan@` lập Payroll Entry 01–30/11 → phiếu tăng ca (chỉ NV-022, NV-031) → Submit → phiếu lương 3 người; mọi thành phần và **thực lĩnh** khớp tay (NV-014 10.475.192; NV-022 10.293.400; NV-031 8.986.153,45 — lệch 0,45 đ do máy giữ số lẻ, L9); `giamdoc@` kiểm tổng bằng Salary Register rồi Submit 3 phiếu | Khớp (dung sai 1 đ) |
| Phân quyền | `hanhchinh@` không tự Duyệt tăng ca; `kinhdoanh@` không đọc được phiếu lương; `quandoc@` không mở báo cáo tăng ca lũy kế; `giamdoc@` mở được | Khớp |
| Tuyển dụng → nhân viên (C2) | `Job Applicant` → `make_employee` điền sẵn họ tên | Khớp |

**Chỗ còn nghi**
1. **Chưa bấm trên giao diện (form)**, chỉ chạy REST bằng user mẫu: quyền và logic máy chủ kiểm thật; nút hiện / ẩn (Gửi giám đốc, Duyệt, Tạo phiếu tăng ca, Tạo phiếu lương), bố cục báo cáo, mẫu in phiếu lương chưa chụp (mục 4). **Nhập file chấm công bằng `Data Import`** (đặc tả C3 bước 2) chưa chạy: script tạo `Employee Checkin` từng dòng bằng REST, cùng DocType và cùng cột.
2. **hrms bản `v16.49.0` (file ghi 16.20.1), không phải 16.52.0** như thiết kế: 16.52.0 khai `frappe >= 16.50.0` còn site là 16.35.0. Các hành vi cần dùng (Overtime Type, Overtime Slip, `Attendance.actual_overtime_duration`, Payroll Entry bước phiếu tăng ca) đều có và chạy đúng ở bản này. Chưa thử nâng frappe để dùng 16.52.0.
3. **Làm tròn đồng:** Frappe HR giữ 2 số lẻ ở tiền tăng ca (NV-031: 274.038,45; bảng NS8 làm tròn 274.038). Thực lĩnh NV-031 máy ra 8.986.153,45 so 8.986.153; cộng 3 người 29.754.745,45 so 29.754.745. Nghiệm thu dùng dung sai 1 đ; chưa chốt có làm tròn đồng khi xuất MISA không (K9.C3 xuất đúng số máy ra).
4. **Giả định mới:** G-K6-1 giờ làm bình thường 8 giờ/ngày (BLLĐ 2019 điều 105, theo hiểu biết, chưa mở văn bản) · G-K6-2 12 ngày phép năm (điều 113, theo hiểu biết) · G-K6-3 nghỉ ốm chỉ là loại phép khung, không số ngày (nguồn NS4 không nêu) · G-K6-4 ngày bắt đầu dùng hệ thống (xử lý chấm công tự động) = 01/11/2026 (Ca 1, Ca 2, Ca 1 tăng ca đều đặt `process_attendance_after` = ngày này) · tên mẫu "Thợ … (mẫu)", ngày sinh 01/01/1995, ngày vào 01/01/2025, giới tính Nam là dữ liệu giữ chỗ (bắt buộc điền).
5. **11 nhân viên, không phải 47**: chỉ những người kịch bản dùng (NV-014; NV-022…027; NV-031…034). Lương (cấu trúc lương + mức) chỉ gán cho 3 người của kịch bản B; 8 người còn lại chưa có lương (không có nguồn). NV-041 (nghỉ 14/11) và NV-048 (vào 16/11) **không tạo** (bảo hiểm của hai người "chưa kiểm chứng" ở nguồn NS8; C2, C9, C10 là Trình bày).
6. **Dự án thử, không phải Đơn 3 thật:** H3 nghiệm thu trên `PROJ-0015` "K6 thử: tăng ca Đơn 3 (HĐ-26/130/BVD)". Hồ sơ thật `PROJ-0002` của K7 đã có `Timesheet` thử `TS-2026-00002` (40 giờ × 76.000) từ K7; ghi thêm bản của K6 vào đó sẽ cộng đôi 3.040.000. Muốn Đơn 3 thật dùng chứng từ K6: hủy `TS-2026-00002` rồi gán `ckklt_project` = `PROJ-0002` cho phiếu — **Lập / Claude chính quyết**.
7. **Một phiếu tăng ca chung** cho nhân viên thử `HR-EMP-00001` (K2) ngày 21/11 (không gắn đơn) để kiểm "không đơn → không Timesheet": thêm 4 giờ tăng ca cho người đó; không ảnh hưởng số K2/K5.
8. `Timesheet` chỉ tự tạo khi `Attendance` được Submit; hủy / sửa công sau đó **không** tự hủy `Timesheet` (làm tay). Chưa có Server Script cho sự kiện hủy.
9. **Server Script chỉ chạy khi `server_script_enabled` bật** trong `common_site_config.json` (đặt bằng `bench set-config -g server_script_enabled true`; `dev/container/02-tao-site.sh` đã thêm dòng này). Máy mới thiếu dòng đó thì trần tăng ca và H3 im lặng không chạy.
10. **Fixture Custom Field trên DocType của `hrms`** (Shift Assignment, Salary Slip, Employee) chỉ nhập được khi `hrms` đã cài trước `ckklt`: `02-tao-site.sh` đã đặt đúng thứ tự (`erpnext` → `hrms` → `ckklt`). `ckklt` chưa khai `required_apps`.
11. **Máy chấm công thật** (API `add_log_based_on_employee_field`) ngoài phạm vi (Đ8); Payroll Entry không lập bút toán (Journal Entry): sổ sách ở MISA, các thành phần lương không gắn tài khoản. Đã đổi loại tài khoản `Payroll Payable - CKKLT` sang Payable chỉ để Payroll Entry cho Submit (L8).

## 2. Dòng thiết kế ③ → đã dựng gì → nằm ở đâu

Mức xây: Có sẵn · Thêm trường · Cấu hình · Code. Nơi: **fixture** = tạo trên site, Claude chính xuất bằng `export-fixtures` · **script** = `scripts/1_ERPNext/trien_khai/` dựng lại từ site sạch · **app** = mã trong `apps/ckklt`.

| Dòng ③ | Đã dựng gì | Nằm ở đâu | Mức |
|---|---|---|---|
| Cài app | `hrms` tag `v16.49.0` vào bench, `install-app hrms` lên `ckklt.localhost`, `server_script_enabled` bật; dựng lại từ máy sạch: `01-dung-bench.sh` (get-app), `02-tao-site.sh` (install-app, bật Server Script) | `dev/container/` | Cấu hình |
| C1 #1 | 11 `Employee` (tên = mã NV nhờ HR Settings "Employee Number"; `attendance_device_id` = 014, 022…; `default_shift` Ca 1 cho 3 người nhận lương; `leave_approver` = `quandoc@`; chức danh Thợ CNC / hàn / mài / lắp) + `Holiday List Assignment` (công ty ↔ "Lịch làm việc xưởng 2026") | script `k6_du_lieu.py` | Có sẵn (dữ liệu) |
| C1 #2 | Custom Field `Employee.ckklt_tang_ca_dau_nam` (giờ cộng dồn 01/01 → 31/10, Giả định G30: 31, 24, 18, 40, 12, 22, 15, 9, 36, 20) | fixture (`Custom Field`) | Thêm trường |
| C1 #3 | `Salary Component` ×4 (Lương công, Ăn ca, Tiền tăng ca, Bảo hiểm NLĐ 10,5%); `Salary Structure` "CKKLT Lương theo công" (công thức Lương công = `round(base / 26 * payment_days)`, Ăn ca = `25000 * ckklt_ngay_co_mat`, Bảo hiểm = `round(base * 0.105)`); 3 `Salary Structure Assignment` (NV-014 11.500.000; NV-022 10.920.000 = 420.000 × 26; NV-031 9.500.000), giám đốc Submit | script `k6_cau_hinh.py`, `k6_du_lieu.py` | Có sẵn + Cấu hình |
| C1 #4, C9 #2 | `Notification` "CKKLT Hợp đồng sắp hết hạn" (Days Before, `contract_end_date`, 30 ngày) và "CKKLT Sắp đến ngày nghỉ việc" (`relieving_date`, 7 ngày), gửi vai trò HR User / HR Manager | fixture (`Notification`) | Cấu hình |
| C2 | Dùng nguyên `Job Applicant` → nút Tạo → Nhân viên (`make_employee`); chạy thử 1 hồ sơ | — | Có sẵn |
| C3 #1 | `Shift Type` "Ca 1" 07:30–16:30, "Ca 2" 16:30–22:00, "Ca 1 tăng ca" 07:30–16:30 (**chỉ ca này** `allow_overtime` = 1, `overtime_type` = "Tăng ca ngày thường", cho phép quét ra sau giờ 300 phút); `enable_auto_attendance`, `Alternating entries`, `First Check-in and Last Check-out`, ngưỡng vắng < 1 giờ, nửa ngày < 4 giờ | script `k6_cau_hinh.py` | Có sẵn (dữ liệu) |
| C3 #2–#4 | Nhập lượt quét → `Employee Checkin` → xử lý ca (`Shift Type.process_auto_attendance`) → `Attendance`; ngày quên quét: hủy `Absent`, tạo `Present` + ghi chú | script `k6_du_lieu.py` (lượt quét thường), `k6_nghiem_thu.py` | Có sẵn |
| C4 | `Leave Type` "Phép năm" (12 ngày, Giả định G-K6-2) và "Nghỉ ốm"; 11 `Leave Allocation` 2026; `Leave Application` → quản đốc duyệt → `Attendance` On Leave | script | Có sẵn (dữ liệu) |
| C5 #1 | `Overtime Type` "Tăng ca ngày thường": trần ngày 4 giờ, hệ số 1,5, tính theo thành phần "Lương công", ra "Tiền tăng ca" | script | Có sẵn (dữ liệu) |
| C5 #2 | Custom Field `Shift Assignment.ckklt_gio_tang_ca_du_kien`, `ckklt_project` | fixture | Thêm trường |
| C5 #3 | Workflow "CKKLT Duyệt tăng ca" (nháp → chờ giám đốc → đã duyệt, Duyệt = `HR Manager`, Trả lại = `HR Manager`) + 3 `Workflow State`, 3 `Workflow Action Master`, Custom Field `workflow_state` | fixture (`Workflow`…) | Cấu hình |
| C5 #4 | `Custom DocPerm` `Shift Assignment` cho `Manufacturing Manager` (đọc, báo cáo); K2 lọc danh sách | fixture (`Custom DocPerm`) | Cấu hình |
| C6 #1 | Server Script "CKKLT Trần tăng ca" (Shift Assignment, Before Save) | fixture (`Server Script`, mới thêm vào `hooks.py`) | Cấu hình |
| C6 #2 | Query Report "CKKLT Tăng ca lũy kế" (giờ tháng, còn tháng, cộng dồn, giờ năm, còn năm, cảnh báo) | fixture (`Report`) | Code |
| C6 #3 | Có sẵn: `Attendance.actual_overtime_duration` cắt theo trần ngày của Overtime Type | — | Có sẵn |
| C6 #4 (H3) | Server Script "CKKLT Tăng ca vào đơn" (Attendance, After Submit) → `Timesheet` + `Activity Type` "Tăng ca đơn hàng" 76.000 (Giả định K8) | fixture (`Server Script`) + script (Activity Type) | Cấu hình |
| C7 | Dùng nguyên báo cáo Monthly Attendance Sheet | — | Có sẵn |
| C8 #2 | Custom Field `Salary Slip.ckklt_ngay_co_mat` + Server Script "CKKLT Đếm ngày có mặt" (Salary Slip, Before Validate) | fixture | Cấu hình |
| C8 #3 | `Payroll Settings`: lương theo chấm công (Attendance), không tính ngày nghỉ vào ngày làm, bật phiếu tăng ca khi chạy lương | script | Có sẵn |
| C8 #4 | `Custom DocPerm` Accounts Manager: `Payroll Entry`, `Overtime Slip`, `Salary Slip` (đọc, sửa, tạo, Submit, báo cáo, xuất, in, email); `Additional Salary` (đọc, sửa, tạo, Submit); đọc + báo cáo `Employee`, `Salary Structure Assignment`, `Salary Structure`, `Attendance`. Mã nhỏ **`ckklt.tang_ca.dat_gio_chuan`** đặt giờ chuẩn mỗi dòng phiếu tăng ca = 8 (M1) | fixture (`Custom DocPerm`) + app (`apps/ckklt/ckklt/tang_ca.py`, `hooks.py` `doc_events`) | Cấu hình + Code |
| C8 #5 | `Custom DocPerm` `Salary Slip` cho HR Manager: Sửa, Submit, báo cáo, xuất; Salary Register có sẵn | fixture | Cấu hình |
| C8 #6 | Có sẵn: nút Email / In phiếu lương | — | Có sẵn |
| C9, C10 | Có sẵn (`Employee Separation`, `Appraisal`); **Trình bày, chưa chạy** | — | Có sẵn |
| Kế toán | `Account` "Payroll Payable - CKKLT" loại Payable; `Company.default_payroll_payable_account` | script `k6_cau_hinh.py` | Cấu hình |

### 2.1 Cấu hình đã tạo trên site (danh sách để xuất fixtures)

- **Custom Field 6** (module CKKLT): `Employee-ckklt_tang_ca_dau_nam` · `Shift Assignment-ckklt_gio_tang_ca_du_kien` · `Shift Assignment-ckklt_project` · `Shift Assignment-workflow_state` · `Salary Slip-ckklt_ngay_co_mat` · `Salary Slip-ckklt_da_xuat_misa` (của K9.C3).
- **Server Script 3** (**filter mới trong `hooks.py`**: `{"dt": "Server Script", "filters": [["name", "like", "CKKLT%"]]}`): "CKKLT Trần tăng ca", "CKKLT Tăng ca vào đơn", "CKKLT Đếm ngày có mặt".
- **Workflow 1** "CKKLT Duyệt tăng ca" + **Workflow State 3** ("CKKLT Tăng ca nháp", "…chờ giám đốc", "…đã duyệt") + **Workflow Action Master 3** ("CKKLT Gửi giám đốc duyệt tăng ca", "CKKLT Duyệt tăng ca", "CKKLT Trả lại phiếu tăng ca").
- **Notification 2**: "CKKLT Hợp đồng sắp hết hạn", "CKKLT Sắp đến ngày nghỉ việc".
- **Report 2** (Query, module CKKLT): "CKKLT Tăng ca lũy kế", "CKKLT Xuất Excel cho MISA - Bảng lương" (K9.C3).
- **Custom DocPerm** (Permission Manager chép cả quyền chuẩn khi thêm vai trò đầu tiên): `Payroll Entry` 3 dòng, `Overtime Slip` 5, `Salary Slip` 5, `Additional Salary` 5, `Employee` 5, `Salary Structure Assignment` 5, `Salary Structure` 4, `Attendance` 6, `Shift Assignment` 4.
- **Hook trong app**: `doc_events["Overtime Slip"]["validate"]` = `ckklt.tang_ca.dat_gio_chuan` (đã có trong `hooks.py`).
- **Không vào fixtures** (script dựng lại): `HR Settings` (Employee Number), `Payroll Settings`, `Holiday List Assignment`, 3 `Shift Type`, 2 `Leave Type`, `Overtime Type`, 4 `Salary Component`, `Salary Structure`, `Activity Type`, 11 `Employee`, 3 `Salary Structure Assignment`, 11 `Leave Allocation`, 1 `Project` thử, `Account` loại Payable, user `hanhchinh@` và vai trò thêm cho `giamdoc@` (HR Manager, HR User), `quandoc@` (Leave Approver). Vai trò **không** thêm mới (dùng vai trò có sẵn của Frappe HR).

## 3. Kết quả nghiệm thu

Đăng nhập đúng user: `hanhchinh@` (HR User) nhập, `giamdoc@` (HR Manager) duyệt, `quandoc@` (Manufacturing Manager + Leave Approver) duyệt phép và xem, `ketoan@` (Accounts Manager) làm lương; Administrator chỉ đọc số kỳ vọng và nạp file máy / xử lý ca (hành chính thật dùng nút trên Shift Type). Ngày chứng từ theo kịch bản tháng 11/2026; chứng từ ghi ngày 10/12.
Tổng: **76/76 mục khớp** (kịch bản 0 hạ tầng: 9 · C2: 1 · A tăng ca Đơn 3: 29 · B bảng công → lương: 37).

### 0 — Hạ tầng (9 mục)

| Mục | Mong đợi | Máy ra | Khớp? |
|---|---|---|---|
| `hrms` có trong site; khối khác mở được | có | có (`hrms 16.20.1`) | Khớp |
| Server Script CKKLT đang bật | 3 | 3 | Khớp |
| Workflow bật, gắn Shift Assignment, 3 trạng thái, 3 bước | [1, SA, 3, 3] | giống | Khớp |
| Notification: 30 ngày, 7 ngày | [30, 7] | [30, 7] | Khớp |
| Overtime Type: trần 4, hệ số 1,5, theo thành phần, ra Tiền tăng ca | giống | giống | Khớp |
| Chỉ "Ca 1 tăng ca" bật tăng ca | [có, không, không] | giống | Khớp |
| Phép năm 12 ngày; 11 nhân viên mã `NV-%` | [12, 11] | [12, 11] | Khớp |
| Cấu trúc lương không theo Timesheet; 2 thu, 1 trừ | [0, 2, 1] | [0, 2, 1] | Khớp |

### A — Tăng ca Đơn 3 (kịch bản A; C5 → C6, H3)

Chứng từ: 10 `Shift Assignment` `HR-SHA-26-12-00001`, `…00020`–`…00028` (tên cách quãng do dòng nháp thử đã xóa) + `…00029` (tăng ca chung của `HR-EMP-00001`), 11 `Attendance` có giờ tăng ca ngày 19–21/11, 10 `Timesheet` (`TS-2026-00005`, `TS-2026-00014` → `…00022`), `Project` `PROJ-0015`.

| Mục | Mong đợi (tính tay) | Máy ra | Khớp? |
|---|---|---|---|
| Thử vượt năm: NV-014 198 + 4 | 202 > 200 → chặn, "còn được thêm 2 giờ" | chặn, đúng câu | Khớp (L10) |
| Báo cáo tô cảnh báo khi 198 (≥ 160 = 80%) | "Từ 80% trần" | "Từ 80% trần (cảnh báo vàng)" | Khớp |
| Thử vượt ngày: 5 giờ | chặn "vượt trần 4 giờ/ngày" | chặn | Khớp |
| Thử trần tháng: 9 dòng × 4 = 36; dòng 10 → 40 | lưu được 10 dòng | 10 | Khớp |
| Dòng 11 → 44 > 40 | chặn, còn thêm 0 giờ | chặn, đúng câu | Khớp |
| Dòng 14–15/11 (2 ngày) | từ chối | từ chối | Khớp |
| Dòng nháp thử đã xóa, NV-014 sạch | 0 phiếu | 0 | Khớp |
| 10 dòng phiếu (6 người 19/11, 4 người 20/11), gắn đơn | 10 | 10 | Khớp |
| Tổng giờ-người = 10 × 4 | 40 | 40 | Khớp |
| `hanhchinh@` bấm Duyệt | bị chặn | bị chặn | Khớp |
| Sau `giamdoc@` Duyệt | 10 × (docstatus 1, "đã duyệt") | giống | Khớp |
| K2 lọc phiếu đã duyệt 17–21/11 của đơn | 10 dòng, 40 giờ | 10 dòng, 40 giờ | Khớp ×2 |
| NV-022 19/11: giờ làm · giờ chuẩn · giờ tăng ca thực | 13 · 9 · 4 | 13,0 · 9,0 · 4,0 | Khớp ×3 |
| Cả 10 người giờ tăng ca thực | 4 | [4,0] × 10 | Khớp |
| `Timesheet` mỗi người (4 × 76.000) | 304.000 × 10 | 304.000 × 10 | Khớp |
| Tổng 10 người · chi phí hồ sơ đơn thử | 3.040.000 · 3.040.000 | 3.040.000 · 3.040.000 | Khớp ×2 |
| Tăng ca chung (không đơn): giờ thực · Timesheet · hồ sơ đơn | 4 · 0 · 3.040.000 | 4,0 · 0 · 3.040.000 | Khớp ×3 |
| Báo cáo lũy kế: giờ tháng · còn tháng | 4 · 36 (×10) | 4 · 36 (×10) | Khớp ×2 |
| Giờ năm sau phiếu | 35, 28, 22, 44, 16, 26, 19, 13, 40, 24 | giống | Khớp |
| Còn trong năm | 165, 172, 178, 156, 184, 174, 181, 187, 160, 176 | giống | Khớp |
| Không ai cảnh báo (cao nhất 44) | 10 ô trống | 10 ô trống | Khớp |
| `giamdoc@` mở báo cáo; `quandoc@` bị chặn | có; chặn | có; chặn | Khớp |

### C2 — Tuyển dụng (1 mục)

`Job Applicant` "Ứng viên thay NV-041 (mẫu)" → `make_employee` điền `first_name` và `employee_name` = tên người nộp: Khớp.

### B — Bảng công → lương tháng 11 (kịch bản B; C3 → C7 → C8)

Chứng từ: đơn phép `HR-LAP-2026-00001`, Payroll Entry `HR-PRUN-2026-00001`, phiếu tăng ca `HR-OT-SLIP-00001/2`, `Additional Salary` `HR-ADS-26-12-00001/2`, phiếu lương `Sal Slip/NV-014/00001`, `…/NV-022/00001`, `…/NV-031/00001`.

| Mục | Mong đợi (tính tay) | Máy ra | Khớp? |
|---|---|---|---|
| Đơn nghỉ NV-031 23–24/11: trạng thái · số ngày | Approved · 2 | Approved · 2,0 | Khớp |
| `Attendance` 23, 24/11 | On Leave ×2 | On Leave ×2 | Khớp |
| Sổ phép NV-031 | 12 − 2 = 10 | 10,0 | Khớp |
| NV-031 03/11 sau sửa | Present | Present | Khớp |
| Bản cũ ngày 03/11 | Absent, 0 giờ, đã hủy (không xóa) | Absent · 0,0 | Khớp |
| Có ghi chú ai xác nhận | có | có | Khớp |
| Công tháng 11 (Present · On Leave · giờ tăng ca) NV-014 · NV-022 · NV-031 | (25,0,0) · (25,0,4) · (23,2,4) | giống | Khớp |
| Monthly Attendance Sheet (Present) | 25 · 25 · 23 | 25 · 25 · 23 | Khớp |
| Payroll Entry đã Submit | 1 | 1 | Khớp |
| Phiếu tăng ca đã Submit | NV-022, NV-031 (4 giờ), không NV-014 | giống | Khớp |
| 3 phiếu lương | có | có | Khớp |
| `payment_days` ×3 | 25 | 25 | Khớp ×3 |
| `ckklt_ngay_co_mat` | 25 · 25 · 23 | 25 · 25 · 23 | Khớp ×3 |
| Lương công NV-014 · NV-022 · NV-031 | 11.057.692 · 10.500.000 · 9.134.615 | giống | Khớp ×3 |
| Tiền tăng ca NV-014 · NV-022 · NV-031 | 0 · 315.000 · 274.038 | 0 · 315.000 · 274.038,45 | Khớp ×3 (L9) |
| Ăn ca | 625.000 · 625.000 · 575.000 | giống | Khớp ×3 |
| Bảo hiểm NLĐ 10,5% | 1.207.500 · 1.146.600 · 997.500 | giống | Khớp ×3 |
| **Thực lĩnh** | **10.475.192 · 10.293.400 · 8.986.153** | 10.475.192 · 10.293.400 · 8.986.153,45 | Khớp ×3 |
| Cộng 3 người | 29.754.745 | 29.754.745,45 | Khớp |
| `giamdoc@` Salary Register: số dòng · tổng thực lĩnh | 3 · 29.754.745 | 3 · 29.754.745,45 | Khớp ×2 |
| `giamdoc@` Submit 3 phiếu | docstatus 1 ×3 | 1 ×3 | Khớp |
| `kinhdoanh@` đọc phiếu lương | bị chặn | bị chặn | Khớp |

## 4. Màn hình Lập cần tự bấm và chụp khi bảo vệ

Địa chỉ `http://localhost:8100`. Mật khẩu user mẫu (kể cả `hanhchinh@`): `USER_MAU_PASSWORD` trong `dev/.env`. Dữ liệu đã có sẵn; để bấm lại từng bước, tạo thêm một dòng phiếu mới cho ngày khác (không hủy chứng từ đã nghiệm thu).

| # | User | Mở đâu | Thấy gì (chụp) |
|---|---|---|---|
| 1 | `hanhchinh@` | Danh sách `Employee` | 11 nhân viên mã NV-014 … NV-034; mở NV-022: mã vân tay 022, ca mặc định Ca 1, ô "Giờ tăng ca đã làm từ 01/01…" = 31 |
| 2 | `hanhchinh@` | `Shift Assignment` → Thêm: nhân viên NV-014, ca "Ca 1 tăng ca", ngày 21/11/2026, giờ dự kiến **5** → Lưu | Hộp báo đỏ "vượt trần 4 giờ/ngày" |
| 3 | `hanhchinh@` | Cùng form, giờ **4**, sửa **Giờ cộng dồn** của NV-014 thành 198 trước (quản trị) → Lưu | Hộp báo "còn được thêm 2 giờ" (nhớ trả cộng dồn về 0) |
| 4 | `hanhchinh@` | Danh sách `Shift Assignment`, lọc "Ca 1 tăng ca" | 10 dòng đã duyệt 19–20/11, cột trạng thái "CKKLT Tăng ca đã duyệt" |
| 5 | `giamdoc@` | Một dòng phiếu nháp mới → thanh Hành động | Nút **Duyệt tăng ca** / **Trả lại phiếu tăng ca** (hành chính không thấy nút Duyệt) |
| 6 | `hanhchinh@` | `Attendance` NV-022 ngày 19/11 | Ca 1 tăng ca, 13 giờ, loại tăng ca "Tăng ca ngày thường", **4,0** giờ |
| 7 | `quandoc@` | Báo cáo `Shift Assignment` lọc "Ca 1 tăng ca", đã duyệt, ngày 17–21/11 | 10 dòng đơn thử (năng lực thêm 40 giờ-người) |
| 8 | `hanhchinh@` | Báo cáo "CKKLT Tăng ca lũy kế", đến 30/11/2026 | 10 người: giờ tháng 4, còn 36; giờ năm 35, 28, 22, 44… |
| 9 | Quản trị | `Timesheet` `TS-2026-00005`; hồ sơ `Project` `PROJ-0015` | 4 giờ × 76.000 = 304.000; tổng chi phí 3.040.000 |
| 10 | `quandoc@` | `Leave Application` `HR-LAP-2026-00001` | NV-031, 23–24/11, Approved |
| 11 | `hanhchinh@` | `Attendance` NV-031 ngày 03/11 (bản mới) và bản đã hủy | Present có ghi chú; bản cũ Absent đã hủy |
| 12 | `hanhchinh@` | Báo cáo "Monthly Attendance Sheet", tháng 11/2026 | NV-014 25; NV-022 25; NV-031 23 (+ 2 nghỉ phép) |
| 13 | `ketoan@` | `Payroll Entry` `HR-PRUN-2026-00001` | 3 nhân viên; Submitted; phiếu tăng ca cho 2 người |
| 14 | `ketoan@` | `Salary Slip` NV-022 | Lương công 10.500.000; Tiền tăng ca 315.000; Ăn ca 625.000; Bảo hiểm 1.146.600; thực lĩnh 10.293.400 |
| 15 | `giamdoc@` | Báo cáo "Salary Register", 01–30/11/2026, trạng thái Submitted | 3 dòng, tổng thực lĩnh 29.754.745,45 |
| 16 | Quản trị | `Server Script` (lọc "CKKLT"), `Workflow` "CKKLT Duyệt tăng ca" | 3 script bật; Workflow 3 trạng thái |

## 5. Lệch so với thiết kế và lý do

| # | Thiết kế | Thực tế dựng | Lý do |
|---|---|---|---|
| L1 | `hrms` 16.52.0; đường dẫn mã `payroll/doctype/overtime_slip` | `hrms` tag **`v16.49.0`** (file ghi `16.20.1`); mã tăng ca nằm ở `hrms/hr/doctype/overtime_slip` | 16.52.0 khai `frappe >= 16.50.0`, site là 16.35.0; 16.49.0 khai `>= 16.0.0`. Đã sửa `thiet-ke.md` |
| L2 | `Employee.holiday_list` | Lịch nghỉ gán bằng `Holiday List Assignment` (công ty ↔ "Lịch làm việc xưởng 2026"); `Leave Application` không lưu nếu thiếu | v16 tra lịch qua chứng từ này |
| L3 | Mã NV `NV-014`… | Đặt tên nhân viên bằng mã: `HR Settings.emp_created_by` = "Employee Number" | Mặc định Frappe là `HR-EMP-00001` |
| L4 | "2 Server Script" | **3** (thêm "CKKLT Đếm ngày có mặt" cho C8 #2, thiết kế mục 3 đã nêu bước này) | Số tổng ở mục 3 viết thiếu |
| L5 | M1: giờ chuẩn 8 giờ bằng "mã nhỏ trong app" | `apps/ckklt/ckklt/tang_ca.py` (`dat_gio_chuan`) gắn `validate` của `Overtime Slip` (đặt giờ chuẩn mỗi dòng = 8) | Đúng quyết định đã chốt 09/12; kiểm khi dựng: NV-022 315.000, NV-031 274.038 (số không có mã nhỏ là tính tay theo thiết kế M1: 280.000 và 243.590, chưa chạy thử) |
| L6 | "tô vàng từ 80% trần" | Cột chữ "Cảnh báo" (≥ 32 giờ tháng, ≥ 160 giờ năm → "Từ 80% trần"; vượt → "Vượt trần") | Query Report không tô màu |
| L7 | Báo cáo Tăng ca lũy kế cho K8 / quản đốc | Mở cho HR User, HR Manager, Accounts Manager, System Manager. **Quản đốc không mở** (cần quyền đọc `Attendance`); quản đốc xem `Shift Assignment` (K2) | Không cấp quyền đọc công cho quản đốc; K8.C3 bước 8 lấy qua `giamdoc@` — **Claude chính xem lại** |
| L8 | Không nêu tài khoản | `Payroll Payable - CKKLT` đổi loại sang Payable; `Company.default_payroll_payable_account` | Payroll Entry chỉ cho Submit khi tài khoản loại Payable; sổ sách thật ở MISA |
| L9 | Thực lĩnh NV-031 8.986.153; cộng 29.754.745 | Máy ra 8.986.153,45 và 29.754.745,45 | Tiền tăng ca máy giữ 2 số lẻ (274.038,45); nghiệm thu dung sai 1 đ. Chưa sửa mục 5 thiết kế (số tính tay làm tròn đồng) |
| L10 | Thử vượt năm bằng NV-033 (198 + 4) | Bằng **NV-014** | NV-033 còn dòng phiếu 20/11 đã được tính (198 + 4 + 4); NV-014 không có phiếu nào nên phép tính đúng như thiết kế (202, còn thêm 2) |
| L11 | 47 người | 11 người (những người kịch bản dùng) | Số còn lại không có nguồn lương, ca |
| L12 | H3 trên hồ sơ Đơn 3 | `PROJ-0015` thử | K7 đã có `TS-2026-00002` trên `PROJ-0002` (chỗ còn nghi 6) |
| L13 | C3 bước 4: "hủy bản Absent, tạo lại Present" | Đúng như thiết kế (hủy docstatus 2, tạo `Attendance` mới, ghi chú bằng `add_comment`); không dùng `Attendance Request` | Thiết kế chọn cách này |
| L14 | Máy → hệ thống bằng `Data Import` | Script tạo `Employee Checkin` từng dòng bằng REST | Cùng DocType, cùng cột; nhập file thật chưa chạy (chỗ còn nghi 1) |
| L15 | Vai trò: Kế toán `Accounts Manager` + quyền thêm | Thêm đọc cho `Employee`, `Attendance`, `Salary Structure`, `Salary Structure Assignment`, ghi cho `Additional Salary` | Payroll Entry và phiếu tăng ca đọc các DocType này khi tạo phiếu lương |

## 6. Chưa làm / việc còn lại

| Việc | Ai | Ghi chú |
|---|---|---|
| Xuất fixtures (danh sách ở 2.1) | Claude chính | K6 không chạy `export-fixtures`; có **filter mới** `Server Script` trong `hooks.py` |
| Chụp 16 màn hình ở mục 4; thử nút trên form (Gửi giám đốc, Duyệt, Tạo phiếu tăng ca / phiếu lương), `Data Import` file chấm công, duyệt hàng loạt ở danh sách | Lập | Chỗ còn nghi 1 |
| Quyết: Đơn 3 thật (`PROJ-0002`) thay `TS-2026-00002` bằng chứng từ K6? | Lập / Claude chính | Chỗ còn nghi 6 |
| Quyết: làm tròn đồng tiền tăng ca (L9) | Lập / kế toán | Chỗ còn nghi 3 |
| Hủy `Timesheet` khi hủy công (sự kiện Cancel) | Sau này | Chỗ còn nghi 8 |
| Cầu nối máy chấm công thật (API) | Sau này | Đ8, ngoài phạm vi |
| Tạo NV-041 (nghỉ việc), NV-048 (vào làm), đủ 47 người, lương cho 8 người còn lại | Khi có nguồn | C2, C9, C10 là Trình bày |
| Thay nhân viên thử `HR-EMP-00001` ở K2 (`Downtime Entry.operator`) bằng nhân viên thật | K2 / K5 | K6 không sửa dữ liệu khối khác |
| Nâng `frappe` lên ≥ 16.50 để dùng `hrms` 16.52.0 (nếu cần) | Claude chính | Chỗ còn nghi 2 |
- **Phép kiểm "mỗi người một Timesheet 304.000" của `k6_nghiem_thu.py` (10/12):** đếm mọi Timesheet của người đó, nên hỏng khi luồng trọn (`luong_tron.py`) chấm tăng ca tháng 12 cho cùng 10 người (`TS-2026-00023…32`). Đã sửa phép kiểm chỉ lấy Timesheet có `start_date` ≤ 30/11; 76/76 khớp. Hành vi K6 không đổi: giờ tăng ca tháng 12 vào đúng `PROJ-0016`, bảng lương tháng 12 sẽ lấy khi chạy kỳ lương 12.

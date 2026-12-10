"""K6 — cấu hình Nhân sự – chấm công – lương (Frappe HR, app `hrms` đã cài). Chạy lại được (bỏ qua cái đã có).

Vào fixtures (module CKKLT): 4 Custom Field, Server Script ×3 (tên bắt đầu `CKKLT`), Workflow "CKKLT Duyệt tăng ca", Notification ×2,
Report "CKKLT Tăng ca lũy kế", Custom DocPerm. K9.C3 (ô đã xuất MISA, báo cáo bảng lương) nằm ở k9_cau_hinh.py.
Không vào fixtures (dữ liệu nền dựng bằng script này): Shift Type ×3, Leave Type ×2, Overtime Type, Salary Component ×4, Salary Structure,
Activity Type "Tăng ca đơn hàng", cài đặt HR Settings / Payroll Settings, vai trò thêm cho user mẫu, user `hanhchinh@`.
Cần: `server_script_enabled` bật trong common_site_config (dev/container/02-tao-site.sh đã đặt).
    python -X utf8 scripts/1_ERPNext/trien_khai/k6_cau_hinh.py
"""

import os

import _moi_truong

_moi_truong.nap_env()

from erp_client import ERPNext  # noqa: E402
from k4_cau_hinh import workflow  # noqa: E402
from k7_cau_hinh import quyen  # noqa: E402

MODULE = "CKKLT"
CTY = "Cơ khí Kim loại tấm"
LICH = "Lịch làm việc xưởng 2026"
NGAY_DUNG_HE_THONG = "2026-11-01"  # Giả định G-K6-4: ngày bắt đầu xử lý chấm công tự động (kịch bản tháng 11)

CA_1, CA_2, CA_TC = "Ca 1", "Ca 2", "Ca 1 tăng ca"
LOAI_PHEP, LOAI_OM = "Phép năm", "Nghỉ ốm"
LOAI_TC = "Tăng ca ngày thường"
LUONG_CONG, AN_CA, TIEN_TC, BAO_HIEM = "Lương công", "Ăn ca", "Tiền tăng ca", "Bảo hiểm NLĐ 10,5%"
CAU_TRUC = "CKKLT Lương theo công"
HOAT_DONG_TC = "Tăng ca đơn hàng"
GIA_TC = 76000  # Giả định K8: bình quân 76.000 đ/giờ-người (tính vào chi phí đơn)

TRUONG = [
    {"dt": "Employee", "fieldname": "ckklt_tang_ca_dau_nam", "fieldtype": "Float", "label": "Giờ tăng ca đã làm từ 01/01 đến ngày dùng hệ thống",
     "insert_after": "attendance_device_id", "default": "0", "precision": "1",
     "description": "Cột 'cộng dồn năm trước' của sổ NS6; máy cộng thêm giờ thực từ ngày dùng hệ thống khi kiểm trần 200 giờ/năm."},
    {"dt": "Shift Assignment", "fieldname": "ckklt_gio_tang_ca_du_kien", "fieldtype": "Float", "label": "Giờ tăng ca dự kiến",
     "insert_after": "end_date", "precision": "1", "description": "Giờ của dòng phiếu NS5; máy kiểm trần 4 giờ/ngày, 40 giờ/tháng, 200 giờ/năm khi lưu."},
    {"dt": "Shift Assignment", "fieldname": "ckklt_project", "fieldtype": "Link", "options": "Project", "label": "Đơn (dự án) tăng ca",
     "insert_after": "ckklt_gio_tang_ca_du_kien", "description": "Để trống = tăng ca chung, không tính vào chi phí đơn."},
    {"dt": "Salary Slip", "fieldname": "ckklt_ngay_co_mat", "fieldtype": "Float", "label": "Số ngày có mặt", "insert_after": "payment_days",
     "read_only": 1, "no_copy": 1, "precision": "1", "description": "Máy đếm Attendance trạng thái Present trong kỳ (tính ăn ca); phép có lương không tính."},
]

MA_TRAN = """gio_moi = frappe.utils.flt(doc.ckklt_gio_tang_ca_du_kien)
if gio_moi > 0 and doc.employee:
    if doc.end_date and str(doc.end_date) != str(doc.start_date):
        frappe.throw("Phiếu tăng ca: mỗi dòng chỉ một ngày (Từ ngày = Đến ngày). Tách thành từng dòng cho từng ngày.")
    ngay = str(doc.start_date)
    thang = ngay[:7]
    nam = ngay[:4]
    ten = doc.employee_name or doc.employee
    gio_ngay = {}
    # giờ dự kiến ở các dòng phiếu khác chưa hủy
    for r in frappe.get_all("Shift Assignment", filters={"employee": doc.employee, "docstatus": ["<", 2], "name": ["!=", doc.name],
            "start_date": ["between", [nam + "-01-01", nam + "-12-31"]], "ckklt_gio_tang_ca_du_kien": [">", 0]},
            fields=["start_date", "ckklt_gio_tang_ca_du_kien"]):
        k = str(r.start_date)
        gio_ngay[k] = gio_ngay.get(k, 0) + frappe.utils.flt(r.ckklt_gio_tang_ca_du_kien)
    # ngày đã có công thì lấy giờ thực thay giờ dự kiến
    for r in frappe.get_all("Attendance", filters={"employee": doc.employee, "docstatus": 1,
            "attendance_date": ["between", [nam + "-01-01", nam + "-12-31"]], "actual_overtime_duration": [">", 0]},
            fields=["attendance_date", "actual_overtime_duration"]):
        gio_ngay[str(r.attendance_date)] = frappe.utils.flt(r.actual_overtime_duration)
    gio_thang = 0
    gio_nam = frappe.utils.flt(frappe.db.get_value("Employee", doc.employee, "ckklt_tang_ca_dau_nam"))
    for k in gio_ngay:
        if k == ngay:
            continue
        gio_nam = gio_nam + gio_ngay[k]
        if k[:7] == thang:
            gio_thang = gio_thang + gio_ngay[k]
    def so_gio(x):
        if x == int(x):
            return str(int(x))
        return str(round(x, 1))
    loi = []
    if gio_moi > 4:
        loi.append("giờ tăng ca " + so_gio(gio_moi) + " vượt trần 4 giờ/ngày")
    if gio_thang + gio_moi > 40:
        loi.append("tháng " + thang[5:7] + " đã có " + so_gio(gio_thang) + " giờ + " + so_gio(gio_moi) + " > trần 40 giờ/tháng, còn được thêm " + so_gio(max(0, 40 - gio_thang)) + " giờ")
    if gio_nam + gio_moi > 200:
        loi.append("năm " + nam + " đã có " + so_gio(gio_nam) + " giờ + " + so_gio(gio_moi) + " > trần 200 giờ/năm, còn được thêm " + so_gio(max(0, 200 - gio_nam)) + " giờ")
    if loi:
        frappe.throw("Không lưu được phiếu tăng ca của " + ten + " ngày " + ngay + ": " + "; ".join(loi) + ". Bớt giờ hoặc bỏ dòng này rồi lưu lại.")
"""

MA_VAO_DON = """gio = frappe.utils.flt(doc.actual_overtime_duration)
if gio > 0 and doc.employee:
    phieu = frappe.get_all("Shift Assignment", filters={"employee": doc.employee, "docstatus": 1, "start_date": str(doc.attendance_date),
            "ckklt_project": ["is", "set"]}, fields=["ckklt_project"], limit=1)
    if phieu:
        ghi_chu = "Tăng ca " + doc.name
        if not frappe.db.exists("Timesheet Detail", {"description": ghi_chu, "docstatus": ["<", 2]}):
            tu = str(doc.attendance_date) + " 16:30:00"
            ts = frappe.get_doc({"doctype": "Timesheet", "employee": doc.employee, "company": doc.company,
                "time_logs": [{"activity_type": "Tăng ca đơn hàng", "from_time": tu, "hours": gio,
                               "project": phieu[0].ckklt_project, "description": ghi_chu}]})
            ts.insert(ignore_permissions=True)
            ts.submit()
"""

MA_NGAY_CO_MAT = """if doc.employee and doc.start_date and doc.end_date:
    doc.ckklt_ngay_co_mat = frappe.db.count("Attendance", {"employee": doc.employee, "docstatus": 1, "status": "Present",
        "attendance_date": ["between", [doc.start_date, doc.end_date]]})
"""

SQL_LUY_KE = """SELECT
  e.name AS `Mã NV:Link/Employee:100`,
  e.employee_name AS `Họ tên:Data:200`,
  IFNULL(t.gio, 0) AS `Giờ tháng:Float:90`,
  40 - IFNULL(t.gio, 0) AS `Còn trong tháng (trần 40):Float:150`,
  IFNULL(e.ckklt_tang_ca_dau_nam, 0) AS `Cộng dồn đầu kỳ:Float:120`,
  IFNULL(e.ckklt_tang_ca_dau_nam, 0) + IFNULL(n.gio, 0) AS `Giờ năm:Float:90`,
  200 - IFNULL(e.ckklt_tang_ca_dau_nam, 0) - IFNULL(n.gio, 0) AS `Còn trong năm (trần 200):Float:150`,
  CASE
    WHEN IFNULL(t.gio, 0) > 40 OR IFNULL(e.ckklt_tang_ca_dau_nam, 0) + IFNULL(n.gio, 0) > 200 THEN 'Vượt trần'
    WHEN IFNULL(t.gio, 0) >= 32 OR IFNULL(e.ckklt_tang_ca_dau_nam, 0) + IFNULL(n.gio, 0) >= 160 THEN 'Từ 80%% trần (cảnh báo vàng)'
    ELSE ''
  END AS `Cảnh báo:Data:200`
FROM `tabEmployee` e
LEFT JOIN (SELECT employee, SUM(actual_overtime_duration) AS gio FROM `tabAttendance`
           WHERE docstatus = 1 AND attendance_date BETWEEN DATE_SUB(%(den_ngay)s, INTERVAL DAYOFMONTH(%(den_ngay)s) - 1 DAY) AND LAST_DAY(%(den_ngay)s)
           GROUP BY employee) t ON t.employee = e.name
LEFT JOIN (SELECT employee, SUM(actual_overtime_duration) AS gio FROM `tabAttendance`
           WHERE docstatus = 1 AND attendance_date BETWEEN MAKEDATE(YEAR(%(den_ngay)s), 1) AND LAST_DAY(%(den_ngay)s)
           GROUP BY employee) n ON n.employee = e.name
WHERE e.status = 'Active'
ORDER BY e.name"""

def tao_hoac_cap_nhat(erp, dt, ten, du_lieu):
    if erp.co_ton_tai(dt, ten):
        erp.cap_nhat(dt, ten, {k: v for k, v in du_lieu.items() if k not in ("doctype", "name")})
    else:
        erp.tao(dt, {"doctype": dt, **du_lieu}, khoa=ten)


def vai_tro_them(erp, user, them):
    d = erp.lay("User", user)
    co = {r["role"] for r in d["roles"]}
    moi = [r for r in them if r not in co]
    if moi:
        erp.cap_nhat("User", user, {"roles": [{"role": r} for r in sorted(co | set(moi))]})
        print(f"[API] {user}: thêm vai trò {', '.join(moi)}")


def cai_dat(erp):
    print("\n=== Cài đặt chung: tên nhân viên = mã NV, lương theo chấm công, phiếu tăng ca khi chạy lương ===")
    erp.cap_nhat("HR Settings", "HR Settings", {"emp_created_by": "Employee Number"})
    erp.cap_nhat("Payroll Settings", "Payroll Settings", {
        "payroll_based_on": "Attendance", "include_holidays_in_total_working_days": 0, "create_overtime_slip": 1,
        "consider_unmarked_attendance_as": "Present"})


def tai_khoan_luong(erp):
    print("\n=== Kế toán: tài khoản phải trả lương (Payroll Entry đòi loại Payable); sổ chính thức vẫn ở MISA ===")
    tk = "Payroll Payable - CKKLT"
    if erp.lay("Account", tk).get("account_type") != "Payable":
        erp.cap_nhat("Account", tk, {"account_type": "Payable"})
    if not erp.lay("Company", CTY).get("default_payroll_payable_account"):
        erp.cap_nhat("Company", CTY, {"default_payroll_payable_account": tk})


def vai_tro_va_user(erp):
    print("\n=== Vai trò hệ thống (K6 mục 3, bảng vai trò) ===")
    mat_khau = os.environ["CKKLT_USER_PASSWORD"]
    erp.tao("User", {"doctype": "User", "email": "hanhchinh@ckklt.local", "first_name": "Hành chính – nhân sự", "send_welcome_email": 0,
                     "enabled": 1, "user_type": "System User", "new_password": mat_khau,
                     "roles": [{"role": "HR User"}]}, khoa="hanhchinh@ckklt.local")
    vai_tro_them(erp, "hanhchinh@ckklt.local", ["HR User"])
    vai_tro_them(erp, "giamdoc@ckklt.local", ["HR Manager", "HR User"])
    vai_tro_them(erp, "quandoc@ckklt.local", ["Leave Approver"])


def ca_lam(erp):
    print("\n=== C3 #1 ba ca (Shift Type) ===")
    chung = {"enable_auto_attendance": 1, "process_attendance_after": NGAY_DUNG_HE_THONG,
             "determine_check_in_and_check_out": "Alternating entries as IN and OUT during the same shift",
             "working_hours_calculation_based_on": "First Check-in and Last Check-out", "holiday_list": LICH,
             "begin_check_in_before_shift_start_time": 60, "allow_check_out_after_shift_end_time": 60,
             "working_hours_threshold_for_absent": 1, "working_hours_threshold_for_half_day": 4}
    tao_hoac_cap_nhat(erp, "Shift Type", CA_1, {"name": CA_1, "start_time": "07:30:00", "end_time": "16:30:00", "allow_overtime": 0, **chung})
    tao_hoac_cap_nhat(erp, "Shift Type", CA_2, {"name": CA_2, "start_time": "16:30:00", "end_time": "22:00:00", "allow_overtime": 0,
                                                **{**chung, "begin_check_in_before_shift_start_time": 15}})
    tao_hoac_cap_nhat(erp, "Shift Type", CA_TC, {"name": CA_TC, "start_time": "07:30:00", "end_time": "16:30:00", "allow_overtime": 1,
                                                 "overtime_type": LOAI_TC, **{**chung, "allow_check_out_after_shift_end_time": 300}})


def loai_phep(erp):
    print("\n=== C4 #1 loại phép (Giả định G-K6-2: 12 ngày phép năm, BLLĐ 2019 điều 113 theo hiểu biết) ===")
    tao_hoac_cap_nhat(erp, "Leave Type", LOAI_PHEP, {"leave_type_name": LOAI_PHEP, "max_leaves_allowed": 12, "is_lwp": 0, "include_holiday": 0,
                                                     "allow_negative": 0})
    tao_hoac_cap_nhat(erp, "Leave Type", LOAI_OM, {"leave_type_name": LOAI_OM, "max_leaves_allowed": 0, "is_lwp": 0, "include_holiday": 0,
                                                   "allow_negative": 1})


def luong(erp):
    print("\n=== C8 #1 thành phần lương và cấu trúc lương ===")
    tp = [
        (LUONG_CONG, "LUONGCONG", "Earning", 0, ""),
        (AN_CA, "ANCA", "Earning", 0, ""),
        (TIEN_TC, "TIENTC", "Earning", 0, ""),
        (BAO_HIEM, "BHNLD", "Deduction", 0, ""),
    ]
    for ten, abbr, loai, _a, _b in tp:
        tao_hoac_cap_nhat(erp, "Salary Component", ten, {"salary_component": ten, "salary_component_abbr": abbr, "type": loai,
                                                         "depends_on_payment_days": 0, "is_tax_applicable": 0, "do_not_include_in_total": 0})
    if erp.co_ton_tai("Salary Structure", CAU_TRUC):
        print(f"[API] Salary Structure '{CAU_TRUC}' đã có, bỏ qua")
    else:
        erp.tao("Salary Structure", {
            "doctype": "Salary Structure", "name": CAU_TRUC, "company": CTY, "is_active": "Yes", "payroll_frequency": "Monthly",
            "currency": "VND", "salary_slip_based_on_timesheet": 0, "docstatus": 1,
            "earnings": [
                {"salary_component": LUONG_CONG, "amount_based_on_formula": 1, "formula": "round(base / 26 * payment_days)",
                 "depends_on_payment_days": 0},
                {"salary_component": AN_CA, "amount_based_on_formula": 1, "formula": "25000 * (ckklt_ngay_co_mat or 0)",
                 "depends_on_payment_days": 0},
            ],
            "deductions": [
                {"salary_component": BAO_HIEM, "amount_based_on_formula": 1, "formula": "round(base * 0.105)", "depends_on_payment_days": 0},
            ]}, khoa=CAU_TRUC)


def tang_ca(erp):
    print("\n=== C5 #1 loại tăng ca; H3 hoạt động tính giờ vào đơn ===")
    tao_hoac_cap_nhat(erp, "Overtime Type", LOAI_TC, {
        "name": LOAI_TC, "maximum_overtime_hours_allowed": 4, "standard_multiplier": 1.5, "applicable_for_weekend": 0,
        "overtime_calculation_method": "Salary Component Based", "overtime_salary_component": TIEN_TC,
        "applicable_salary_component": [{"salary_component": LUONG_CONG}]})
    tao_hoac_cap_nhat(erp, "Activity Type", HOAT_DONG_TC, {"activity_type": HOAT_DONG_TC, "costing_rate": GIA_TC, "billing_rate": 0})


def server_script(erp, ten, dt, su_kien, ma):
    tao_hoac_cap_nhat(erp, "Server Script", ten, {"name": ten, "script_type": "DocType Event", "reference_doctype": dt, "doctype_event": su_kien,
                                                   "module": MODULE, "disabled": 0, "script": ma})


def truong_va_ma(erp):
    print("\n=== Custom Field ===")
    for t in TRUONG:
        erp.tao("Custom Field", {"doctype": "Custom Field", "module": MODULE, **t}, khoa=f"{t['dt']}-{t['fieldname']}")
    print("\n=== C6 #1, C6 #4, C8 #2 Server Script ===")
    server_script(erp, "CKKLT Trần tăng ca", "Shift Assignment", "Before Save", MA_TRAN)
    server_script(erp, "CKKLT Tăng ca vào đơn", "Attendance", "After Submit", MA_VAO_DON)
    server_script(erp, "CKKLT Đếm ngày có mặt", "Salary Slip", "Before Validate", MA_NGAY_CO_MAT)


def duyet_tang_ca(erp):
    print("\n=== C5 #3 Workflow duyệt tăng ca ===")
    trang_thai = [
        ("CKKLT Tăng ca nháp", "0", "HR User", "Warning"),
        ("CKKLT Tăng ca chờ giám đốc", "0", "HR Manager", "Primary"),
        ("CKKLT Tăng ca đã duyệt", "1", "HR Manager", "Success"),
    ]
    hanh_dong = [
        ("CKKLT Tăng ca nháp", "CKKLT Gửi giám đốc duyệt tăng ca", "CKKLT Tăng ca chờ giám đốc", "HR User"),
        ("CKKLT Tăng ca chờ giám đốc", "CKKLT Duyệt tăng ca", "CKKLT Tăng ca đã duyệt", "HR Manager"),
        ("CKKLT Tăng ca chờ giám đốc", "CKKLT Trả lại phiếu tăng ca", "CKKLT Tăng ca nháp", "HR Manager"),
    ]
    workflow(erp, "CKKLT Duyệt tăng ca", "Shift Assignment", trang_thai, hanh_dong)


def thong_bao(erp, ten, dt, truong_ngay, so_ngay, vai_tro, noi_dung):
    if erp.co_ton_tai("Notification", ten):
        print(f"[API] Notification '{ten}' đã có, bỏ qua")
        return
    erp.tao("Notification", {"doctype": "Notification", "name": ten, "subject": ten, "document_type": dt, "event": "Days Before",
                             "date_changed": truong_ngay, "days_in_advance": so_ngay, "channel": "System Notification", "enabled": 1,
                             "module": MODULE, "message": noi_dung, "message_type": "HTML",
                             "recipients": [{"receiver_by_role": r} for r in vai_tro]}, khoa=ten)


def nhac_viec(erp):
    print("\n=== C1 #4, C9 #2 Notification ===")
    thong_bao(erp, "CKKLT Hợp đồng sắp hết hạn", "Employee", "contract_end_date", 30, ["HR User", "HR Manager"],
              "<p>Hợp đồng của {{ doc.employee_name }} ({{ doc.name }}) hết hạn ngày {{ doc.contract_end_date }}. Giám đốc quyết tái ký hay không.</p>")
    thong_bao(erp, "CKKLT Sắp đến ngày nghỉ việc", "Employee", "relieving_date", 7, ["HR User"],
              "<p>{{ doc.employee_name }} ({{ doc.name }}) nghỉ việc ngày {{ doc.relieving_date }}: chuẩn bị bàn giao, xóa vân tay, quyết định chấm dứt hợp đồng.</p>")


def bao_cao(erp, ten, ref, sql, bo_loc, vai_tro):
    d = {"report_name": ten, "ref_doctype": ref, "report_type": "Query Report", "is_standard": "No", "module": MODULE, "query": sql,
         "filters": bo_loc, "roles": [{"role": r} for r in vai_tro]}
    if erp.co_ton_tai("Report", ten):
        erp.cap_nhat("Report", ten, {k: v for k, v in d.items() if k != "report_name"})
    else:
        erp.tao("Report", {"doctype": "Report", **d}, khoa=ten)


def bao_cao_va_quyen(erp):
    print("\n=== C6 #2 báo cáo Tăng ca lũy kế ===")
    bao_cao(erp, "CKKLT Tăng ca lũy kế", "Attendance", SQL_LUY_KE,
            [{"fieldname": "den_ngay", "label": "Tính đến ngày", "fieldtype": "Date", "mandatory": 1}],
            ["HR User", "HR Manager", "Accounts Manager", "System Manager"])
    print("\n=== Quyền (Custom DocPerm): kế toán làm bảng lương; K2 xem tăng ca đã duyệt ===")
    ke_toan = ["read", "write", "create", "submit", "report", "export", "print", "email"]
    for dt in ("Payroll Entry", "Overtime Slip", "Salary Slip"):
        quyen(erp, dt, "Accounts Manager", bat=ke_toan)
    for dt in ("Employee", "Salary Structure Assignment", "Salary Structure", "Attendance", "Additional Salary"):
        quyen(erp, dt, "Accounts Manager", bat=["read", "report"] + (["write", "create", "submit"] if dt == "Additional Salary" else []))
    quyen(erp, "Shift Assignment", "Manufacturing Manager", bat=["read", "report"])
    quyen(erp, "Salary Slip", "HR Manager", bat=["read", "write", "submit", "report", "export"])


def main():
    erp = ERPNext()
    cai_dat(erp)
    tai_khoan_luong(erp)
    vai_tro_va_user(erp)
    truong_va_ma(erp)
    luong(erp)
    tang_ca(erp)
    ca_lam(erp)
    loai_phep(erp)
    duyet_tang_ca(erp)
    nhac_viec(erp)
    bao_cao_va_quyen(erp)
    print("\nXong K6 cấu hình.")


if __name__ == "__main__":
    main()

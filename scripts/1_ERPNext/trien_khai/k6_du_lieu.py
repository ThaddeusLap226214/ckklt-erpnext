"""K6 — dữ liệu mẫu (không vào fixtures): 12 nhân viên của kịch bản tháng 11, cấu trúc lương gán cho 3 người, ngày phép, dự án thử, file chấm công 25 ngày.

Mọi số lương, giờ cộng dồn là **Giả định** của mô hình doanh nghiệp (G13 lương, G30 cộng dồn). Tên người là tên mẫu (xưởng chưa đưa tên thật).
Không nạp: ngày tăng ca 19, 20/11 (nghiệm thu nạp sau khi giám đốc duyệt), NV-031 ngày 03/11 chỉ có lượt vào (quên quét ra), NV-031 phép 23–24/11.
Chạy lại được (bỏ qua cái đã có).
    python -X utf8 scripts/1_ERPNext/trien_khai/k6_du_lieu.py
"""

from datetime import date, timedelta

import _moi_truong

_moi_truong.nap_env()

from erp_client import ERPNext  # noqa: E402

CTY = "Cơ khí Kim loại tấm"
LICH = "Lịch làm việc xưởng 2026"
CAU_TRUC = "CKKLT Lương theo công"
QUAN_DOC = "quandoc@ckklt.local"
PHONG_BAN = "Production - CKKLT"
DU_AN_THU = "K6 thử: tăng ca Đơn 3 (HĐ-26/130/BVD)"

# (mã NV, tên mẫu, chức danh, lương tháng chuẩn 26 công hoặc None, giờ tăng ca cộng dồn 01/01–31/10 (G30), ca mặc định)
NHAN_VIEN = [
    ("NV-014", "Thợ CNC 014 (mẫu)", "Thợ CNC", 11_500_000, 0, "Ca 1"),
    ("NV-022", "Thợ hàn 022 (mẫu)", "Thợ hàn", 10_920_000, 31, "Ca 1"),
    ("NV-023", "Thợ hàn 023 (mẫu)", "Thợ hàn", None, 24, None),
    ("NV-024", "Thợ hàn 024 (mẫu)", "Thợ hàn", None, 18, None),
    ("NV-025", "Thợ mài 025 (mẫu)", "Thợ mài", None, 40, None),
    ("NV-026", "Thợ mài 026 (mẫu)", "Thợ mài", None, 12, None),
    ("NV-027", "Thợ mài 027 (mẫu)", "Thợ mài", None, 22, None),
    ("NV-031", "Thợ lắp 031 (mẫu)", "Thợ lắp", 9_500_000, 15, "Ca 1"),
    ("NV-032", "Thợ lắp 032 (mẫu)", "Thợ lắp", None, 9, None),
    ("NV-033", "Thợ lắp 033 (mẫu)", "Thợ lắp", None, 36, None),
    ("NV-034", "Thợ lắp 034 (mẫu)", "Thợ lắp", None, 20, None),
]
BA_NGUOI = ("NV-014", "NV-022", "NV-031")
# ngày không nạp lượt quét thường (nghiệm thu nạp riêng)
BO_QUA = {"NV-022": {date(2026, 11, 19)}, "NV-031": {date(2026, 11, 20), date(2026, 11, 23), date(2026, 11, 24)}}


def ngay_lam_thang_11():
    d = date(2026, 11, 1)
    while d.month == 11:
        if d.weekday() != 6:  # Chủ nhật nghỉ (khớp Lịch làm việc xưởng 2026)
            yield d
        d += timedelta(days=1)


def luot_quet(ma, d):
    """Giờ vào, ra mẫu; riêng NV-014 ngày 03/11 đúng kịch bản (07:24–16:35)."""
    if ma == "NV-014" and d == date(2026, 11, 3):
        return "07:24:00", "16:35:00"
    vao = f"07:{20 + (d.day * 3) % 9:02d}:00"
    ra = f"16:{31 + (d.day * 7) % 9:02d}:00"
    return vao, ra


def nen(erp):
    print("\n=== Lịch nghỉ của công ty (Holiday List Assignment: Frappe HR v16 tra lịch qua chứng từ này, không qua ô trên Employee) ===")
    if not erp.danh_sach("Holiday List Assignment", loc=[["applicable_for", "=", "Company"], ["assigned_to", "=", CTY], ["docstatus", "=", 1]], truong=["name"]):
        erp.tao("Holiday List Assignment", {"doctype": "Holiday List Assignment", "applicable_for": "Company", "assigned_to": CTY,
                                            "holiday_list": LICH, "from_date": "2026-01-01", "docstatus": 1}, khoa="-")
    print("\n=== Chức danh ===")
    for ten in {nv[2] for nv in NHAN_VIEN}:
        erp.tao("Designation", {"doctype": "Designation", "designation_name": ten}, khoa=ten)


def nhan_vien(erp):
    print("\n=== C1 #1 hồ sơ nhân viên (tên = mã NV vì HR Settings: Employee Number) ===")
    for ma, ten, chuc, _luong, _dn, ca in NHAN_VIEN:
        d = {"doctype": "Employee", "employee_number": ma, "first_name": ten, "gender": "Male", "date_of_birth": "1995-01-01",
             "date_of_joining": "2025-01-01", "company": CTY, "status": "Active", "department": PHONG_BAN, "designation": chuc,
             "holiday_list": LICH, "attendance_device_id": ma[3:], "leave_approver": QUAN_DOC, "ckklt_tang_ca_dau_nam": _dn}
        if ca:
            d["default_shift"] = ca
        ten_that = erp.tao("Employee", d, khoa=ma)
        if ten_that != ma:
            raise SystemExit(f"Tên nhân viên {ten_that} khác mã {ma}: kiểm HR Settings (Employee Number)")


def gan_luong(erp):
    print("\n=== C1 #3 gán cấu trúc lương (giám đốc Submit) ===")
    for ma, _t, _c, luong, _dn, _ca in NHAN_VIEN:
        if not luong:
            continue
        if erp.danh_sach("Salary Structure Assignment", loc=[["employee", "=", ma], ["docstatus", "=", 1]], truong=["name"]):
            print(f"[API] Salary Structure Assignment của {ma} đã có, bỏ qua")
            continue
        erp.tao("Salary Structure Assignment", {"doctype": "Salary Structure Assignment", "employee": ma, "salary_structure": CAU_TRUC,
                                                "from_date": "2026-01-01", "base": luong, "company": CTY, "docstatus": 1}, khoa="-")


def ngay_phep(erp):
    print("\n=== C4 #2 cấp 12 ngày phép năm 2026 (Giả định G-K6-2) ===")
    for ma, *_ in NHAN_VIEN:
        if erp.danh_sach("Leave Allocation", loc=[["employee", "=", ma], ["leave_type", "=", "Phép năm"], ["docstatus", "=", 1]], truong=["name"]):
            continue
        erp.tao("Leave Allocation", {"doctype": "Leave Allocation", "employee": ma, "leave_type": "Phép năm", "from_date": "2026-01-01",
                                     "to_date": "2026-12-31", "new_leaves_allocated": 12, "docstatus": 1}, khoa="-")


def du_an_thu(erp):
    print("\n=== Dự án thử để nghiệm thu H3 (không đụng PROJ-0002 của K7) ===")
    co = erp.danh_sach("Project", loc=[["project_name", "=", DU_AN_THU]], truong=["name"])
    if co:
        print(f"[API] Project '{DU_AN_THU}' đã có: {co[0]['name']}")
        return co[0]["name"]
    return erp.tao("Project", {"doctype": "Project", "project_name": DU_AN_THU, "company": CTY, "status": "Open"}, khoa="-")


def cham_cong(erp):
    print("\n=== C3 #2 file máy chấm công tháng 11 (lượt quét thường; mỗi dòng một lượt) ===")
    da_co = {(r["employee"], str(r["time"])) for r in erp.danh_sach("Employee Checkin", loc=[["employee", "in", list(BA_NGUOI)]],
                                                                      truong=["employee", "time"], gioi_han=1000)}
    moi = 0
    for ma in BA_NGUOI:
        for d in ngay_lam_thang_11():
            if d in BO_QUA.get(ma, set()):
                continue
            vao, ra = luot_quet(ma, d)
            luot = [vao] if (ma == "NV-031" and d == date(2026, 11, 3)) else [vao, ra]
            for gio in luot:
                t = f"{d.isoformat()} {gio}"
                if (ma, t) in da_co:
                    continue
                erp.tao("Employee Checkin", {"doctype": "Employee Checkin", "employee": ma, "time": t, "device_id": "May-VanTay-01"}, khoa="-")
                moi += 1
    print(f"[API] Đã nạp {moi} lượt quét mới")


def main():
    erp = ERPNext()
    nen(erp)
    nhan_vien(erp)
    gan_luong(erp)
    ngay_phep(erp)
    du_an_thu(erp)
    cham_cong(erp)
    print("\nXong K6 dữ liệu.")


if __name__ == "__main__":
    main()

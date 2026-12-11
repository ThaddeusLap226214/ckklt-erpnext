"""K6 + K9.C3 — nghiệm thu bằng REST, đăng nhập đúng user mẫu (hanhchinh@ nhập, giamdoc@ duyệt, quandoc@ duyệt phép / xem, ketoan@ làm lương).

  0  hạ tầng: Frappe HR đã cài, các khối khác còn mở được, cấu hình đã có
  A  tăng ca Đơn 3 (ngày ⑦ 17–21/11): 10 phiếu, trần 4/40/200, duyệt, nhập file máy, giờ thực, H3 vào chi phí đơn
  B  bảng công → lương tháng 11 (ngày ⑧ 01–05/12): phép, ngày quên quét, bảng công, Payroll Entry, phiếu lương 3 người
  C2 tuyển dụng: Job Applicant → nhân viên (có sẵn)
K9.C3 (xuất bảng lương sang Excel cho MISA) nghiệm thu riêng ở k9_nghiem_thu_c3.py, chạy sau file này.
Chạy lại được: bước nào đã làm thì dùng lại chứng từ có sẵn. Mọi ô thử (cộng dồn 198, phiếu nháp thử trần tháng) được trả về như cũ cuối script.
Cần chạy trước: k6_cau_hinh.py, k6_du_lieu.py.
    python -X utf8 scripts/1_ERPNext/trien_khai/k6_nghiem_thu.py
"""

import json
import os
import urllib.parse
from datetime import date
from pathlib import Path

import _moi_truong

_moi_truong.nap_env()

import k6_du_lieu  # noqa: E402
from erp_client import ERPNext, LoiERP  # noqa: E402

KQ_FILE = Path(__file__).with_name("k6_nghiem_thu_ket_qua.json")
MAU = Path(__file__).resolve().parents[3] / "docs" / "3-module" / "K9-dong-bo-misa" / "mau"
HOM_NAY = date.today().isoformat()

CTY = "Cơ khí Kim loại tấm"
CA_TC = "Ca 1 tăng ca"
DU_AN = k6_du_lieu.DU_AN_THU
GUI, DUYET, TRA = "CKKLT Gửi giám đốc duyệt tăng ca", "CKKLT Duyệt tăng ca", "CKKLT Trả lại phiếu tăng ca"

# phiếu NS5 TC-26/1118-01: (mã NV, ngày tăng ca, cộng dồn 01/01–31/10 theo G30, năm sau phiếu, còn trong năm)
PHIEU = [("NV-022", "2026-11-19"), ("NV-023", "2026-11-19"), ("NV-024", "2026-11-19"), ("NV-025", "2026-11-19"), ("NV-026", "2026-11-19"),
         ("NV-027", "2026-11-19"), ("NV-031", "2026-11-20"), ("NV-032", "2026-11-20"), ("NV-033", "2026-11-20"), ("NV-034", "2026-11-20")]
DAU_NAM = {"NV-022": 31, "NV-023": 24, "NV-024": 18, "NV-025": 40, "NV-026": 12, "NV-027": 22, "NV-031": 15, "NV-032": 9, "NV-033": 36, "NV-034": 20}
NAM_SAU = [35, 28, 22, 44, 16, 26, 19, 13, 40, 24]
CON_NAM = [165, 172, 178, 156, 184, 174, 181, 187, 160, 176]

# bảng lương tháng 11 tính tay (đồng): lương công, tăng ca, ăn ca, bảo hiểm, thực lĩnh
LUONG = {"NV-014": (11_057_692, 0, 625_000, 1_207_500, 10_475_192),
         "NV-022": (10_500_000, 315_000, 625_000, 1_146_600, 10_293_400),
         "NV-031": (9_134_615, 274_038, 575_000, 997_500, 8_986_153)}
CONG = {"NV-014": 25, "NV-022": 25, "NV-031": 23}

ket_qua = []
ghi_chu = []


def ur(dt, ten):
    return f"/api/resource/{urllib.parse.quote(dt)}/{urllib.parse.quote(str(ten))}"


def phien(user):
    return ERPNext(user=f"{user}@ckklt.local", password=os.environ["CKKLT_USER_PASSWORD"])


def tieu_de(s):
    print(f"\n=== {s} ===")


def so(kb, muc, mong, may, chung_tu="", dung_sai=0.5):
    mong = sorted(mong) if isinstance(mong, set) else mong
    may = sorted(may) if isinstance(may, set) else may
    nums = isinstance(mong, (int, float)) and isinstance(may, (int, float)) and not isinstance(mong, bool)
    khop = (abs(float(mong) - float(may)) <= dung_sai) if nums else mong == may
    ket_qua.append({"kb": kb, "muc": muc, "mong_doi": mong, "may_ra": may, "chung_tu": chung_tu, "khop": bool(khop)})
    if nums:
        print(f"    [{'KHỚP' if khop else 'LỆCH'}] {muc}: mong đợi {mong:,.2f} | máy {may:,.2f}")
    else:
        print(f"    [{'KHỚP' if khop else 'LỆCH'}] {muc}: mong đợi {mong} | máy {may}")


def bi_chan(ham):
    """Trả về (bị chặn?, nội dung lỗi rút gọn)."""
    try:
        ham()
        return False, ""
    except LoiERP as e:
        t = str(e)
        try:
            ex = json.loads(t[t.index("{"):]).get("exception", "") if "{" in t else t
        except Exception:
            ex = t
        return True, ex


def thong_diep(loi_json):
    """Rút `_server_messages` (nội dung throw) từ phản hồi lỗi để đọc được câu báo."""
    try:
        j = json.loads(loi_json[loi_json.index("{"):])
        ms = json.loads(j.get("_server_messages", "[]"))
        return " | ".join(json.loads(m).get("message", "") for m in ms) or j.get("exception", "")
    except Exception:
        return loi_json[:300]


def bi_chan_loi(ham):
    try:
        ham()
        return False, ""
    except LoiERP as e:
        return True, thong_diep(str(e))


def chay_bc(erp, ten, loc):
    kq = erp.goi_ham("frappe.desk.query_report.run", {"report_name": ten, "filters": loc})["message"]
    nhan = [c["label"] for c in kq["columns"]]
    cot = [c["fieldname"] for c in kq["columns"]]
    dong = [{n: (r.get(c) if isinstance(r, dict) else r[i]) for i, (n, c) in enumerate(zip(nhan, cot))} for r in kq["result"] if r]
    return nhan, dong, kq


def tai_excel(erp, ten, loc):
    data = urllib.parse.urlencode({"report_name": ten, "file_format_type": "Excel", "filters": json.dumps(loc)}).encode()
    req = urllib.request.Request(erp.url + "/api/method/frappe.desk.query_report.export_query", data=data, method="POST")
    with erp.opener.open(req) as r:
        b = r.read()
    ws = openpyxl.load_workbook(io.BytesIO(b)).active
    dong = [list(r) for r in ws.iter_rows(values_only=True) if any(v not in (None, "") for v in r)]
    return dong[0], dong[1:], b


def luu_mau(ten_file, noi_dung):
    MAU.mkdir(parents=True, exist_ok=True)
    (MAU / ten_file).write_bytes(noi_dung)


def hanh_dong(erp, doc, action):
    return erp._goi("POST", "/api/method/frappe.model.workflow.apply_workflow", {"doc": json.dumps(doc), "action": action})["message"]


def phieu_tang_ca(erp, ma, ngay, du_an=None, gio=4):
    d = {"doctype": "Shift Assignment", "employee": ma, "shift_type": CA_TC, "start_date": ngay, "end_date": ngay, "company": CTY, "status": "Active",
         "ckklt_gio_tang_ca_du_kien": gio}
    if du_an:
        d["ckklt_project"] = du_an
    return d


def tim_phieu(adm, ma, ngay):
    r = adm.danh_sach("Shift Assignment", loc=[["employee", "=", ma], ["start_date", "=", ngay], ["shift_type", "=", CA_TC], ["docstatus", "<", 2]],
                      truong=["name", "docstatus", "workflow_state", "ckklt_project", "ckklt_gio_tang_ca_du_kien"])
    return r[0] if r else None


def cham_luot(adm, ma, ngay, vao, ra):
    for gio in (vao, ra):
        t = f"{ngay} {gio}"
        if not adm.danh_sach("Employee Checkin", loc=[["employee", "=", ma], ["time", "=", t]], truong=["name"]):
            adm.tao("Employee Checkin", {"doctype": "Employee Checkin", "employee": ma, "time": t, "device_id": "May-VanTay-01"}, khoa="-")


def xu_ly_cong(adm, *ca):
    for c in ca:
        adm.cap_nhat("Shift Type", c, {"last_sync_of_checkin": "2026-11-30 23:59:00"})
        doc = adm.lay("Shift Type", c)
        adm._goi("POST", "/api/method/run_doc_method", {"docs": json.dumps(doc), "method": "process_auto_attendance",
                                                         "args": json.dumps({"is_manually_triggered": 1})})


def attendance(adm, ma, ngay):
    r = adm.danh_sach("Attendance", loc=[["employee", "=", ma], ["attendance_date", "=", ngay], ["docstatus", "=", 1]],
                      truong=["name", "status", "working_hours", "overtime_type", "actual_overtime_duration", "standard_working_hours", "shift", "leave_type"])
    return r[0] if r else None


def ts_cua(adm, ma):
    # chỉ Timesheet đến 30/11: sau đó luồng trọn (luong_tron.py) chấm tăng ca tháng 12 cho cùng người
    return adm.danh_sach("Timesheet", loc=[["employee", "=", ma], ["docstatus", "=", 1], ["start_date", "<=", "2026-11-30"]], truong=["name", "total_costing_amount", "total_hours"])


# ---------------------------------------------------------------- 0
def kb_0(adm):
    tieu_de("0 — hạ tầng: Frappe HR và các khối khác")
    v = adm.phien_ban()
    so("0", "App hrms có trong site (bench list-apps)", True, "hrms" in v, f"hrms {v.get('hrms', {}).get('version', '?')}")
    so("0", "Các khối khác vẫn mở được qua REST: Sales Order, Work Order, Asset, Purchase Invoice (đọc 1 bản ghi)", True,
       all(len(adm.danh_sach(d, truong=["name"], gioi_han=1)) == 1 for d in ("Sales Order", "Work Order", "Asset", "Purchase Invoice")))
    so("0", "Ba Server Script CKKLT đang bật", 3, len(adm.danh_sach("Server Script", loc=[["name", "like", "CKKLT%"], ["disabled", "=", 0]], truong=["name"])))
    w = adm.lay("Workflow", "CKKLT Duyệt tăng ca")
    so("0", "Workflow 'CKKLT Duyệt tăng ca' đang bật, gắn Shift Assignment, 3 trạng thái, 3 bước chuyển", [1, "Shift Assignment", 3, 3],
       [w["is_active"], w["document_type"], len(w["states"]), len(w["transitions"])])
    so("0", "Hai Notification (hạn hợp đồng 30 ngày trước, ngày nghỉ việc 7 ngày trước)", [30, 7],
       [adm.lay("Notification", "CKKLT Hợp đồng sắp hết hạn")["days_in_advance"], adm.lay("Notification", "CKKLT Sắp đến ngày nghỉ việc")["days_in_advance"]])
    ot = adm.lay("Overtime Type", "Tăng ca ngày thường")
    so("0", "Overtime Type: trần ngày 4, hệ số 1,5, tính theo thành phần Lương công, ra Tiền tăng ca",
       [4.0, 1.5, "Salary Component Based", "Tiền tăng ca"],
       [ot["maximum_overtime_hours_allowed"], ot["standard_multiplier"], ot["overtime_calculation_method"], ot["overtime_salary_component"]])
    so("0", "Ca 1 tăng ca (07:30–16:30) chỉ ca này bật tăng ca", [True, False, False],
       [adm.lay("Shift Type", CA_TC)["allow_overtime"] == 1, adm.lay("Shift Type", "Ca 1")["allow_overtime"] == 1, adm.lay("Shift Type", "Ca 2")["allow_overtime"] == 1])
    so("0", "Loại phép năm 12 ngày (Giả định G-K6-2), 12 nhân viên ở dữ liệu mẫu (tên = mã NV)", [12.0, 11],
       [adm.lay("Leave Type", "Phép năm")["max_leaves_allowed"], len(adm.danh_sach("Employee", loc=[["name", "like", "NV-%"]], truong=["name"]))])
    ss = adm.lay("Salary Structure", "CKKLT Lương theo công")
    so("0", "Cấu trúc lương: lương KHÔNG theo Timesheet (H3 không tính hai lần); 2 khoản thu, 1 khoản trừ", [0, 2, 1],
       [ss["salary_slip_based_on_timesheet"], len(ss["earnings"]), len(ss["deductions"])])


# ---------------------------------------------------------------- C2
def kb_c2(adm, hc):
    tieu_de("C2 — tuyển dụng: Job Applicant → Tạo → Nhân viên (có sẵn)")
    ten = "Ứng viên thay NV-041 (mẫu)"
    co = adm.danh_sach("Job Applicant", loc=[["applicant_name", "=", ten]], truong=["name"])
    ung = co[0]["name"] if co else hc.tao("Job Applicant", {"doctype": "Job Applicant", "applicant_name": ten, "email_id": "ungvien.mau@example.com",
                                                          "designation": "Thợ lắp", "status": "Accepted"}, khoa="-")
    nv = hc.goi_ham("hrms.hr.doctype.job_applicant.job_applicant.make_employee", {"source_name": ung})["message"]
    so("C2", "hanhchinh@ ghi người nộp hồ sơ (Job Applicant, Accepted); nút Tạo → Nhân viên điền sẵn tên", [ten, ten], [nv.get("first_name"), nv.get("employee_name")], ung)


# ---------------------------------------------------------------- A
def kb_a(adm, hc, gd, qd):
    tieu_de("A — tăng ca Đơn 3, tuần 17–21/11 (C5 → C6, H3)")
    du_an = adm.danh_sach("Project", loc=[["project_name", "=", DU_AN]], truong=["name"])[0]["name"]
    # --- thử vượt trần TRƯỚC khi nhập phiếu thật: NV-014 (người không có phiếu nào)
    print("  -- thử vượt trần")
    ten_nv14 = "NV-014"
    adm._goi("PUT", ur("Employee", ten_nv14), {"ckklt_tang_ca_dau_nam": 198})
    try:
        chan, msg = bi_chan_loi(lambda: hc.tao("Shift Assignment", phieu_tang_ca(hc, ten_nv14, "2026-11-21", du_an), khoa="-"))
        so("A", "Thử vượt năm: NV-014 cộng dồn 198 (minh họa) + 4 giờ = 202 > 200 → không lưu", True, chan, msg[:160])
        so("A", "Câu báo nêu 'còn được thêm 2 giờ'", True, "còn được thêm 2 giờ" in msg, msg[:200])
        _, dong, _ = chay_bc(hc, "CKKLT Tăng ca lũy kế", {"den_ngay": "2026-11-30"})
        l = next(r for r in dong if r["Mã NV"] == ten_nv14)
        so("A", "Báo cáo Tăng ca lũy kế tô cảnh báo cho 198 giờ (≥ 160 = 80% trần năm)", "Từ 80% trần (cảnh báo vàng)", l["Cảnh báo"])
    finally:
        adm._goi("PUT", ur("Employee", ten_nv14), {"ckklt_tang_ca_dau_nam": 0})
    chan, msg = bi_chan_loi(lambda: hc.tao("Shift Assignment", phieu_tang_ca(hc, ten_nv14, "2026-11-21", du_an, gio=5), khoa="-"))
    so("A", "Thử vượt ngày: 5 giờ > 4 giờ/ngày → không lưu", True, chan and "trần 4 giờ/ngày" in msg, msg[:160])
    # thử trần tháng: 9 dòng nháp x 4 giờ = 36; dòng 10 (40) lưu được; dòng 11 (44) bị chặn
    nhap = []
    try:
        ngay_thu = ["2026-11-02", "2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06", "2026-11-07", "2026-11-09", "2026-11-10", "2026-11-11"]
        for n in ngay_thu:
            nhap.append(hc.tao("Shift Assignment", phieu_tang_ca(hc, ten_nv14, n), khoa="-"))
        nhap.append(hc.tao("Shift Assignment", phieu_tang_ca(hc, ten_nv14, "2026-11-12"), khoa="-"))
        so("A", "Thử trần tháng: 9 dòng x 4 giờ rồi dòng thứ 10 → 40 giờ vừa đủ, lưu được", 10, len(nhap))
        chan, msg = bi_chan_loi(lambda: hc.tao("Shift Assignment", phieu_tang_ca(hc, ten_nv14, "2026-11-13"), khoa="-"))
        so("A", "Dòng thứ 11 → 44 giờ > 40 giờ/tháng → không lưu, báo còn được thêm 0", True, chan and "trần 40 giờ/tháng, còn được thêm 0 giờ" in msg, msg[:200])
        chan, msg = bi_chan_loi(lambda: hc.tao("Shift Assignment", {**phieu_tang_ca(hc, ten_nv14, "2026-11-14"), "end_date": "2026-11-15"}, khoa="-"))
        so("A", "Dòng nhiều ngày (14–15/11) bị từ chối, mỗi dòng một ngày", True, chan and "chỉ một ngày" in msg, msg[:160])
    finally:
        for n in nhap:
            adm._goi("DELETE", ur("Shift Assignment", n))
    so("A", "Phiếu nháp thử đã xóa, NV-014 không còn phiếu nào", 0, len(adm.danh_sach("Shift Assignment", loc=[["employee", "=", ten_nv14], ["docstatus", "<", 2]], truong=["name"])))

    # --- 10 dòng phiếu TC-26/1118-01
    print("  -- nhập 10 dòng phiếu")
    tao_moi = 0
    for ma, ngay in PHIEU:
        if not tim_phieu(adm, ma, ngay):
            hc.tao("Shift Assignment", phieu_tang_ca(hc, ma, ngay, du_an), khoa="-")
            tao_moi += 1
    cac = [tim_phieu(adm, ma, ngay) for ma, ngay in PHIEU]
    so("A", "10 dòng phiếu đã lưu (mỗi người một dòng, mỗi dòng 4 giờ, gắn Đơn 3)", 10, len([p for p in cac if p and p["ckklt_project"] == du_an]), f"mới tạo {tao_moi}")
    so("A", "Tổng giờ-người của phiếu = 10 x 4", 40, sum(p["ckklt_gio_tang_ca_du_kien"] for p in cac))
    # trình, duyệt
    thu_duyet_sai = None
    for i, (ma, ngay) in enumerate(PHIEU):
        p = tim_phieu(adm, ma, ngay)
        if p["workflow_state"] == "CKKLT Tăng ca nháp":
            hanh_dong(hc, hc.lay("Shift Assignment", p["name"]), GUI)
        p = tim_phieu(adm, ma, ngay)
        if p["workflow_state"] == "CKKLT Tăng ca chờ giám đốc":
            if thu_duyet_sai is None:
                thu_duyet_sai = bi_chan(lambda: hanh_dong(hc, hc.lay("Shift Assignment", p["name"]), DUYET))[0]
            hanh_dong(gd, gd.lay("Shift Assignment", p["name"]), DUYET)
    if thu_duyet_sai is not None:
        so("A", "hanhchinh@ không tự bấm Duyệt (chỉ giamdoc@ có vai trò HR Manager)", True, thu_duyet_sai)
    cac = [tim_phieu(adm, ma, ngay) for ma, ngay in PHIEU]
    so("A", "Sau giamdoc@ Duyệt: 10 dòng đã duyệt (docstatus 1, 'CKKLT Tăng ca đã duyệt')", [1, "CKKLT Tăng ca đã duyệt"] * 10,
       [x for p in cac for x in (p["docstatus"], p["workflow_state"])])
    # K2 xem
    ds = qd.danh_sach("Shift Assignment", loc=[["shift_type", "=", CA_TC], ["docstatus", "=", 1], ["start_date", "between", ["2026-11-17", "2026-11-21"]], ["ckklt_project", "=", du_an]],
                      truong=["employee", "start_date", "ckklt_gio_tang_ca_du_kien"])
    so("A", "K2: quandoc@ lọc danh sách tăng ca đã duyệt 17–21/11: 10 dòng", 10, len(ds))
    so("A", "K2: năng lực thêm = 10 dòng x 4 giờ", 40, sum(r["ckklt_gio_tang_ca_du_kien"] for r in ds))

    # --- nhập file máy tối 19, 20/11, gộp công
    print("  -- nhập file máy và gộp công")
    for ma, ngay in PHIEU:
        cham_luot(adm, ma, ngay, "07:30:00", "20:30:00")
    xu_ly_cong(adm, CA_TC, "Ca 1")
    at = {ma: attendance(adm, ma, ngay) for ma, ngay in PHIEU}
    a22 = at["NV-022"]
    so("A", "NV-022 ngày 19/11: giờ làm (07:30 → 20:30 = 13 giờ)", 13.0, a22["working_hours"], dung_sai=0.05)
    so("A", "NV-022 ngày 19/11: giờ chuẩn của ca (16:30 − 07:30)", 9.0, a22["standard_working_hours"])
    so("A", "NV-022 ngày 19/11: giờ tăng ca thực = 13 − 9", 4.0, a22["actual_overtime_duration"], "Attendance " + a22["name"], dung_sai=0.05)
    so("A", "Cả 10 người có giờ tăng ca thực 4", [4.0] * 10, [round(at[ma]["actual_overtime_duration"], 1) for ma, _ in PHIEU])
    # H3
    ts = {ma: ts_cua(adm, ma) for ma, _ in PHIEU}
    so("A", "H3: mỗi người một Timesheet 4 giờ x 76.000", [304000.0] * 10, [sum(t["total_costing_amount"] for t in ts[ma]) for ma, _ in PHIEU])
    so("A", "H3: tổng 10 người = 40 x 76.000", 3_040_000, sum(sum(t["total_costing_amount"] for t in ts[ma]) for ma, _ in PHIEU))
    pj = adm.lay("Project", du_an)
    so("A", f"Chi phí hồ sơ đơn thử {du_an} tăng 3.040.000 (khớp K7 kịch bản B 'Trừ tăng ca')", 3_040_000, pj["total_costing_amount"], du_an)
    # không đơn → không Timesheet
    ma_kd = "HR-EMP-00001"
    if not tim_phieu(adm, ma_kd, "2026-11-21"):
        hc.tao("Shift Assignment", phieu_tang_ca(hc, ma_kd, "2026-11-21"), khoa="-")
    p = tim_phieu(adm, ma_kd, "2026-11-21")
    if p["workflow_state"] == "CKKLT Tăng ca nháp":
        hanh_dong(hc, hc.lay("Shift Assignment", p["name"]), GUI)
    p = tim_phieu(adm, ma_kd, "2026-11-21")
    if p["workflow_state"] == "CKKLT Tăng ca chờ giám đốc":
        hanh_dong(gd, gd.lay("Shift Assignment", p["name"]), DUYET)
    cham_luot(adm, ma_kd, "2026-11-21", "07:30:00", "20:30:00")
    xu_ly_cong(adm, CA_TC)
    a = attendance(adm, ma_kd, "2026-11-21")
    so("A", "Tăng ca chung (phiếu không ghi đơn): Attendance vẫn có 4 giờ thực", 4.0, a["actual_overtime_duration"], "Attendance " + a["name"], dung_sai=0.05)
    so("A", "Tăng ca chung: không sinh Timesheet", 0, len(ts_cua(adm, ma_kd)))
    so("A", "Hồ sơ đơn không đổi sau tăng ca chung", 3_040_000, adm.lay("Project", du_an)["total_costing_amount"])
    # báo cáo lũy kế
    nhan, dong, _ = chay_bc(hc, "CKKLT Tăng ca lũy kế", {"den_ngay": "2026-11-30"})
    byma = {r["Mã NV"]: r for r in dong}
    so("A", "Báo cáo Tăng ca lũy kế: giờ tháng 11 của 10 người", [4.0] * 10, [byma[ma]["Giờ tháng"] for ma, _ in PHIEU])
    so("A", "Báo cáo: còn trong tháng (40 − 4)", [36.0] * 10, [byma[ma]["Còn trong tháng (trần 40)"] for ma, _ in PHIEU])
    so("A", "Báo cáo: giờ năm sau phiếu = cộng dồn + 4", NAM_SAU, [byma[ma]["Giờ năm"] for ma, _ in PHIEU])
    so("A", "Báo cáo: còn trong năm (200 − giờ năm)", CON_NAM, [byma[ma]["Còn trong năm (trần 200)"] for ma, _ in PHIEU])
    so("A", "Báo cáo: không ai bị cảnh báo (cao nhất NV-025 = 44 giờ)", [""] * 10, [byma[ma]["Cảnh báo"] for ma, _ in PHIEU])
    so("A", "Quyền: giamdoc@ mở được báo cáo Tăng ca lũy kế; quandoc@ (chỉ xem phiếu đã duyệt, không xem công) bị chặn", [True, True],
       [bool(chay_bc(gd, "CKKLT Tăng ca lũy kế", {"den_ngay": "2026-11-30"})[1]), bi_chan(lambda: chay_bc(qd, "CKKLT Tăng ca lũy kế", {"den_ngay": "2026-11-30"}))[0]])


# ---------------------------------------------------------------- B
def kb_b(adm, hc, gd, qd, kt):
    tieu_de("B — bảng công → lương tháng 11 (C3 → C7 → C8)")
    # C4: phép
    la = adm.danh_sach("Leave Application", loc=[["employee", "=", "NV-031"], ["from_date", "=", "2026-11-23"], ["docstatus", "=", 1]], truong=["name", "status", "total_leave_days"])
    so("B", "C4: đơn nghỉ phép NV-031 23–24/11 do quandoc@ duyệt (Approved, đã Submit), 2 ngày", ["Approved", 2.0],
       [la[0]["status"], la[0]["total_leave_days"]] if la else None, la[0]["name"] if la else "")
    so("B", "C4: duyệt xong tự có công 'On Leave' 23 và 24/11 (phép năm)", ["On Leave", "On Leave"],
       [attendance(adm, "NV-031", d)["status"] if attendance(adm, "NV-031", d) else None for d in ("2026-11-23", "2026-11-24")])
    sd = qd.goi_ham("hrms.hr.doctype.leave_application.leave_application.get_leave_balance_on",
                    {"employee": "NV-031", "leave_type": "Phép năm", "date": "2026-12-01"})["message"]
    so("B", "C4: sổ phép NV-031: 12 − 2 = 10 ngày còn", 10.0, sd)
    # C3: quên quét
    a = adm.danh_sach("Attendance", loc=[["employee", "=", "NV-031"], ["attendance_date", "=", "2026-11-03"], ["docstatus", "<", 2]], truong=["name", "status", "working_hours", "docstatus"])
    if a and a[0]["status"] == "Absent":
        hc._goi("PUT", ur("Attendance", a[0]["name"]), {"docstatus": 2})
        moi = hc.tao("Attendance", {"doctype": "Attendance", "employee": "NV-031", "attendance_date": "2026-11-03", "status": "Present", "shift": "Ca 1",
                                    "company": CTY, "in_time": "2026-11-03 07:28:00", "out_time": "2026-11-03 16:30:00", "docstatus": 1}, khoa="-")
    a = attendance(adm, "NV-031", "2026-11-03")
    if not adm.danh_sach("Comment", loc=[["reference_doctype", "=", "Attendance"], ["reference_name", "=", a["name"]], ["comment_type", "=", "Comment"]], truong=["name"]):
        hc.goi_ham("frappe.desk.form.utils.add_comment", {"reference_doctype": "Attendance", "reference_name": a["name"], "comment_email": "hanhchinh@ckklt.local",
                                                          "comment_by": "Hành chính – nhân sự",
                                                          "content": "Quên quét ra ngày 03/11: quản đốc xác nhận ra 16:30 (nói với hành chính ngày 01/12). Sửa bởi hanhchinh@."})
    so("B", "C3: sau sửa, NV-031 ngày 03/11 là Present (hanhchinh@ hủy bản Absent, tạo lại)", "Present", a["status"], a["name"])
    cu = adm.danh_sach("Attendance", loc=[["employee", "=", "NV-031"], ["attendance_date", "=", "2026-11-03"], ["docstatus", "=", 2]], truong=["name", "status", "working_hours"])
    so("B", "C3: ngày 03/11 chỉ có lượt vào → máy đã gộp thành Absent, giờ làm 0; bản đó đã hủy (docstatus 2), không bị xóa", ["Absent", 0.0],
       [cu[0]["status"], cu[0]["working_hours"]] if cu else None, cu[0]["name"] if cu else "")
    so("B", "C3: có ghi chú (Comment) ai xác nhận trên ngày công vừa sửa", True,
       len(adm.danh_sach("Comment", loc=[["reference_doctype", "=", "Attendance"], ["reference_name", "=", a["name"]], ["comment_type", "=", "Comment"]], truong=["name"])) >= 1)
    # C7: bảng công
    dem = {}
    for ma in LUONG:
        r = adm.danh_sach("Attendance", loc=[["employee", "=", ma], ["docstatus", "=", 1], ["attendance_date", "between", ["2026-11-01", "2026-11-30"]]],
                          truong=["status", "actual_overtime_duration"], gioi_han=100)
        dem[ma] = (sum(1 for x in r if x["status"] == "Present"), sum(1 for x in r if x["status"] == "On Leave"), round(sum(x["actual_overtime_duration"] or 0 for x in r), 1))
    so("B", "C7: công tháng 11 (Present, On Leave, giờ tăng ca) NV-014 · NV-022 · NV-031", [(25, 0, 0.0), (25, 0, 4.0), (23, 2, 4.0)], [dem["NV-014"], dem["NV-022"], dem["NV-031"]])
    nhan, dong, _ = chay_bc(hc, "Monthly Attendance Sheet", {"filter_based_on": "Month", "month": 11, "year": 2026, "company": CTY, "summarized_view": 1})
    cot_ten = nhan
    ma_cot = next((n for n in nhan if n in ("Employee", "Mã nhân viên")), nhan[0])
    hang = {str(r[ma_cot]): r for r in dong}
    pre = next((n for n in nhan if "Present" in n or "Có mặt" in n), None)
    if pre:
        so("B", "C7: báo cáo Monthly Attendance Sheet (hanhchinh@) đọc đúng số ngày Present của 3 người", [25, 25, 23],
           [hang[m][pre] for m in ("NV-014", "NV-022", "NV-031")], "Monthly Attendance Sheet tháng 11/2026")
    else:
        so("B", "C7: báo cáo Monthly Attendance Sheet có cột Present", True, False, str(cot_ten))
    # C8: lương
    pe_ten = adm.danh_sach("Payroll Entry", loc=[["start_date", "=", "2026-11-01"], ["end_date", "=", "2026-11-30"], ["docstatus", "<", 2]], truong=["name", "docstatus"])
    if not pe_ten:
        pe = kt.tao("Payroll Entry", {"doctype": "Payroll Entry", "posting_date": "2026-11-30", "company": CTY, "payroll_frequency": "Monthly",
                                      "start_date": "2026-11-01", "end_date": "2026-11-30", "currency": "VND", "exchange_rate": 1,
                                      "payroll_payable_account": "Payroll Payable - CKKLT", "cost_center": "Main - CKKLT",
                                      "employees": [{"employee": m} for m in LUONG]}, khoa="-")
        doc = kt.lay("Payroll Entry", pe)
        kt._goi("POST", "/api/method/run_doc_method", {"docs": json.dumps(doc), "method": "create_overtime_slips"})
        doc = kt.lay("Payroll Entry", pe)
        kt._goi("POST", "/api/method/run_doc_method", {"docs": json.dumps(doc), "method": "submit_overtime_slips"})
        kt.xac_nhan("Payroll Entry", pe)
        pe_ten = [{"name": pe}]
    pe = pe_ten[0]["name"]
    so("B", "C8: Payroll Entry kỳ 01–30/11 do ketoan@ lập, đã Submit", 1, kt.lay("Payroll Entry", pe)["docstatus"], pe)
    os_ = adm.danh_sach("Overtime Slip", loc=[["payroll_entry", "=", pe], ["docstatus", "=", 1]], truong=["name", "employee", "total_overtime_duration"])
    so("B", "C8: phiếu tăng ca (Overtime Slip) đã Submit cho NV-022 và NV-031, 4 giờ mỗi người, không có NV-014", {("NV-022", 4.0), ("NV-031", 4.0)},
       {(x["employee"], x["total_overtime_duration"]) for x in os_})
    ps = {}
    for ma in LUONG:
        r = adm.danh_sach("Salary Slip", loc=[["employee", "=", ma], ["start_date", "=", "2026-11-01"], ["end_date", "=", "2026-11-30"], ["docstatus", "<", 2]], truong=["name"])
        ps[ma] = adm.lay("Salary Slip", r[0]["name"]) if r else None
    so("B", "C8: Payroll Entry tạo phiếu lương cho đúng 3 người", [True, True, True], [ps[m] is not None for m in LUONG])
    for ma, (lc, tc, ac, bh, tl) in LUONG.items():
        s = ps[ma]
        if not s:
            continue
        tp = {r["salary_component"]: r["amount"] for r in s["earnings"] + s["deductions"]}
        so("B", f"{ma}: payment_days (25 ngày làm; phép có lương không trừ)", 25.0, s["payment_days"], s["name"])
        so("B", f"{ma}: số ngày có mặt (ăn ca)", float(CONG[ma]), s["ckklt_ngay_co_mat"])
        so("B", f"{ma}: Lương công = base ÷ 26 x 25", lc, tp.get("Lương công", 0), s["name"], dung_sai=1)
        so("B", f"{ma}: Tiền tăng ca (lương công ÷ 25 ÷ 8 x 1,5 x 4 giờ)", tc, tp.get("Tiền tăng ca", 0), "Additional Salary từ Overtime Slip", dung_sai=1)
        so("B", f"{ma}: Ăn ca = 25.000 x ngày có mặt", ac, tp.get("Ăn ca", 0), dung_sai=1)
        so("B", f"{ma}: Bảo hiểm NLĐ 10,5% x base", bh, tp.get("Bảo hiểm NLĐ 10,5%", 0), dung_sai=1)
        so("B", f"{ma}: Thực lĩnh", tl, s["net_pay"], s["name"], dung_sai=1)
    if all(ps.values()):
        so("B", "C8: cộng 3 người thực lĩnh (khớp mục 5 thiết kế, đã sửa 09/12)", 29_754_745, sum(ps[m]["net_pay"] for m in LUONG), dung_sai=2)
    # giám đốc kiểm tổng bằng Salary Register, Submit
    loc_sr = {"from_date": "2026-11-01", "to_date": "2026-11-30", "currency": "VND", "company": CTY}
    nhan, dong, kq = chay_bc(gd, "Salary Register", {**loc_sr, "docstatus": "Draft"})
    if not [r for r in dong if any(v in LUONG for v in r.values())]:  # chạy lại: phiếu đã Submit
        nhan, dong, kq = chay_bc(gd, "Salary Register", {**loc_sr, "docstatus": "Submitted"})
    tl_col = next((n for n in nhan if n in ("Net Pay", "Thực lĩnh")), None)
    dong = [r for r in dong if any(v in LUONG for v in r.values())]  # bỏ dòng tổng cộng của báo cáo
    if tl_col and dong:
        tong = sum(float(r[tl_col] or 0) for r in dong)
        so("B", "C8: giamdoc@ mở Salary Register: có 3 dòng (kiểm tổng)", 3, len(dong), "Salary Register 01–30/11/2026")
        so("B", "C8: giamdoc@ Salary Register: tổng thực lĩnh các dòng", 29_754_745, round(tong), "Salary Register 01–30/11/2026", dung_sai=2)
    else:
        so("B", "C8: giamdoc@ mở được Salary Register", True, False, f"cột: {nhan}, dòng {len(dong)}")
    for ma in LUONG:
        if ps[ma] and ps[ma]["docstatus"] == 0:
            gd.xac_nhan("Salary Slip", ps[ma]["name"])
    so("B", "C8: giamdoc@ Submit phiếu lương 3 người", [1, 1, 1], [adm.lay("Salary Slip", ps[m]["name"])["docstatus"] for m in LUONG])
    so("B", "Quyền: kinhdoanh@ (Sales User) không đọc được phiếu lương", True, bi_chan(lambda: phien("kinhdoanh").lay("Salary Slip", ps["NV-014"]["name"]))[0])


def main():
    adm = ERPNext()
    k6_du_lieu.main()
    hc, gd, qd, kt = phien("hanhchinh"), phien("giamdoc"), phien("quandoc"), phien("ketoan")
    for ham, args in ((kb_0, (adm,)), (kb_c2, (adm, hc)), (kb_a, (adm, hc, gd, qd)), (kb_b, (adm, hc, gd, qd, kt))):
        ham(*args)
    print(f"\n=== K6: {sum(r['khop'] for r in ket_qua)}/{len(ket_qua)} mục khớp ===")
    for r in ket_qua:
        if not r["khop"]:
            print("  LỆCH:", r["kb"], r["muc"], r["mong_doi"], "|", r["may_ra"])
    KQ_FILE.write_text(json.dumps({"ngay": HOM_NAY, "tong": len(ket_qua), "khop": sum(r["khop"] for r in ket_qua),
                                   "ket_qua": ket_qua, "ghi_chu": ghi_chu}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()

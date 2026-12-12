"""K6 — file chấm công mẫu để demo "nhập file máy chấm công → ngày công" (không khớp sản xuất, chỉ để thấy hệ thống chạy).

    python -X utf8 scripts/1_ERPNext/trien_khai/k6_demo_cham_cong.py csv   # sinh file docs/3-module/K6-nhan-su/mau/cham-cong-mau-01-11-12.csv
    python -X utf8 scripts/1_ERPNext/trien_khai/k6_demo_cham_cong.py thu   # chạy thử: Data Import (Administrator — chỉ System Manager có quyền), Mark Attendance (hanhchinh@) → Mark Attendance → đếm
    python -X utf8 scripts/1_ERPNext/trien_khai/k6_demo_cham_cong.py don   # dọn sau demo để demo lại được

File: 3 người ca 1 (NV-014, NV-022, NV-031), các ngày làm việc 01–11/12/2026, bỏ ngày đã có công tăng ca (NV-022 08/12, NV-031 09/12);
NV-031 ngày 03/12 chỉ quét vào (quên quét ra) để demo sửa công. Ngày nào cũng có lượt quét nên Mark Attendance không sinh "vắng" thừa.
"""

import base64
import csv
import io
import sys
import time
from datetime import date, timedelta
from pathlib import Path

import _moi_truong

_moi_truong.nap_env()

from erp_client import ERPNext  # noqa: E402

GOC = Path(__file__).resolve().parents[3]
FILE = GOC / "docs" / "3-module" / "K6-nhan-su" / "mau" / "cham-cong-mau-01-11-12.csv"
BA_NGUOI = ("NV-014", "NV-022", "NV-031")
BO_QUA = {("NV-022", date(2026, 12, 8)), ("NV-031", date(2026, 12, 9))}
QUEN_RA = ("NV-031", date(2026, 12, 3))
CA = "Ca 1"
DONG_BO_DEMO = "2026-12-11 23:59:00"
DONG_BO_CU = "2026-11-30 23:59:00"


def cac_dong():
    d = date(2026, 12, 1)
    while d <= date(2026, 12, 11):
        if d.weekday() != 6:
            for ma in BA_NGUOI:
                if (ma, d) in BO_QUA:
                    continue
                vao = f"07:{20 + (d.day * 3 + int(ma[-2:])) % 9:02d}:00"
                ra = f"16:{31 + (d.day * 7 + int(ma[-2:])) % 9:02d}:00"
                yield ma, f"{d.isoformat()} {vao}"
                if (ma, d) != QUEN_RA:
                    yield ma, f"{d.isoformat()} {ra}"
        d += timedelta(days=1)


def tao_csv():
    FILE.parent.mkdir(parents=True, exist_ok=True)
    with FILE.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Employee", "Time", "Location / Device ID"])
        for ma, t in cac_dong():
            w.writerow([ma, t, "May-VanTay-01"])
    print(FILE, sum(1 for _ in cac_dong()), "dòng")


def thu():
    import os
    adm = ERPNext()
    hc = ERPNext(user="hanhchinh@ckklt.local", password=os.environ["CKKLT_USER_PASSWORD"])
    di = adm.tao("Data Import", {"doctype": "Data Import", "reference_doctype": "Employee Checkin",
                                 "import_type": "Insert New Records"}, khoa="Data Import moi")
    noi_dung = base64.b64encode(FILE.read_bytes()).decode()
    f = adm._goi("POST", "/api/resource/File", {"doctype": "File", "file_name": FILE.name, "content": noi_dung, "decode": 1,
                                              "is_private": 1, "attached_to_doctype": "Data Import", "attached_to_name": di})["data"]
    adm.cap_nhat("Data Import", di, {"import_file": f["file_url"]})
    adm.goi_ham("frappe.core.doctype.data_import.data_import.form_start_import", {"data_import": di})
    for _ in range(40):
        st = adm.lay("Data Import", di)["status"]
        if st not in ("Pending", "Started"):
            break
        time.sleep(3)
    print("Data Import", di, "->", st)
    so = len(adm.danh_sach("Employee Checkin", loc=[["device_id", "=", "May-VanTay-01"], ["time", ">=", "2026-12-01"],
                                                   ["time", "<=", DONG_BO_DEMO], ["employee", "in", list(BA_NGUOI)]], truong=["name"], gioi_han=500))
    print("Lượt quét 01–11/12 của 3 người:", so)
    hc.cap_nhat("Shift Type", CA, {"last_sync_of_checkin": DONG_BO_DEMO})
    doc = hc.lay("Shift Type", CA)
    import json
    hc._goi("POST", "/api/method/run_doc_method", {"docs": json.dumps(doc), "method": "process_auto_attendance",
                                                   "args": json.dumps({"is_manually_triggered": 1})})
    att = adm.danh_sach("Attendance", loc=[["employee", "in", list(BA_NGUOI)], ["attendance_date", "between", ["2026-12-01", "2026-12-11"]],
                                           ["docstatus", "=", 1], ["shift", "=", CA]], truong=["employee", "attendance_date", "status", "working_hours"], gioi_han=200)
    dem = {}
    for a in att:
        dem[a["status"]] = dem.get(a["status"], 0) + 1
    print("Attendance ca 1, 01–11/12:", len(att), dem)
    print("NV-031 03/12:", [a for a in att if a["employee"] == "NV-031" and a["attendance_date"] == "2026-12-03"])


def don():
    adm = ERPNext()
    att = adm.danh_sach("Attendance", loc=[["employee", "in", list(BA_NGUOI)], ["attendance_date", "between", ["2026-12-01", "2026-12-11"]],
                                           ["shift", "=", CA], ["docstatus", "<", 2]], truong=["name", "docstatus"], gioi_han=200)
    lq = adm.danh_sach("Employee Checkin", loc=[["employee", "in", list(BA_NGUOI)], ["time", ">=", "2026-12-01"], ["time", "<=", DONG_BO_DEMO],
                                               ["shift", "=", CA]], truong=["name"], gioi_han=500)
    for a in att:
        if a["docstatus"] == 1:
            adm._goi("POST", "/api/method/frappe.client.cancel", {"doctype": "Attendance", "name": a["name"]})
        adm._goi("DELETE", f"/api/resource/Attendance/{a['name']}")
    for c in lq:
        adm._goi("DELETE", f"/api/resource/Employee%20Checkin/{c['name']}")
    adm.cap_nhat("Shift Type", CA, {"last_sync_of_checkin": DONG_BO_CU})
    print("Đã dọn:", len(att), "Attendance,", len(lq), "lượt quét; Shift Type Ca 1 đồng bộ về", DONG_BO_CU)


if __name__ == "__main__":
    {"csv": tao_csv, "thu": thu, "don": don}[sys.argv[1]]()


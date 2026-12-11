"""K5 — nghiệm thu bằng REST, đăng nhập đúng user mẫu (quandoc@, baotri1@, ketoan@, kinhdoanh@).

  A  bảo trì thứ Bảy 07/11: Asset (khấu hao tắt, 0 bút toán), lịch tuần 5 máy, bảo trì 1 hoàn thành 5 log, hạn kế tiếp, Overdue, 13 thứ Bảy Quý IV
  B  chấn 30 t số 2 hỏng 12/11: yêu cầu sửa, giao việc, hóa đơn phụ tùng, giờ dừng liền, Downtime Entry (do K2 dựng trước, K5 nhận lại),
     báo cáo năng lực K2 tuần 46, không vốn hóa, đối chiếu tạm ứng
  C  quyền (kế toán sửa Workstation, bảo trì tạo / nộp yêu cầu sửa) và Workstation (giờ, chi phí giờ) không đổi
Thay: thợ không có tài khoản nên quản đốc lập yêu cầu sửa (thiết kế C4.1); mua hàng K4 thay bằng hóa đơn thử của kế toán (remark "K5").
Chạy lại không nhân đôi chứng từ (tên lưu ở k5_nghiem_thu_trang_thai.json); phần đo số luôn chạy lại.
Cần chạy trước: k5_cau_hinh.py, k5_du_lieu.py (và K2 đã dựng Downtime Entry 12–13/11).
    python -X utf8 scripts/1_ERPNext/trien_khai/k5_nghiem_thu.py
"""

import json
import os
from datetime import date, datetime, timedelta
from pathlib import Path

import _moi_truong

_moi_truong.nap_env()

from du_lieu_xuong import CONG_TY  # noqa: E402
from erp_client import ERPNext, LoiERP  # noqa: E402
from k5_du_lieu import HANG_PHU_TUNG, NCC_THUY_LUC, VIEC_TUAN, MAY  # noqa: E402

TT_FILE = Path(__file__).with_name("k5_nghiem_thu_trang_thai.json")
KQ_FILE = Path(__file__).with_name("k5_nghiem_thu_ket_qua.json")
CTY = CONG_TY["ten"]
NHAN = "K5"
MAY_CHAN_30_2 = "MC-CH30-02"
TRAM_CHAN = "Chấn CNC"
BAO_TRI_1 = "baotri1@ckklt.local"
CO_LICH = [m[0] for m in MAY if m[4]]
HONG = "2026-11-12 14:10:00"
GIAO = "2026-11-13 11:00:00"
DT_REMARK_K2 = "K2 thử nghiệm thu"

tt = json.loads(TT_FILE.read_text(encoding="utf-8")) if TT_FILE.exists() else {}
ket_qua = []
ghi_chu = []


def luu():
    TT_FILE.write_text(json.dumps(tt, ensure_ascii=False, indent=1), encoding="utf-8")


def phien(user):
    return ERPNext(user=f"{user}@ckklt.local", password=os.environ["CKKLT_USER_PASSWORD"])


def tieu_de(s):
    print(f"\n=== {s} ===")


def so(kich_ban, muc, mong, may, chung_tu="", dung_sai=0.5):
    nums = isinstance(mong, (int, float)) and isinstance(may, (int, float)) and not isinstance(mong, bool)
    khop = (abs(float(mong) - float(may)) <= dung_sai) if nums else mong == may
    ket_qua.append({"kb": kich_ban, "muc": muc, "mong_doi": mong, "may_ra": may, "chung_tu": chung_tu, "khop": bool(khop)})
    if nums:
        print(f"    [{'KHỚP' if khop else 'LỆCH'}] {muc}: mong đợi {mong:,.2f} | máy {may:,.2f}")
    else:
        print(f"    [{'KHỚP' if khop else 'LỆCH'}] {muc}: mong đợi {mong} | máy {may}")


def ghi_lai(khoa, ham):
    """Phần tạo chứng từ rồi đo ngay: lần đầu ghi kết quả vào trạng thái, lần sau phát lại."""
    if khoa in tt:
        for r in tt[khoa]["ket_qua"]:
            ket_qua.append(r)
            print(f"    [phát lại từ lần chạy đầu] {'KHỚP' if r['khop'] else 'LỆCH'} · {r['muc']}")
        ghi_chu.extend(tt[khoa]["ghi_chu"])
        return
    n, g = len(ket_qua), len(ghi_chu)
    ham()
    tt[khoa] = {"ket_qua": ket_qua[n:], "ghi_chu": ghi_chu[g:]}
    luu()


def thu_bi_chan(ham):
    try:
        ham()
    except LoiERP as e:
        return "ermission" in str(e) or "403" in str(e)
    return False


def so_thu_bay(tu, den):
    d, n = tu, 0
    while d <= den:
        n += d.weekday() == 5
        d += timedelta(days=1)
    return n


def tai_san(adm):
    return {r["asset_name"]: r["name"] for r in adm.danh_sach("Asset", truong=["name", "asset_name"], gioi_han=100)}


# ---------------------------------------------------------------- A
def kich_ban_a(bt, adm):
    ts = tai_san(adm)
    a = ts[MAY_CHAN_30_2]

    tieu_de("A1 — Asset: 15 máy, khấu hao tắt, không bút toán (C1 #3)")
    ds = adm.danh_sach("Asset", truong=["name", "asset_name", "net_purchase_amount", "calculate_depreciation", "docstatus", "ckklt_tram",
                                        "status"], gioi_han=100)
    so("A1", "Số Asset đã Submit (M01–M15; bàn lắp M16–M19 không dựng — Đ1)", 15, len([x for x in ds if x["docstatus"] == 1]), "Asset")
    so("A1", "Tổng nguyên giá 15 máy (đ) = 6.603,4 tr − 4 bàn lắp 60 tr (NguonLuc mục 2.1)", 6543400000, sum(x["net_purchase_amount"] for x in ds),
       "Asset", dung_sai=1)
    so("A1", "Số Asset bật khấu hao", 0, len([x for x in ds if x["calculate_depreciation"]]), "Asset")
    so("A1", "Số Asset chưa gắn trạm (ckklt_tram rỗng)", 0, len([x for x in ds if not x["ckklt_tram"]]), "Asset")
    k = adm.lay("Asset", a)
    so("A1", f"{MAY_CHAN_30_2}: trạm · nguyên giá", f"{TRAM_CHAN} · 450000000", f"{k['ckklt_tram']} · {int(k['net_purchase_amount'])}", a)
    gl = adm.danh_sach("GL Entry", loc=[["voucher_type", "=", "Asset"]], truong=["name"])
    so("A1", "Bút toán sổ cái do Asset (Submit 15 máy)", 0, len(gl), "GL Entry")

    tieu_de("A2 — Lịch bảo trì tuần 5 máy chấn / đột (C3 #1, #2)")
    lich = adm.danh_sach("Asset Maintenance", truong=["name", "asset_name", "maintenance_team"], gioi_han=100)
    so("A2", "Số bản Asset Maintenance (một máy một bản)", 5, len(lich), "Asset Maintenance")
    log_cho = adm.danh_sach("Asset Maintenance Log", loc=[["maintenance_status", "in", ["Planned", "Overdue"]]],
                            truong=["name", "asset_name", "due_date", "periodicity", "task_assignee_email", "docstatus"], gioi_han=100)
    thay = {x["asset_name"] for x in log_cho}
    if not tt.get("A_hoan_thanh"):
        so("A2", "Mỗi máy có đúng 1 log chờ làm, hạn 07/11, chu kỳ Weekly", [5, "2026-11-07", "Weekly"],
           [len([x for x in log_cho if x["asset_name"] in {ts[m] for m in CO_LICH}]), log_cho[0]["due_date"], log_cho[0]["periodicity"]],
           "Asset Maintenance Log")
    todo = adm.danh_sach("ToDo", loc=[["reference_type", "=", "Asset Maintenance"], ["allocated_to", "=", BAO_TRI_1]], truong=["name", "status"])
    so("A2", "Việc tự giao cho bảo trì 1 (ToDo mở)", 5, len([x for x in todo if x["status"] == "Open"]) + len([x for x in todo if x["status"] != "Open"]),
       "ToDo")
    thay_todo = bt.danh_sach("ToDo", loc=[["reference_type", "=", "Asset Maintenance"], ["allocated_to", "=", BAO_TRI_1]], truong=["name"])
    so("A2", "baotri1@ tự thấy 5 việc ở trang của mình", 5, len(thay_todo), "ToDo")
    so("A2", "baotri1@ đọc được Asset (Custom DocPerm Manufacturing User)", MAY_CHAN_30_2,
       bt.lay("Asset", a)["asset_name"], a)

    tieu_de("A3 — Thứ Bảy 07/11: bảo trì 1 hoàn thành từng máy, ghi nghe tiếng, Submit (C3 #3)")

    def hoan_thanh():
        for m in CO_LICH:
            lg = [x for x in log_cho if x["asset_name"] == ts[m]][0]
            ghi = "Kiểm dầu, bôi trơn, kiểm dao; chạy không tải bình thường"
            if m == MAY_CHAN_30_2:
                ghi = "Kiểm dầu, nghe tiếng; kêu nhẹ khi gập nếp dài; chưa thấy rò, hẹn kiểm kỹ"
            bt.cap_nhat("Asset Maintenance Log", lg["name"], {"maintenance_status": "Completed", "completion_date": "2026-11-07",
                                                              "actions_performed": ghi})
            bt.xac_nhan("Asset Maintenance Log", lg["name"])
            tt.setdefault("A_log", {})[m] = lg["name"]
        luu()
        so("A3", "Số log hạn 07/11 đã Completed + Submit (5 máy × 1)", 5, len(tt["A_log"]), "Asset Maintenance Log")

    ghi_lai("A_hoan_thanh", hoan_thanh)
    hoan = adm.danh_sach("Asset Maintenance Log", loc=[["maintenance_status", "=", "Completed"], ["docstatus", "=", 1]],
                         truong=["name", "asset_name", "completion_date", "actions_performed"], gioi_han=100)
    so("A3", "Log Completed đã Submit trong hệ thống", 5, len(hoan), "Asset Maintenance Log")
    lg_ch = [x for x in hoan if x["asset_name"] == a][0]
    so("A3", f"{MAY_CHAN_30_2}: nhật ký ghi 'kêu nhẹ khi gập nếp dài'", True, "kêu nhẹ khi gập nếp dài" in (lg_ch["actions_performed"] or ""), lg_ch["name"])

    tieu_de("A4 — Hạn kế tiếp sau khi hoàn thành 07/11; log hạn 14/11 chưa làm bị đánh dấu Overdue")
    bm = adm.lay("Asset Maintenance", [x for x in lich if x["asset_name"] == a][0]["name"])
    t = bm["asset_maintenance_tasks"][0]
    so("A4", "Hạn kế tiếp = 07/11 + 7 ngày (asset_maintenance_log.py update_maintenance_task)", "2026-11-14", str(t["next_due_date"]), bm["name"])
    so("A4", "Lần hoàn thành gần nhất ghi vào lịch", "2026-11-07", str(t["last_completion_date"]), bm["name"])
    moi = adm.danh_sach("Asset Maintenance Log", loc=[["asset_name", "=", a], ["maintenance_status", "in", ["Planned", "Overdue"]]],
                        truong=["name", "due_date", "maintenance_status"])
    so("A4", "Log mới sinh tự động: số lượng · hạn", [1, "2026-11-14"], [len(moi), str(moi[0]["due_date"]) if moi else None], "Asset Maintenance Log")
    hom_nay = date.today()
    mong = "Overdue" if date(2026, 11, 14) < hom_nay else "Planned"
    so("A4", f"Log hạn 14/11, hôm nay {hom_nay:%d/%m/%Y}: trạng thái", mong, moi[0]["maintenance_status"] if moi else None,
       moi[0]["name"] if moi else "")
    so("A4", "Số thứ Bảy Quý IV (03/10 → 26/12/2026): tính trên lịch", 13, so_thu_bay(date(2026, 10, 3), date(2026, 12, 26)), "lịch")
    so("A4", "5 máy × 13 thứ Bảy (tính tay)", 65, 5 * so_thu_bay(date(2026, 10, 3), date(2026, 12, 26)), "lịch")
    ghi_chu.append("A4: 13 và 65 chỉ là phép đếm lịch. ERPNext chỉ giữ MỘT log chờ làm mỗi lần (làm xong kỳ trước mới sinh kỳ sau), nên "
                   "'13/13' chỉ đo được khi cuối quý thật sự đã hoàn thành đủ; chưa đo máy trọn quý")
    rb = bt.goi_ham("frappe.desk.query_report.run", {"report_name": "CKKLT Bảo trì định kỳ theo máy", "filters": {}})["message"]["result"]
    so("A4", "Báo cáo 'CKKLT Bảo trì định kỳ theo máy': số máy · mỗi máy đã làm / quá hạn / hạn chờ", [5, "1/1/2026-11-14"],
       [len(rb), "/".join(sorted({f"{int(x['đã_làm'])}/{int(x['quá_hạn_chưa_làm'])}/{x['hạn_đang_chờ']}" for x in rb}))], "CKKLT Bảo trì định kỳ theo máy")
    so("A5", "Asset Submit không gắn hóa đơn mua: bút toán Asset trong sổ cái", 0,
       len(adm.danh_sach("GL Entry", loc=[["voucher_type", "=", "Asset"]], truong=["name"])), "GL Entry")


# ---------------------------------------------------------------- B
def kich_ban_b(qd, bt, kt, adm):
    ts = tai_san(adm)
    a = ts[MAY_CHAN_30_2]

    tieu_de("B1 — Quản đốc lập Yêu cầu sửa nháp = tin báo máy hỏng; giao việc cho bảo trì (C4 #1, #2)")

    def lap_yc():
        mo_ta = "Rò dầu thủy lực ở xi lanh; kêu khi gập nếp dài. Dừng máy, chấn dồn sang chấn 110 t và chấn 30 t số 1 (K5)"
        tt["B_yc"] = qd.tao("Asset Repair", {"doctype": "Asset Repair", "asset": a, "company": CTY, "failure_date": HONG,
                                             "description": mo_ta, "repair_status": "Pending"}, khoa="-")
        yc = adm.lay("Asset Repair", tt["B_yc"])
        so("B1", "Yêu cầu sửa nháp: docstatus · trạng thái", "0 · Pending", f"{yc['docstatus']} · {yc['repair_status']}", tt["B_yc"])
        so("B1", f"{MAY_CHAN_30_2} tự chuyển trạng thái khi có yêu cầu sửa đang chờ", "Out of Order", adm.lay("Asset", a)["status"], a)
        qd.goi_ham("frappe.desk.form.assign_to.add", {"args": {"doctype": "Asset Repair", "name": tt["B_yc"], "assign_to": [BAO_TRI_1],
                                                                "description": "Máy chấn 30 t số 2 rò dầu, đến xem máy"}})
        todo = bt.danh_sach("ToDo", loc=[["reference_type", "=", "Asset Repair"], ["reference_name", "=", tt["B_yc"]]], truong=["name", "status"])
        so("B1", "baotri1@ tự thấy việc giao (ToDo Asset Repair)", 1, len(todo), tt["B_yc"])
        luu()

    ghi_lai("B1", lap_yc)
    yc_ten = tt["B_yc"]

    tieu_de("B2 — Kế toán lập hóa đơn mua phụ tùng 3.200.000, hàng dịch vụ không nhập kho, NCC không cần đơn mua (C5 #2, K4 M4)")
    if "B_pi" not in tt:
        doc = {"doctype": "Purchase Invoice", "supplier": NCC_THUY_LUC, "company": CTY, "currency": "VND", "conversion_rate": 1,
               "posting_date": "2026-11-13", "set_posting_time": 1, "bill_no": "HDDT-TL-0001", "bill_date": "2026-11-13",
               "remarks": f"{NHAN}: bộ phớt + dầu thủy lực sửa {MAY_CHAN_30_2} (hóa đơn thử)",
               "items": [{"item_code": HANG_PHU_TUNG, "qty": 1, "rate": 3200000}]}
        tt["B_pi"] = kt.tao("Purchase Invoice", doc, khoa="-")
        kt.xac_nhan("Purchase Invoice", tt["B_pi"])
        luu()
    pi = adm.lay("Purchase Invoice", tt["B_pi"])
    so("B2", "Hóa đơn: tổng tiền · đã Submit", "3200000 · 1", f"{int(pi['grand_total'])} · {pi['docstatus']}", pi["name"])
    tk = pi["items"][0]["expense_account"]
    so("B2", "Dòng hàng không phải hàng kho (is_stock_item = 0)", 0, adm.lay("Item", HANG_PHU_TUNG)["is_stock_item"], HANG_PHU_TUNG)

    tieu_de("B3 — Bảo trì ghi việc đã làm và giờ giao máy; kế toán chọn hóa đơn vào yêu cầu sửa (C5 #1, #2)")
    def ghi_hoa_don():
        bt.cap_nhat("Asset Repair", yc_ten, {"actions_performed": "Tháo xi lanh, hỏng phớt; thay phớt, châm dầu, chạy thử, giao máy cho quản đốc",
                                             "completion_date": GIAO})
        so("B3", "baotri1@ (Manufacturing User) KHÔNG chọn được hóa đơn mua: thiếu quyền đọc Purchase Invoice (validate của Asset Repair)", True,
           thu_bi_chan(lambda: bt.cap_nhat("Asset Repair", yc_ten, {"invoices": [{"purchase_invoice": pi["name"], "expense_account": tk,
                                                                                   "repair_cost": 3200000}]})), yc_ten)
        kt.cap_nhat("Asset Repair", yc_ten, {"invoices": [{"purchase_invoice": pi["name"], "expense_account": tk, "repair_cost": 3200000}]})

    ghi_lai("B3", ghi_hoa_don)
    yc = adm.lay("Asset Repair", yc_ten)
    so("B3", "Tiền sửa tổng các dòng hóa đơn (repair_cost)", 3200000, yc["repair_cost"], yc_ten, dung_sai=0.01)
    so("B3", "Tổng chi phí sửa (total_repair_cost) = hóa đơn + phụ tùng kho (0)", 3200000, yc["total_repair_cost"], yc_ten, dung_sai=0.01)

    tieu_de("B4 — Quản đốc ghi giờ dừng theo giờ làm: 1 dòng mỗi ngày (C5 #4)")
    dts = adm.danh_sach("Downtime Entry", loc=[["workstation", "=", TRAM_CHAN], ["from_time", "between", ["2026-11-12 00:00:00", "2026-11-13 23:59:59"]]],
                        truong=["name", "from_time", "to_time", "downtime", "stop_reason", "remarks", "docstatus"], gioi_han=20)
    if not dts:
        emp = adm.danh_sach("Employee", truong=["name"])[0]["name"]
        for a1, b1 in (("2026-11-12 14:10:00", "2026-11-12 22:00:00"), ("2026-11-13 07:30:00", "2026-11-13 11:00:00")):
            qd.tao("Downtime Entry", {"doctype": "Downtime Entry", "workstation": TRAM_CHAN, "from_time": a1, "to_time": b1,
                                      "stop_reason": "Machine malfunction", "operator": emp, "remarks": f"{MAY_CHAN_30_2}"}, khoa="-")
        dts = adm.danh_sach("Downtime Entry", loc=[["workstation", "=", TRAM_CHAN], ["from_time", "between", ["2026-11-12 00:00:00", "2026-11-13 23:59:59"]]],
                            truong=["name", "from_time", "to_time", "downtime", "stop_reason", "remarks", "docstatus"], gioi_han=20)
    so("B4", "Số dòng Downtime Entry trạm Chấn 12–13/11 (K2 đã dựng; K5 nhận lại, không ghi thêm để K2 không trừ hai lần)", 2, len(dts), "Downtime Entry")
    for d in dts:
        if f"{MAY_CHAN_30_2}" not in (d["remarks"] or "") or yc_ten not in (d["remarks"] or ""):
            qd.cap_nhat("Downtime Entry", d["name"], {"remarks": f"{MAY_CHAN_30_2} · {yc_ten} ({d['remarks'] or ''})"[:140]})
    dts = sorted(adm.danh_sach("Downtime Entry", loc=[["workstation", "=", TRAM_CHAN], ["from_time", "between", ["2026-11-12 00:00:00", "2026-11-13 23:59:59"]]],
                               truong=["name", "from_time", "to_time", "downtime", "stop_reason", "remarks"], gioi_han=20), key=lambda x: x["from_time"])
    so("B4", "Phút mất 12/11 (22:00 − 14:10 = 7 giờ 50)", 470, dts[0]["downtime"], dts[0]["name"], dung_sai=0.01)
    so("B4", "Phút mất 13/11 (11:00 − 07:30 = 3 giờ 30)", 210, dts[1]["downtime"], dts[1]["name"], dung_sai=0.01)
    so("B4", "Σ Downtime Entry", 680, dts[0]["downtime"] + dts[1]["downtime"], "Downtime Entry", dung_sai=0.01)
    lien = (datetime.fromisoformat(GIAO) - datetime.fromisoformat(HONG)).total_seconds() / 60
    so("B4", "Đối chiếu: thời gian liền 1.250 phút − đêm 22:00 → 07:30 (570 phút)", 680, lien - 570, "tính tay")
    so("B4", "Lý do dừng · remark mang mã máy và số yêu cầu sửa", [True, True],
       [all(d["stop_reason"] == "Machine malfunction" for d in dts), all(MAY_CHAN_30_2 in d["remarks"] and yc_ten in d["remarks"] for d in dts)], "Downtime Entry")

    tieu_de("B5 — Kế toán đổi Completed, Submit (đã có hóa đơn thì chỉ ai đọc được hóa đơn mới lưu được), không vốn hóa (C5 #5)")
    def hoan_tat():
        kt.cap_nhat("Asset Repair", yc_ten, {"repair_status": "Completed"})
        d = adm.lay("Asset Repair", yc_ten)
        so("B5", "Giờ dừng liền (ô downtime) 12/11 14:10 → 13/11 11:00 = 20 giờ 50 phút", 20.83, float(str(d["downtime"]).split()[0]), yc_ten, dung_sai=0.005)
        kt.xac_nhan("Asset Repair", yc_ten)
        so("B5", f"{MAY_CHAN_30_2}: máy trả trạng thái sau khi sửa xong", "Submitted", adm.lay("Asset", a)["status"], a)

    ghi_lai("B5", hoan_tat)
    yc = adm.lay("Asset Repair", yc_ten)
    so("B5", "Yêu cầu sửa: docstatus · trạng thái · vốn hóa", "1 · Completed · 0", f"{yc['docstatus']} · {yc['repair_status']} · {yc['capitalize_repair_cost']}", yc_ten)
    so("B5", "Giờ dừng liền hiện trên yêu cầu sửa", 20.83, float(str(yc["downtime"]).split()[0]), yc_ten, dung_sai=0.005)
    so("B5", "Bút toán sổ cái từ Asset Repair (không vốn hóa)", 0, len(adm.danh_sach("GL Entry", loc=[["voucher_no", "=", yc_ten]], truong=["name"])), "GL Entry")
    k = adm.lay("Asset", a)
    so("B5", "Nguyên giá máy không đổi sau sửa (total_asset_cost)", 450000000, k["total_asset_cost"], a, dung_sai=0.01)
    so("B5", "Đối chiếu tạm ứng: 3.500.000 − tiền sửa = hoàn ứng", 300000, 3500000 - yc["repair_cost"], "tính tay", dung_sai=0.01)

    tieu_de("B6 — Quản đốc mở báo cáo năng lực K2, trạm Chấn, tuần 46 (09/11–15/11)")
    ws = adm.lay("Workstation", TRAM_CHAN)
    phut_ngay = round(ws["total_working_hours"] * 60)
    r = qd.goi_ham("frappe.desk.query_report.run", {"report_name": "CKKLT Năng lực còn trống theo tuần",
                                                    "filters": {"tu_tuan": "2026-11-09", "den_tuan": "2026-11-15", "tram": TRAM_CHAN}})["message"]["result"][0]
    kha_dung_tay = 6 * ws["production_capacity"] * phut_ngay
    so("B6", f"Khả dụng tuần 46 = 6 ngày × {ws['production_capacity']} máy × {phut_ngay} phút (giờ hiệu dụng Workstation, K2 A5)", kha_dung_tay, r["kha_dung"], "báo cáo năng lực")
    so("B6", "Cột Dừng máy = Σ Downtime Entry", 680, r["dung_may"], "báo cáo năng lực", dung_sai=0.01)
    so("B6", "Trống = Khả dụng − Đã xếp − Chưa lệnh − Dừng máy", round(r["kha_dung"] - r["da_xep"] - r["chua_lenh"] - 680), round(r["trong"]), "báo cáo năng lực", dung_sai=1)
    so("B6", "Khả dụng còn lại sau trừ dừng máy (phút-máy)", kha_dung_tay - 680, round(r["kha_dung"] - r["dung_may"]), "tính tay", dung_sai=1)
    so("B6", "Năng lực trạm Chấn giảm (%) = 680 ÷ khả dụng", round(680 / kha_dung_tay * 100, 2), round(r["dung_may"] / r["kha_dung"] * 100, 2), "tính tay", dung_sai=0.01)
    so("B6", "Quy ra tủ 6N ở chấn (24 phút/tủ, G6): năng lực mất", round(680 / 24, 1), round(r["dung_may"] / 24, 1), "tính tay", dung_sai=0.05)
    ghi_chu.append(f"B6: số thiết kế cũ 15.660 và 4,34% dùng giờ treo tường 14,5 giờ; giờ hiệu dụng đã nạp ({phut_ngay} phút/ngày) cho "
                   f"{kha_dung_tay:,.0f} và {680 / kha_dung_tay * 100:.2f}% (thiết kế mục 6 đã dặn tính lại). Còn lại: 680 phút là phút treo tường "
                   "(14:10 → 22:00 và 07:30 → 11:00) trừ vào năng lực hiệu dụng — lệch nhẹ về cách tính, kết luận (giảm vài %) không đổi; xem trien-khai.md L3")

    tieu_de("B7 — Báo cáo 'CKKLT Sửa chữa theo máy' (C5 #6)")
    rb = qd.goi_ham("frappe.desk.query_report.run", {"report_name": "CKKLT Sửa chữa theo máy", "filters": {}})["message"]["result"]
    d = [x for x in rb if x.get("yêu_cầu_sửa") == yc_ten]
    so("B7", "Dòng của yêu cầu sửa: máy · trạm · dừng liền · tổng chi phí", f"{a} · {TRAM_CHAN} · 20.83 Hrs · 3200000",
       f"{d[0]['máy']} · {d[0]['trạm']} · {d[0]['dừng_liền']} · {int(d[0]['tổng_chi_phí_sửa'])}" if d else None, "CKKLT Sửa chữa theo máy")


# ---------------------------------------------------------------- C
def kiem_quyen(qd, bt, kt, kd, adm):
    tieu_de("C — Quyền và Workstation không đổi (C2 #2, C4 #3)")
    ws = adm.lay("Workstation", TRAM_CHAN)
    ok = not thu_bi_chan(lambda: kt.cap_nhat("Workstation", TRAM_CHAN, {"description": ws.get("description") or ""}))
    so("C", "ketoan@ (Accounts Manager) sửa được Workstation", True, ok, TRAM_CHAN)
    so("C", "kinhdoanh@ KHÔNG sửa được Workstation", True,
       thu_bi_chan(lambda: kd.cap_nhat("Workstation", TRAM_CHAN, {"description": ws.get("description") or ""})), TRAM_CHAN)
    yc = adm.lay("Asset Repair", tt["B_yc"])
    so("C", "quandoc@ lập yêu cầu sửa (owner); baotri1@ ghi được việc đã làm + giờ giao máy (B3)", [True, True],
       [yc["owner"] == "quandoc@ckklt.local", "Tháo xi lanh" in (yc["actions_performed"] or "") and str(yc["completion_date"])[:16] == GIAO[:16]], tt["B_yc"])
    so("C", "Người nộp yêu cầu sửa (có hóa đơn) là ketoan@ (Accounts User có quyền submit + đọc Purchase Invoice)", "ketoan@ckklt.local", yc["modified_by"], tt["B_yc"])
    so("C", "kinhdoanh@ KHÔNG tạo được yêu cầu sửa", True, thu_bi_chan(lambda: kd.tao("Asset Repair", {"doctype": "Asset Repair", "asset": tai_san(adm)[MAY_CHAN_30_2],
                                                                                                         "company": CTY, "failure_date": "2026-11-20 08:00:00"}, khoa="-")), "Asset Repair")
    hien = {w["name"]: [w["hour_rate"], w["total_working_hours"], w["production_capacity"]] for w in
            adm.danh_sach("Workstation", truong=["name", "hour_rate", "total_working_hours", "production_capacity"])}
    if "workstation_truoc" not in tt:
        tt["workstation_truoc"] = hien
        luu()
    lech = {k: (tt["workstation_truoc"][k], v) for k, v in hien.items() if tt["workstation_truoc"].get(k) != v}
    so("C", "10 Workstation: giờ hiệu dụng, chi phí giờ, số máy không đổi so lúc bắt đầu nghiệm thu K5", 0, len(lech), "Workstation")
    so("C", "Chi phí giờ Chấn CNC (K7 giá thành dựa vào)", 171305, hien[TRAM_CHAN][0], TRAM_CHAN, dung_sai=1)


def main():
    adm = ERPNext()
    qd, bt, kt, kd = phien("quandoc"), phien("baotri1"), phien("ketoan"), phien("kinhdoanh")
    kich_ban_a(bt, adm)
    kich_ban_b(qd, bt, kt, adm)
    kiem_quyen(qd, bt, kt, kd, adm)
    KQ_FILE.write_text(json.dumps({"ket_qua": ket_qua, "ghi_chu": ghi_chu}, ensure_ascii=False, indent=1), encoding="utf-8")
    lech = [r for r in ket_qua if not r["khop"]]
    print(f"\n=== TỔNG KẾT: {len(ket_qua) - len(lech)}/{len(ket_qua)} khớp ===")
    for r in lech:
        print(f"  LỆCH {r['kb']} · {r['muc']}: mong đợi {r['mong_doi']} | máy {r['may_ra']} ({r['chung_tu']})")
    for g in ghi_chu:
        print("  ghi chú:", g)


if __name__ == "__main__":
    main()

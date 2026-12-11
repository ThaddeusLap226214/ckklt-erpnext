"""K8 — nghiệm thu bằng REST, đăng nhập đúng user mẫu (ketoan@, giamdoc@, quandoc@, kinhdoanh@, kho@). K8 chỉ đọc: không tạo chứng từ,
dùng chứng từ có sẵn của K1–K7 và đọc số kỳ vọng độc lập (Administrator đọc `GL Entry`, hóa đơn, phiếu thanh toán… không qua báo cáo).
  1  họp tuần T2 23/11: công nợ phải thu / phải trả theo tuổi nợ, số dư đầu tuần – phát sinh – cuối tuần (K8 mục 5 kịch bản 1)
  2  họp tháng: 5 thẻ số, tiền mặt thu chi, hàng tồn
  3  họp quý: 5 thẻ số, doanh thu theo mẫu và theo kênh, giao hàng trễ, NCC giao trễ, bảo hành, sản xuất, dừng máy
  4  Workspace hiện đúng theo quyền từng user
Cần chạy trước: k8_cau_hinh.py.
    python -X utf8 scripts/1_ERPNext/trien_khai/k8_nghiem_thu.py
"""

import json
import os
from datetime import date, datetime
from pathlib import Path

import _moi_truong

_moi_truong.nap_env()

from erp_client import ERPNext, LoiERP  # noqa: E402

KQ_FILE = Path(__file__).with_name("k8_nghiem_thu_ket_qua.json")
CTY = "Cơ khí Kim loại tấm"
TIEN = "Cash - CKKLT"
HOM_NAY = date.today()
DAU_THANG = HOM_NAY.replace(day=1).isoformat()
DAU_QUY = HOM_NAY.replace(month=(HOM_NAY.month - 1) // 3 * 3 + 1, day=1).isoformat()
ket_qua = []
ghi_chu = []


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
    try:
        ham()
        return False
    except LoiERP:
        return True


def chay(erp, ten, loc, **kw):
    kw.setdefault("are_default_filters", 0)
    k = erp.goi_ham("frappe.desk.query_report.run", {"report_name": ten, "filters": loc, **kw})["message"]
    cot = {c["label"]: c["fieldname"] for c in k["columns"]}
    return cot, [r for r in k["result"] if isinstance(r, dict)], k


def gl(adm, tai_khoan_like, loai_ben, den, tu=None):
    """Σ (nợ − có) theo bên của sổ cái, đọc thẳng GL Entry, tới ngày `den` (và từ `tu` nếu có)."""
    loc = [["is_cancelled", "=", 0], ["party_type", "=", loai_ben], ["account", "like", tai_khoan_like], ["posting_date", "<=", den]]
    if tu:
        loc.append(["posting_date", ">=", tu])
    ds = {}
    for r in adm.danh_sach("GL Entry", loc=loc, truong=["party", "debit", "credit"], gioi_han=5000):
        d = ds.setdefault(r["party"], [0.0, 0.0])
        d[0] += r["debit"]
        d[1] += r["credit"]
    return ds


def kb1(adm, kt, gd):
    tieu_de("1 — họp tuần T2 23/11 (C1)")
    ngay = "2026-11-23"
    loc = {"company": CTY, "report_date": ngay, "ageing_based_on": "Due Date", "age_as_on": "Report Date", "range": "30, 60, 90, 120"}
    # lưu sẵn bộ lọc
    cot, rows, k = chay(kt, "CKKLT Công nợ khách theo tuổi nợ", {}, are_default_filters=1)
    so("1", "Báo cáo lưu sẵn: mở ra là có bộ lọc tuổi nợ (tính theo hạn thanh toán, 30-60-90-120)", {"ageing_based_on": "Due Date", "age_as_on": "Report Date", "range": "30, 60, 90, 120"},
       {a: k["custom_filters"][a] for a in ("ageing_based_on", "age_as_on", "range")}, "Custom Report")
    cot, rows, _ = chay(kt, "CKKLT Công nợ khách tóm tắt", loc)
    par = {r["party"]: r for r in rows}
    gl_kh = gl(adm, "Debtors%", "Customer", ngay)
    so("1", "Khách có số dư ngày 23/11 (đối chiếu GL Entry)", sorted(p for p, v in gl_kh.items() if abs(v[0] - v[1]) > 0.5), sorted(par))
    for p, v in sorted(gl_kh.items()):
        so("1", f"Còn nợ {p}: báo cáo = Σ(nợ − có) sổ cái", round(v[0] - v[1], 2), round(par[p]["outstanding"], 2), "GL Entry", dung_sai=1)
    hd = {x["name"]: x for x in adm.danh_sach("Sales Invoice", loc=[["customer_name", "=", "Đại lý E"], ["docstatus", "=", 1]], truong=["name", "grand_total", "due_date"])}
    tay = round(sum(x["grand_total"] for x in hd.values()), 2)
    so("1", "Còn nợ Đại lý E = 42.710.976 + 49.452.480 (tính tay từ hai hóa đơn) = số K1 BH8 ghi 92.163.456", [92163456.0, 92163456.0], [tay, round(par["Đại lý E"]["outstanding"], 2)], ", ".join(hd))
    cot2, chi_tiet, _ = chay(kt, "CKKLT Công nợ khách theo tuổi nợ", loc)
    bk = {}
    for r in chi_tiet:
        d = bk.setdefault(r["party"], {"<0": 0.0, "0-30": 0.0})
        d["<0"] += r.get("range0", 0)
        d["0-30"] += r.get("range1", 0)
    so("1", "Bản chi tiết, Đại lý E: hóa đơn 22/10 hạn 21/11 (quá 2 ngày) ở cột 0-30; hóa đơn 06/11 hạn 06/12 ở cột chưa đến hạn (<0)",
       [42710976.0, 49452480.0], [round(bk["Đại lý E"]["0-30"], 2), round(bk["Đại lý E"]["<0"], 2)], "ACC-SINV-2026-00004, 00005")
    so("1", "Bản chi tiết, Trường THPT B: hóa đơn 13/11 hạn 13/12, còn 154.539.000 sau cọc 66.231.000: cột chưa đến hạn", 154539000.0, round(bk["Trường THPT B"]["<0"], 2), "ACC-SINV-2026-00006")
    so("1", "Bản chi tiết: mỗi dòng Σ các cột tuổi nợ = còn nợ", [], [r["voucher_no"] for r in chi_tiet if abs(sum(r.get(f"range{i}", 0) for i in range(6)) - r["outstanding"]) > 1])
    so("1", "Bản tóm tắt: 'Total Amount Due' = phần quá hạn = còn nợ − chưa đến hạn (cột <0 của bản chi tiết)", [],
       [p for p, r in par.items() if abs(r["total_due"] - (r["outstanding"] - bk[p]["<0"])) > 1])
    ghi_chu.append("Bản tóm tắt theo khách ('Accounts Receivable Summary') không điền cột '<0' (chưa đến hạn); phần chưa đến hạn = còn nợ − 'Total Amount Due'. Muốn thấy cột chưa đến hạn từng khách: dùng bản chi tiết.")
    so("1", "Có cột nhóm kênh (Customer Group) để lọc / nhóm", True, "Customer Group" in cot)
    so("1", "Bản chi tiết: mỗi dòng có số hóa đơn, hạn thanh toán, còn nợ", True, all(r.get("voucher_no") and r.get("outstanding") is not None for r in chi_tiet))
    so("1", "Bản chi tiết: có đủ 'hóa đơn · đã thu · còn nợ' (Invoiced / Paid / Outstanding)", True, all(c in cot2 for c in ("Invoiced Amount", "Paid Amount", "Outstanding Amount")))
    # phải trả
    cot, rows, _ = chay(kt, "CKKLT Công nợ NCC tóm tắt", loc)
    pn = {r["party"]: r for r in rows}
    gl_ncc = gl(adm, "Creditors%", "Supplier", ngay)
    for p, v in sorted(gl_ncc.items()):
        if abs(v[1] - v[0]) > 0.5:
            so("1", f"Phải trả {p}: báo cáo = Σ(có − nợ) sổ cái", round(v[1] - v[0], 2), round(pn[p]["outstanding"], 2), "GL Entry", dung_sai=1)
    so("1", "Tổng phải trả ngày 23/11 (hóa đơn 06/11 NCC Thép đã trả 17/11 nên vắng; 3,2 tr cửa hàng thủy lực quá hạn 10 ngày; 33,2 tr NCC thép chưa đến hạn)",
       36400420.0, round(sum(r["outstanding"] for r in pn.values()), 2), "ACC-PINV-2026-00004, 00010")
    _, ct_ncc, _ = chay(kt, "CKKLT Công nợ NCC theo tuổi nợ", loc)
    so("1", "Phải trả chi tiết: cửa hàng thủy lực (hạn 13/11) cột 0-30; NCC thép (hạn 02/12) cột chưa đến hạn", [3200000.0, 33200420.0],
       [round(sum(r.get("range1", 0) for r in ct_ncc if r["party"].startswith("Cửa hàng")), 2), round(sum(r.get("range0", 0) for r in ct_ncc if r["party"] == "NCC Thép tấm A"), 2)])
    ghi_chu.append("'Phải trả khớp sổ MISA (V6)' không đo được: sổ MISA nằm ngoài ERPNext; chỉ đối chiếu được với sổ cái ERPNext (GL Entry).")
    # số dư đầu tuần
    tu, den = "2026-11-16", "2026-11-22"
    cot, rows, _ = chay(kt, "CKKLT Số dư công nợ khách theo kỳ", {"company": CTY, "fiscal_year": "2026", "party_type": "Customer", "from_date": tu, "to_date": den})
    tb = {r["party"]: r for r in rows if r.get("party") and r["party"] != "'Totals'"}
    truoc = gl(adm, "Debtors%", "Customer", "2026-11-15")
    trong = gl(adm, "Debtors%", "Customer", den, tu)
    for p in sorted(tb):
        od, oc = truoc.get(p, [0, 0])
        d, c = trong.get(p, [0, 0])
        mong = [round(od - oc, 2), round(d, 2), round(c, 2), round(od - oc + d - c, 2)]
        may = [round(tb[p]["opening_debit"] - tb[p]["opening_credit"], 2), round(tb[p]["debit"], 2), round(tb[p]["credit"], 2),
               round(tb[p]["closing_debit"] - tb[p]["closing_credit"], 2)]
        so("1", f"Tuần 16–22/11, {p}: đầu tuần · phát sinh nợ · đã thu (có) · cuối tuần (QL1)", mong, may, "GL Entry", dung_sai=1)
    so("1", "Bệnh viện D tuần 16–22/11: đã thu 59.342.976 (phiếu thu 18/11), đầu tuần 0", [0.0, 59342976.0], [round(tb["Bệnh viện D"]["opening_debit"], 2), round(tb["Bệnh viện D"]["credit"], 2)], "ACC-PAY-2026-00003")
    ghi_chu.append("M1: 'accounts_receivable' không có cột số dư đầu tuần / phát sinh; cột đó có ở báo cáo 'Trial Balance for Party' (đầu kỳ nợ/có, phát sinh nợ/có, cuối kỳ nợ/có) — dùng báo cáo này cho QL1.")
    # quyền
    so("1", "Kinh doanh (Sales User) mở công nợ khách bị chặn", True, bi_chan(lambda: chay(kd, "CKKLT Công nợ khách theo tuổi nợ", loc)))
    so("1", "Thủ kho (Stock User) mở công nợ NCC bị chặn", True, bi_chan(lambda: chay(kho, "CKKLT Công nợ NCC theo tuổi nợ", loc)))
    so("1", "Giám đốc (Accounts User) mở được công nợ khách", True, not bi_chan(lambda: chay(gd, "CKKLT Công nợ khách tóm tắt", loc)))


def tong_list(adm, dt, truong, loc):
    return round(sum(r[truong] for r in adm.danh_sach(dt, loc=loc, truong=[truong], gioi_han=5000)), 2)


def the(erp, ten, adm):
    nc = adm.lay("Number Card", ten)
    return erp.goi_ham("frappe.desk.doctype.number_card.number_card.get_result", {"doc": json.dumps(nc), "filters": nc["filters_json"]})["message"]


def kb2(adm, kt, gd):
    tieu_de("2 — họp tháng (C2)")
    so("2", "Khách còn nợ = Σ outstanding_amount hóa đơn bán", tong_list(adm, "Sales Invoice", "outstanding_amount", [["docstatus", "=", 1]]), round(the(gd, "CKKLT Khách còn nợ", adm), 2), "Sales Invoice", dung_sai=1)
    so("2", "Nợ nhà cung cấp = Σ outstanding_amount hóa đơn mua", tong_list(adm, "Purchase Invoice", "outstanding_amount", [["docstatus", "=", 1]]), round(the(gd, "CKKLT Nợ nhà cung cấp", adm), 2), "Purchase Invoice", dung_sai=1)
    so("2", f"Tiền thu trong tháng (từ {DAU_THANG}) = Σ phiếu thu", tong_list(adm, "Payment Entry", "base_received_amount", [["docstatus", "=", 1], ["payment_type", "=", "Receive"], ["posting_date", ">=", DAU_THANG]]),
       round(the(gd, "CKKLT Tiền thu trong tháng", adm), 2), "Payment Entry", dung_sai=1)
    so("2", "Tiền chi trong tháng = Σ phiếu chi", tong_list(adm, "Payment Entry", "base_paid_amount", [["docstatus", "=", 1], ["payment_type", "=", "Pay"], ["posting_date", ">=", DAU_THANG]]),
       round(the(gd, "CKKLT Tiền chi trong tháng", adm), 2), "Payment Entry", dung_sai=1)
    so("2", "Giá trị hàng tồn = Σ stock_value các Bin", tong_list(adm, "Bin", "stock_value", []), round(the(gd, "CKKLT Giá trị hàng tồn", adm), 2), "Bin", dung_sai=1)
    so("2", "Kế toán (Accounts Manager) xem được 5 thẻ của Họp tháng", 5, sum(1 for n in ("CKKLT Khách còn nợ", "CKKLT Nợ nhà cung cấp", "CKKLT Tiền thu trong tháng", "CKKLT Tiền chi trong tháng", "CKKLT Giá trị hàng tồn") if not bi_chan(lambda n=n: the(kt, n, adm))))
    # tiền mặt thu chi tháng 11
    pe = adm.danh_sach("Payment Entry", loc=[["docstatus", "=", 1], ["posting_date", "between", ["2026-11-01", "2026-11-30"]]], truong=["payment_type", "paid_amount"])
    thu = round(sum(p["paid_amount"] for p in pe if p["payment_type"] == "Receive"), 2)
    chi = round(sum(p["paid_amount"] for p in pe if p["payment_type"] == "Pay"), 2)
    _, rows, _ = chay(kt, "CKKLT Tiền mặt thu chi theo kỳ", {"company": CTY, "from_date": "2026-11-01", "to_date": "2026-11-30", "group_by": "Group by Voucher (Consolidated)", "account": [TIEN]})
    dong = {str(r.get("account", "")).strip("'"): r for r in rows if r.get("account") and not r.get("voucher_no")}
    tong = dong["Total"]
    so("2", "Tiền mặt tháng 11: thu = Σ phiếu thu (66.231.000 + 59.342.976)", thu, round(tong["debit"], 2), "ACC-PAY-2026-00003, 00004", dung_sai=1)
    so("2", "Tiền mặt tháng 11: chi = phiếu chi NCC thép 143.633.380", chi, round(tong["credit"], 2), "ACC-PAY-2026-00006", dung_sai=1)
    so("2", "Tiền mặt: đầu kỳ + thu − chi = cuối kỳ", round(dong["Opening"]["balance"] + thu - chi, 2), round(dong["Closing (Opening + Total)"]["balance"], 2), dung_sai=1)
    ghi_chu.append(f"Tiền mặt cuối 30/11 = {dong['Closing (Opening + Total)']['balance']:,.0f} (âm): đầu kỳ {dong['Opening']['balance']:,.0f} vì ERPNext chưa có số dư tiền đầu kỳ (khởi tạo từ MISA, M2) — báo cáo chỉ đúng phần phát sinh.")
    # cash_flow có sẵn
    k = gd.goi_ham("frappe.desk.query_report.run", {"report_name": "Cash Flow", "filters": {"company": CTY, "from_fiscal_year": "2026", "to_fiscal_year": "2026", "filter_based_on": "Date Range",
                                                                                          "period_start_date": "2026-11-01", "period_end_date": "2026-11-30", "periodicity": "Monthly", "accumulated_values": 0}})["message"]
    net = next(r for r in k["result"] if r.get("section_name") == "'Net Change in Cash'")
    ghi_chu.append(f"Báo cáo có sẵn 'Cash Flow' tháng 11 ra 'Net Change in Cash' = {net['nov_2026']:,.0f}, trong khi phát sinh tiền mặt thật = {thu - chi:,.0f} (cùng tháng): lệch vì báo cáo này tính gián tiếp từ lãi lỗ + biến động tồn kho/công nợ, mà lãi lỗ chứa các phiếu nhập tồn đầu. Không dùng cho họp tháng; dùng 'Tiền mặt thu chi theo kỳ'.")
    # tồn kho
    cot, rows, _ = chay(gd, "Stock Ageing", {"company": CTY, "to_date": HOM_NAY.isoformat(), "range": "30,60,90"})
    bins = adm.danh_sach("Bin", truong=["item_code", "actual_qty"], gioi_han=5000)
    qb = {}
    for b in bins:
        qb[b["item_code"]] = qb.get(b["item_code"], 0) + b["actual_qty"]
    qa = {r["item_code"]: r["qty"] for r in rows if r.get("item_code")}
    sai = [i for i in qa if abs(qa[i] - qb.get(i, 0)) > 0.01]
    so("2", "Tồn chậm luân chuyển: số lượng từng mặt hàng = Σ Bin", [], sai, "Stock Ageing")
    so("2", "Tồn chậm luân chuyển: số mặt hàng có tồn", len([i for i, q in qb.items() if q > 0]), len(qa))
    # stock_balance là báo cáo chạy nền
    r = gd.goi_ham("frappe.desk.query_report.run", {"report_name": "Stock Balance", "filters": {"company": CTY, "from_date": DAU_THANG, "to_date": HOM_NAY.isoformat()}})["message"]
    so("2", "Stock Balance (hàng tồn theo kho, nhóm) là báo cáo chạy nền (Prepared Report), không ra ngay", True, bool(r.get("prepared_report")))


def so_don(adm, loai):
    return len(adm.danh_sach("Sales Order", loc=[["docstatus", "=", 1], ["transaction_date", ">=", DAU_QUY]], truong=["name"], gioi_han=5000))


def kb3(adm, kt, gd, qd):
    tieu_de("3 — họp quý (C3, C4)")
    so("3", f"Số đơn bán trong quý (từ {DAU_QUY})", so_don(adm, 0), the(gd, "CKKLT Số đơn bán trong quý", adm), "Sales Order")
    so("3", "Doanh thu bán trong quý = Σ base_net_total hóa đơn", tong_list(adm, "Sales Invoice", "base_net_total", [["docstatus", "=", 1], ["posting_date", ">=", DAU_QUY]]),
       round(the(gd, "CKKLT Doanh thu bán trong quý", adm), 2), "Sales Invoice", dung_sai=1)
    so("3", "Lệnh sản xuất đang chạy (Chưa bắt đầu + Đang làm)", len(adm.danh_sach("Work Order", loc=[["docstatus", "=", 1], ["status", "in", ["Not Started", "In Process"]]], truong=["name"], gioi_han=5000)),
       the(gd, "CKKLT Lệnh sản xuất đang chạy", adm), "Work Order")
    so("3", "Yêu cầu bảo hành đang mở", len(adm.danh_sach("Warranty Claim", loc=[["docstatus", "<", 2], ["status", "in", ["Open", "Work In Progress"]]], truong=["name"])),
       the(gd, "CKKLT Yêu cầu bảo hành đang mở", adm), "SER-WRN-2026-00001")
    so("3", "Chi phí sửa máy trong quý = Σ total_repair_cost (K5)", tong_list(adm, "Asset Repair", "total_repair_cost", [["docstatus", "=", 1], ["failure_date", ">=", DAU_QUY]]),
       round(the(gd, "CKKLT Chi phí sửa máy trong quý", adm), 2), "Asset Repair", dung_sai=1)
    # doanh thu theo mẫu / kênh
    ds = adm.danh_sach("Sales Order", loc=[["docstatus", "=", 1], ["transaction_date", "between", [DAU_QUY, "2026-12-31"]]], truong=["name"], gioi_han=5000)
    tay_mau, tay_kenh, tong_tay = {}, {}, 0.0
    for d in ds:
        so_ = adm.lay("Sales Order", d["name"])
        for i in so_["items"]:
            tay_mau[i["item_code"]] = tay_mau.get(i["item_code"], 0) + i["base_net_amount"]
            tay_kenh[so_["customer_group"]] = tay_kenh.get(so_["customer_group"], 0) + i["base_net_amount"]
            tong_tay += i["base_net_amount"]
    for ten, tay, nhom in (("CKKLT Doanh thu theo mẫu tủ", tay_mau, "Item"), ("CKKLT Doanh thu theo kênh", tay_kenh, "Customer Group")):
        cot, rows, _ = chay(gd, ten, {"company": CTY, "doc_type": "Sales Order", "tree_type": nhom, "value_quantity": "Value", "range": "Quarterly", "from_date": "2026-01-01", "to_date": "2026-12-31"})
        q4 = next(f for l, f in cot.items() if l.startswith("Quarter 4"))
        may = {r["entity"]: round(r[q4], 2) for r in rows if r.get(q4)}
        so("3", f"{ten}: quý 4 từng dòng = Σ base_net_amount các đơn (tính từ chi tiết đơn)", {k: round(v, 2) for k, v in tay.items()}, may, "Sales Order", dung_sai=1) if False else None
        sai = {k: (round(v, 2), may.get(k)) for k, v in tay.items() if abs(v - may.get(k, 0)) > 1}
        so("3", f"{ten}: quý 4, mọi dòng khớp Σ từ chi tiết đơn bán (số dòng {len(tay)})", {}, sai, "Sales Order")
        so("3", f"{ten}: tổng quý 4 (cộng các dòng lá, bỏ dòng cha của cây)", round(tong_tay, 2), round(sum(v for k, v in may.items() if k in tay), 2), "Sales Order", dung_sai=1)
    ghi_chu.append("'sales_analytics' nhóm theo MỘT chiều mỗi lần (mẫu tủ hoặc kênh), không ra bảng chéo mẫu × kênh: làm thành hai báo cáo lưu sẵn; bảng chéo cần xuất hai báo cáo hoặc dùng 'Sales Order Analysis' lọc từng kênh.")
    # giao trễ
    cot, rows, _ = chay(gd, "CKKLT Giao hàng trễ hẹn", {"company": CTY, "based_on": "Delivery Note", "from_date": "2026-10-01", "to_date": "2026-12-31"})
    sai = []
    for r in rows:
        if r.get("delayed_days") is None:
            continue
        d1, d2 = datetime.fromisoformat(str(r["delivery_date"])[:10]), datetime.fromisoformat(str(r["posting_date"])[:10])
        if (d2 - d1).days != r["delayed_days"]:
            sai.append(r["name"])
    so("3", f"Giao hàng trễ hẹn: số ngày trễ = ngày giao thật − ngày hẹn ({len(rows)} dòng)", [], sai, "Delayed Order Report")
    # NCC giao trễ
    prs = adm.danh_sach("Purchase Receipt", loc=[["docstatus", "=", 1], ["posting_date", "between", ["2026-10-01", "2026-12-31"]]], truong=["name"], gioi_han=5000)
    tay = {}
    for p in prs:
        pr = adm.lay("Purchase Receipt", p["name"])
        for i in pr["items"]:
            if i.get("purchase_order_item"):
                po = adm.lay("Purchase Order", i["purchase_order"])
                sd = next(x["schedule_date"] for x in po["items"] if x["name"] == i["purchase_order_item"])
                tay[(pr["name"], i["item_code"])] = max((datetime.fromisoformat(pr["posting_date"]) - datetime.fromisoformat(sd)).days, 0)
    cot, rows, _ = chay(gd, "CKKLT NCC giao trễ", {"tu_ngay": "2026-10-01", "den_ngay": "2026-12-31"})
    may = {(r["phiếu_nhập"], r["mã_hàng"]): r["trễ_(ngày)"] for r in rows}
    so("3", f"NCC giao trễ: số ngày trễ từng dòng phiếu nhập khớp tính tay từ ngày cần hàng của đơn mua ({len(tay)} dòng)", {f"{k[0]}/{k[1]}": v for k, v in tay.items()}, {f"{k[0]}/{k[1]}": v for k, v in may.items()}, "Purchase Receipt")
    ghi_chu.append("M3: 'purchase_order_analysis' không có cột trễ theo NCC (chỉ có 'Required By', 'Pending Qty'); dựng Query Report 'CKKLT NCC giao trễ' (ngày nhận so ngày cần hàng của dòng đơn mua).")
    # bảo hành
    r = gd.goi_ham("frappe.desk.reportview.get", {"doctype": "Warranty Claim", "fields": json.dumps(["`tabWarranty Claim`.`name`", "`tabWarranty Claim`.`status`"]), "limit_page_length": 50})["message"]
    so("3", "Báo cáo bảo hành: giám đốc xem được, số yêu cầu = số trong sổ", len(adm.danh_sach("Warranty Claim", loc=[["docstatus", "<", 2]], truong=["name"])), len(r["values"]), "SER-WRN-2026-00001")
    # sản xuất, dừng máy
    cot, rows, _ = chay(qd, "Downtime Analysis", {"from_date": "2026-10-01", "to_date": "2026-12-31"})
    dt = adm.danh_sach("Downtime Entry", truong=["name", "downtime"], gioi_han=500)
    so("3", "Downtime Analysis: số phiếu và tổng giờ dừng = Σ Downtime Entry ÷ 60 (K5, phiếu lưu phút, báo cáo đổi ra giờ)", [len(dt), round(sum(x["downtime"] for x in dt) / 60, 2)], [len(rows), round(sum(r["downtime"] for r in rows), 2)], "Downtime Entry (phút ÷ 60 = giờ)", dung_sai=0.05)
    cot, rows, _ = chay(qd, "Job Card Summary", {"company": CTY, "from_date": "2026-11-01", "to_date": "2026-12-31"})
    so("3", "Job Card Summary: có dữ liệu (K2 chạy)", True, len(rows) > 0, f"{len(rows)} phiếu công đoạn")
    cot, rows, _ = chay(qd, "Production Analytics", {"company": CTY, "from_date": "2026-10-01", "to_date": "2026-12-31", "range": "Monthly", "based_on": "Status"})
    so("3", "Production Analytics: có dữ liệu", True, len(rows) > 0)
    cot, rows, _ = chay(qd, "Process Loss Report", {"company": CTY, "from_date": "2026-10-01", "to_date": "2026-12-31"})
    so("3", "Process Loss Report chạy được (0 dòng: chưa lệnh nào khai hao hụt)", 0, len(rows))
    # lãi đơn, K7
    k = gd.goi_ham("frappe.desk.query_report.run", {"report_name": "Lãi đơn", "filters": {}})["message"]
    so("3", "Lãi đơn (K7): giám đốc xem được, có dòng PROJ-0002", True, any("PROJ-0002" in json.dumps(r, ensure_ascii=False) for r in k["result"]))
    so("3", "Giám đốc chạy Giá thành 7 mẫu (K7)", 7, len(gd.goi_ham("frappe.desk.query_report.run", {"report_name": "CKKLT Giá thành 7 mẫu", "filters": {}})["message"]["result"]))
    # C4
    for ten, nhom in (("CKKLT Doanh thu theo mẫu tủ", "Item"),):
        cot, rows, _ = chay(gd, ten, {"company": CTY, "doc_type": "Sales Order", "tree_type": nhom, "value_quantity": "Value", "range": "Monthly", "from_date": "2026-01-01", "to_date": "2026-12-31"})
        tay = sum(i["base_net_amount"] for d in adm.danh_sach("Sales Order", loc=[["docstatus", "=", 1], ["transaction_date", "between", ["2026-01-01", "2026-12-31"]]], truong=["name"], gioi_han=5000)
                  for i in adm.lay("Sales Order", d["name"])["items"])
        so("4", "Kế hoạch năm: sản lượng (giá trị) theo mẫu cả năm = Σ đơn bán năm 2026", round(tay, 2), round(sum(r["total"] for r in rows), 2), "Sales Order", dung_sai=1)


def kb4(adm):
    tieu_de("4 — Workspace theo quyền")
    tong = {"CKKLT Họp tuần": 7, "CKKLT Họp tháng": 5, "CKKLT Tổng kết quý": None}
    for w in tong:
        ws = adm.lay("Workspace", w)
        tong[w] = (len(ws["shortcuts"]), len(ws["number_cards"]))
    print("    tổng khai báo:", tong)
    mong = {("ketoan", "CKKLT Họp tuần"): True, ("giamdoc", "CKKLT Họp tuần"): True, ("kinhdoanh", "CKKLT Họp tuần"): False, ("quandoc", "CKKLT Họp tuần"): False,
            ("quandoc", "CKKLT Tổng kết quý"): True, ("kinhdoanh", "CKKLT Tổng kết quý"): False, ("kho", "CKKLT Họp tháng"): False}
    for (u, w), m in mong.items():
        e = phien(u)
        roles = {r["role"] for r in adm.lay("Workspace", w)["roles"]}
        user_roles = {r["role"] for r in adm.lay("User", f"{u}@ckklt.local")["roles"]}
        so("4", f"{u}@ thấy workspace '{w}' trên thanh bên (vai trò khớp danh sách)", m, bool(roles & user_roles), "Workspace")
    for u, w in (("ketoan", "CKKLT Họp tuần"), ("giamdoc", "CKKLT Họp tuần"), ("ketoan", "CKKLT Họp tháng"), ("giamdoc", "CKKLT Tổng kết quý"), ("quandoc", "CKKLT Tổng kết quý")):
        r = phien(u).goi_ham("frappe.desk.desktop.get_desktop_page", {"page": json.dumps({"name": w, "title": w})})["message"]
        ghi_chu.append(f"{u}@ mở '{w}': {len(r['shortcuts']['items'])} liên kết báo cáo, {len(r['number_cards']['items'])} thẻ số hiện ra (đã lọc theo quyền của người đó)")
    r = phien("giamdoc").goi_ham("frappe.desk.desktop.get_desktop_page", {"page": json.dumps({"name": "CKKLT Họp tuần", "title": "x"})})["message"]
    so("4", "giamdoc@ mở 'Họp tuần': đủ 7 liên kết báo cáo", 7, len(r["shortcuts"]["items"]))
    r = phien("ketoan").goi_ham("frappe.desk.desktop.get_desktop_page", {"page": json.dumps({"name": "CKKLT Họp tháng", "title": "x"})})["message"]
    so("4", "ketoan@ mở 'Họp tháng': đủ 5 thẻ số", 5, len(r["number_cards"]["items"]))
    so("4", "Dashboard 'CKKLT Tháng' có 5 thẻ số và 'CKKLT Tổng kết quý' có 5 thẻ", [5, 5], [len(adm.lay("Dashboard", "CKKLT Tháng")["cards"]), len(adm.lay("Dashboard", "CKKLT Tổng kết quý")["cards"])])


kd = kho = None


def main():
    global kd, kho
    adm = ERPNext()
    kt, gd, qd = phien("ketoan"), phien("giamdoc"), phien("quandoc")
    kd, kho = phien("kinhdoanh"), phien("kho")
    kb1(adm, kt, gd)
    kb2(adm, kt, gd)
    kb3(adm, kt, gd, qd)
    kb4(adm)
    khop = sum(1 for r in ket_qua if r["khop"])
    print(f"\n=== TỔNG: {khop}/{len(ket_qua)} mục khớp ===")
    for r in ket_qua:
        if not r["khop"]:
            print("  LỆCH:", r["kb"], r["muc"], r["mong_doi"], "|", r["may_ra"])
    for g in ghi_chu:
        print("  ghi chú:", g)
    KQ_FILE.write_text(json.dumps({"ngay": HOM_NAY.isoformat(), "tong": len(ket_qua), "khop": khop, "ket_qua": ket_qua, "ghi_chu": ghi_chu}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()

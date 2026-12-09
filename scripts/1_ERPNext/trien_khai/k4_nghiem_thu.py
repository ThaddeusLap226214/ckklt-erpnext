"""K4 — nghiệm thu 2 kịch bản (A: thép tuần 02/11 → 06/11 → trả 17/11 · B: thép bổ sung Đơn 3 17/11 → 21/11) và kiểm phụ (C1, C5.6, Đ2).

Chạy bằng REST, đăng nhập đúng user mẫu (kho@ = thủ kho, ketoan@ = kế toán kiêm mua hàng, giamdoc@).
Administrator chỉ làm phần "thay khối khác": sổ xuất thép tuần 44 (thay K3), hủy chứng từ thử.
Chạy lại không nhân đôi chứng từ: tên chứng từ lưu ở k4_nghiem_thu_trang_thai.json; phần đo số luôn chạy lại.
Cần chạy trước: k4_cau_hinh.py, k4_du_lieu.py (và k1_cau_hinh.py, k1_du_lieu.py, k1_nghiem_thu.py để có PROJ-0002).
    python -X utf8 scripts/1_ERPNext/trien_khai/k4_nghiem_thu.py
"""

import json
import os
import time
from datetime import date
from pathlib import Path

import _moi_truong

_moi_truong.nap_env()

from du_lieu_xuong import CONG_TY  # noqa: E402
from erp_client import ERPNext, LoiERP  # noqa: E402

TT_FILE = Path(__file__).with_name("k4_nghiem_thu_trang_thai.json")
KQ_FILE = Path(__file__).with_name("k4_nghiem_thu_ket_qua.json")
CTY = CONG_TY["ten"]
VT = CONG_TY["viet_tat"]
KHO_NVL = f"Kho nguyên vật liệu - {VT}"
THEP = "NVL-THEP-06"
NCC = "NCC Thép tấm A"
NCC_XE = "Hãng xe thuê (mẫu)"
DON_GIA = 22900
MAU_IN = "CKKLT 05-TT Đề nghị thanh toán"
PROJECT_DON3 = "PROJ-0002"

tt = json.loads(TT_FILE.read_text(encoding="utf-8")) if TT_FILE.exists() else {}
ket_qua = []


def luu():
    TT_FILE.write_text(json.dumps(tt, ensure_ascii=False, indent=1), encoding="utf-8")


def phien(user):
    return ERPNext(user=f"{user}@ckklt.local", password=os.environ["CKKLT_USER_PASSWORD"])


def tieu_de(s):
    print(f"\n=== {s} ===")


def so(kich_ban, muc, mong, may, chung_tu="", dung_sai=0.5):
    kieu_so = isinstance(mong, (int, float)) and isinstance(may, (int, float)) and not isinstance(mong, bool)
    khop = (abs(float(mong) - float(may)) < dung_sai) if kieu_so else mong == may
    ket_qua.append({"kb": kich_ban, "muc": muc, "mong_doi": mong, "may_ra": may, "chung_tu": chung_tu, "khop": bool(khop)})
    fm = (lambda v: f"{v:,}") if kieu_so else (lambda v: str(v))
    print(f"    [{'KHỚP' if khop else 'LỆCH'}] {muc}: mong đợi {fm(mong)} | máy {fm(may)}")


def bi_chan(ham):
    """Chạy ham; trả (True, thông báo lỗi) nếu máy từ chối."""
    try:
        ham()
        return False, ""
    except LoiERP as e:
        return True, str(e)


def workflow(erp, doctype, ten, hanh_dong):
    doc = erp.lay(doctype, ten)
    print(f"[API] Workflow {doctype} {ten}: '{hanh_dong}' (từ '{doc.get('workflow_state')}')")
    return erp.goi_ham("frappe.model.workflow.apply_workflow", {"doc": doc, "action": hanh_dong})["message"]


def hanh_dong_duoc(erp, doctype, ten):
    doc = erp.lay(doctype, ten)
    return sorted(t["action"] for t in erp.goi_ham("frappe.model.workflow.get_transitions", {"doc": doc})["message"])


def goi_ve(erp, ham, nguon):
    return erp.goi_ham(ham, {"source_name": nguon})["message"]


def bin_qty(erp, item, kho):
    r = erp.danh_sach("Bin", loc=[["item_code", "=", item], ["warehouse", "=", kho]], truong=["actual_qty"])
    return r[0]["actual_qty"] if r else 0.0


def chi_phi_du_an(erp, du_an):
    return erp.lay("Project", du_an)["total_purchase_cost"]


# ---------------------------------------------------------------- dữ liệu nền (thay K3)
def so_xuat_tuan_44(adm):
    tieu_de("0. Sổ xuất thép tuần 44 (26–31/10) — thay K3")
    if "nhap_dau" not in tt:
        tt["nhap_dau"] = adm.tao("Stock Entry", {
            "doctype": "Stock Entry", "stock_entry_type": "Material Receipt", "purpose": "Material Receipt", "company": CTY,
            "posting_date": "2026-10-25", "set_posting_time": 1, "posting_time": "07:00:00",
            "remarks": "Dữ liệu thử nghiệm thu K4 — thay K3: tồn thép đầu tuần 44",
            "items": [{"item_code": THEP, "qty": 6000, "t_warehouse": KHO_NVL, "basic_rate": DON_GIA}]}, khoa="-")
        adm.xac_nhan("Stock Entry", tt["nhap_dau"])
        luu()
    for khoa, ngay, kg in [("xuat_1", "2026-10-28", 2489), ("xuat_2", "2026-10-30", 3206)]:
        if khoa not in tt:
            tt[khoa] = adm.tao("Stock Entry", {
                "doctype": "Stock Entry", "stock_entry_type": "Material Issue", "purpose": "Material Issue", "company": CTY,
                "posting_date": ngay, "set_posting_time": 1, "posting_time": "16:00:00",
                "remarks": f"Dữ liệu thử nghiệm thu K4 — thay K3: xuất thép tuần 44 ({kg} kg, phôi 6N hoặc 4N/3N/6V/1T)",
                "items": [{"item_code": THEP, "qty": kg, "s_warehouse": KHO_NVL}]}, khoa="-")
            adm.xac_nhan("Stock Entry", tt[khoa])
            luu()
    print(f"    {tt['nhap_dau']}, {tt['xuat_1']}, {tt['xuat_2']}")


# ---------------------------------------------------------------- chuỗi mua dùng chung hai kịch bản
def de_nghi_mua(kho_, khoa, kg, ngay_lap, ngay_can, ghi_chu):
    if khoa not in tt:
        tt[khoa] = kho_.tao("Material Request", {
            "doctype": "Material Request", "material_request_type": "Purchase", "company": CTY, "transaction_date": ngay_lap,
            "schedule_date": ngay_can, "set_warehouse": KHO_NVL, "remarks": ghi_chu,
            "items": [{"item_code": THEP, "qty": kg, "uom": "Kg", "schedule_date": ngay_can, "warehouse": KHO_NVL}]}, khoa="-")
        kho_.xac_nhan("Material Request", tt[khoa])
        luu()
    return tt[khoa]


def dien_thue(erp, doc):
    """Trên form, mẫu thuế mặc định tự điền khi mở đơn mới; qua REST phải điền như form."""
    mau = erp.danh_sach("Purchase Taxes and Charges Template", loc=[["is_default", "=", 1], ["company", "=", CTY]], truong=["name"])[0]["name"]
    doc["taxes_and_charges"] = mau
    doc["taxes"] = erp.goi_ham("erpnext.controllers.accounts_controller.get_taxes_and_charges", {
        "master_doctype": "Purchase Taxes and Charges Template", "master_name": mau})["message"]


def don_mua(kt, gd, khoa, de_nghi, ngay_lap, ngay_giao):
    """kế toán Tạo → Đơn đặt mua, Gửi giám đốc duyệt; giám đốc Duyệt."""
    if khoa not in tt:
        doc = goi_ve(kt, "erpnext.stock.doctype.material_request.material_request.make_purchase_order", de_nghi)
        doc.update({"supplier": NCC, "transaction_date": ngay_lap, "schedule_date": ngay_giao})
        dien_thue(kt, doc)
        for d in doc["items"]:
            d["schedule_date"] = ngay_giao
        tt[khoa] = kt.tao("Purchase Order", doc, khoa="-")
        luu()
    po = kt.lay("Purchase Order", tt[khoa])
    if po["docstatus"] == 0 and po.get("workflow_state") in (None, "", "CKKLT Đơn mua nháp"):
        workflow(kt, "Purchase Order", tt[khoa], "CKKLT Gửi giám đốc duyệt đơn mua")
    if kt.lay("Purchase Order", tt[khoa])["docstatus"] == 0:
        workflow(gd, "Purchase Order", tt[khoa], "CKKLT Duyệt đơn mua")
    return tt[khoa]


def phieu_nhap(kho_, khoa, po, kg, ngay, so_phieu_ncc):
    if khoa not in tt:
        doc = goi_ve(kho_, "erpnext.buying.doctype.purchase_order.purchase_order.make_purchase_receipt", po)
        doc.update({"posting_date": ngay, "set_posting_time": 1, "supplier_delivery_note": so_phieu_ncc})
        for d in doc["items"]:
            d["qty"] = kg
            d["received_qty"] = kg
            d["stock_qty"] = kg
        tt[khoa] = kho_.tao("Purchase Receipt", doc, khoa="-")
        kho_.xac_nhan("Purchase Receipt", tt[khoa])
        luu()
    return tt[khoa]


def hoa_don_mua(kt, khoa, pr, so_hd, ngay):
    if khoa not in tt:
        doc = goi_ve(kt, "erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_invoice", pr)
        doc.update({"posting_date": ngay, "set_posting_time": 1, "bill_no": so_hd, "bill_date": ngay,
                    "remarks": f"K4: hóa đơn NCC {so_hd}"})
        doc.pop("due_date", None)
        doc.pop("payment_schedule", None)
        tt[khoa] = kt.tao("Purchase Invoice", doc, khoa="-")
        kt.xac_nhan("Purchase Invoice", tt[khoa])
        luu()
    return tt[khoa]


def thanh_toan(kt, khoa, pi, so_tien, ngay, tham_chieu):
    if khoa not in tt:
        doc = kt.goi_ham("erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry",
                         {"dt": "Purchase Invoice", "dn": pi})["message"]
        doc.update({"posting_date": ngay, "reference_date": ngay, "reference_no": tham_chieu, "mode_of_payment": "Wire Transfer",
                    "paid_amount": so_tien, "received_amount": so_tien, "base_paid_amount": so_tien,
                    "base_received_amount": so_tien, "remarks": "K4: trả NCC theo ủy nhiệm chi"})
        doc["references"][0]["allocated_amount"] = so_tien
        tt[khoa] = kt.tao("Payment Entry", doc, khoa="-")
        kt.xac_nhan("Payment Entry", tt[khoa])
        luu()
    return tt[khoa]


def cong_no_ap(kt, ngay, ten_ncc):
    r = kt.goi_ham("frappe.desk.query_report.run", {"report_name": "Accounts Payable", "filters": {
        "company": CTY, "report_date": ngay, "ageing_based_on": "Due Date", "range": "30, 60, 90, 120",
        "party_type": "Supplier", "party": [ten_ncc]}})["message"]["result"]
    return [x for x in r if isinstance(x, dict) and x.get("voucher_no")]


# ---------------------------------------------------------------- Kịch bản A
def kich_ban_a(adm, kho_, kt, gd):
    tieu_de("KỊCH BẢN A — Thép tuần (C2 → C6)")
    kb = "A"
    # 1. thủ kho đọc báo cáo xuất tuần trước
    r = kho_.goi_ham("frappe.desk.query_report.run", {"report_name": "Item Wise Consumption", "filters": {
        "from_date": "2026-10-26", "to_date": "2026-10-31"}})["message"]["result"]
    dong = [x for x in r if isinstance(x, dict) and x.get("item") == THEP]
    xuat = dong[0]["consumed_qty"] if dong else 0
    so(kb, "Báo cáo xuất thép 26–31/10 (kg)", 5695, xuat, "Item Wise Consumption")
    mr = de_nghi_mua(kho_, "a_mr", 5695, "2026-11-02", "2026-11-06", "K4 kịch bản A: thép tuần 45 = đúng lượng xuất tuần 44 (5.695 kg)")
    so(kb, "Đề nghị mua (kg)", 5695, kho_.lay("Material Request", mr)["items"][0]["qty"], mr)

    # thử quyền trên một đơn nháp (làm trước khi lập đơn thật: đề nghị mua chưa có đơn nào Submit)
    if "a_quyen" not in tt:
        doc = goi_ve(kt, "erpnext.stock.doctype.material_request.material_request.make_purchase_order", mr)
        doc.update({"supplier": NCC, "transaction_date": "2026-11-02", "schedule_date": "2026-11-06"})
        dien_thue(kt, doc)
        ten_thu = kt.tao("Purchase Order", doc, khoa="-")
        chan, _ = bi_chan(lambda: kt.xac_nhan("Purchase Order", ten_thu))
        workflow(kt, "Purchase Order", ten_thu, "CKKLT Gửi giám đốc duyệt đơn mua")
        kt_dd = hanh_dong_duoc(kt, "Purchase Order", ten_thu)
        gd_dd = hanh_dong_duoc(gd, "Purchase Order", ten_thu)
        workflow(gd, "Purchase Order", ten_thu, "CKKLT Trả lại đơn mua")
        tra_lai = kt.lay("Purchase Order", ten_thu)["workflow_state"]
        adm.goi_ham("frappe.client.delete", {"doctype": "Purchase Order", "name": ten_thu})
        tt["a_quyen"] = {"ten": ten_thu, "chan": chan, "kt": kt_dd, "gd": gd_dd, "tra_lai": tra_lai}
        luu()
    q = tt["a_quyen"]
    so(kb, "Purchase User tự Submit đơn nháp (qua REST) bị chặn", True, q["chan"], q["ten"])
    so(kb, "Hành động kế toán thấy ở 'Chờ giám đốc duyệt'", [], q["kt"], q["ten"])
    so(kb, "Hành động giám đốc thấy ở 'Chờ giám đốc duyệt'", ["CKKLT Duyệt đơn mua", "CKKLT Trả lại đơn mua"], q["gd"], q["ten"])
    so(kb, "Giám đốc 'Trả lại' → đơn về nháp", "CKKLT Đơn mua nháp", q["tra_lai"], q["ten"])

    # 2. kế toán lập đơn mua
    po_ten = don_mua(kt, gd, "a_po", mr, "2026-11-02", "2026-11-06")
    po = kt.lay("Purchase Order", po_ten)
    hom_nay = date.today()
    so(kb, "Số đơn mua tự sinh theo ngày lập thực (DH-YY-MMDD-nn)", f"DH-{hom_nay:%y-%m%d}-", po_ten[:-2], po_ten)
    so(kb, "Đơn giá tự hiện (Item Price)", 22900, po["items"][0]["rate"], po_ten)
    so(kb, "Đơn mua: thành tiền", 130415500, po["total"], po_ten)
    so(kb, "Đơn mua: VAT", 13041550, po["total_taxes_and_charges"], po_ten)
    so(kb, "Đơn mua: cộng", 143457050, po["grand_total"], po_ten)
    so(kb, "Mẫu thanh toán lấy từ NCC", "Nợ 11 ngày", po.get("payment_terms_template"), po_ten)
    so(kb, "Đơn mua sau duyệt: docstatus", 1, po["docstatus"], po_ten)
    so(kb, "Đơn mua không gắn dự án", None, po["items"][0].get("project"), po_ten)

    # quyền duyệt
    # thông báo cho giám đốc
    time.sleep(6)
    tb = adm.danh_sach("Notification Log", loc=[["for_user", "=", "giamdoc@ckklt.local"], ["document_name", "=", po_ten]],
                       truong=["subject"])
    so(kb, "Giám đốc nhận thông báo đơn chờ duyệt", True, len(tb) > 0, po_ten)

    # In đơn gửi NCC
    html = kt.goi_ham("frappe.www.printview.get_html_and_style", {"doc": "Purchase Order", "name": po_ten})["message"]["html"]
    so(kb, "In đơn mua ra được (có tên NCC)", True, NCC in html, po_ten)

    # 3. hàng về
    truoc = bin_qty(adm, THEP, KHO_NVL)
    pr = phieu_nhap(kho_, "a_pr", po_ten, 5702, "2026-11-06", "PGH-A-0606")
    sau = bin_qty(adm, THEP, KHO_NVL)
    pr_d = kho_.lay("Purchase Receipt", pr)
    so(kb, "Phiếu nhập: giá trị hàng (5.702 × 22.900)", 130575800, pr_d["total"], pr)
    so(kb, "Phiếu nhập: SL nhận (kg)", 5702, pr_d["items"][0]["received_qty"], pr)
    so(kb, "Tồn thép kho NVL sau nhập − trước (chỉ đo khi chạy lần đầu)", 5702, round(sau - truoc, 3) if "a_pr_ton" not in tt else tt["a_pr_ton"], pr)
    tt.setdefault("a_pr_ton", round(sau - truoc, 3))
    luu()

    # 4. hóa đơn mua
    pi = hoa_don_mua(kt, "a_pi", pr, "HD-A-0441", "2026-11-06")
    pi_d = kt.lay("Purchase Invoice", pi)
    so(kb, "Hóa đơn mua: thành tiền", 130575800, pi_d["total"], pi)
    so(kb, "Hóa đơn mua: VAT", 13057580, pi_d["total_taxes_and_charges"], pi)
    so(kb, "Hóa đơn mua: cộng", 143633380, pi_d["grand_total"], pi)
    so(kb, "Hóa đơn: hạn thanh toán (06/11 + 11 ngày)", "2026-11-17", str(pi_d["due_date"]), pi)
    so(kb, "Hóa đơn: không xuất kho (update_stock tắt)", 0, pi_d["update_stock"], pi)
    so(kb, "Hóa đơn: số hóa đơn NCC", "HD-A-0441", pi_d["bill_no"], pi)
    so(kb, "Chênh hóa đơn so với đơn (trước thuế)", 160300, pi_d["total"] - po["total"], pi)
    so(kb, "Hóa đơn nối đơn mua và phiếu nhập", True,
       bool(pi_d["items"][0].get("purchase_order") == po_ten and pi_d["items"][0].get("purchase_receipt") == pr), pi)
    # in 05-TT
    html = kt.goi_ham("frappe.www.printview.get_html_and_style",
                      {"doc": "Purchase Invoice", "name": pi, "print_format": MAU_IN})["message"]["html"]
    so(kb, "Mẫu in 05-TT ra đủ NCC, số hóa đơn, số tiền", True,
       all(s in html for s in ("ĐỀ NGHỊ THANH TOÁN", NCC, "HD-A-0441", "143,633,380")), pi)

    # Hóa đơn mua không nối đơn / phiếu bị chặn
    if "a_pi_loi" not in tt:
        doc = {"doctype": "Purchase Invoice", "supplier": NCC, "company": CTY, "posting_date": "2026-11-06", "set_posting_time": 1,
               "bill_no": "HD-A-THU-CHAN", "bill_date": "2026-11-06", "update_stock": 0,
               "remarks": "K4 thử: hóa đơn không nối đơn/phiếu (phải bị chặn)",
               "items": [{"item_code": THEP, "qty": 10, "rate": DON_GIA}]}
        ds = {}

        def thu():
            ds["ten"] = kt.tao("Purchase Invoice", doc, khoa="-")
            kt.xac_nhan("Purchase Invoice", ds["ten"])
        chan, tin = bi_chan(thu)
        tt["a_pi_loi"] = {"ten": ds.get("ten", "(máy chặn ngay khi lưu nháp)"), "chan": chan, "tin": "Purchase Order Required" in tin}
        if ds.get("ten"):
            adm.goi_ham("frappe.client.delete", {"doctype": "Purchase Invoice", "name": ds["ten"]})
        luu()
    so(kb, "Hóa đơn không nối đơn/phiếu: bị chặn 'Purchase Order Required'", True,
       tt["a_pi_loi"]["chan"] and tt["a_pi_loi"]["tin"], tt["a_pi_loi"]["ten"])

    # công nợ trước khi trả
    ap = cong_no_ap(kt, "2026-11-12", NCC)
    so(kb, "Công nợ NCC Thép tấm A ngày 12/11 (Accounts Payable)", 143633380, round(sum(x.get("outstanding", 0) for x in ap), 2),
       "Accounts Payable")

    # 5. trả tiền 17/11
    pe = thanh_toan(kt, "a_pe", pi, 143633380, "2026-11-17", "UNC-26-1117-01")
    pi_d = kt.lay("Purchase Invoice", pi)
    so(kb, "Sau trả tiền: còn nợ", 0, pi_d["outstanding_amount"], pe)
    so(kb, "Sau trả tiền: trạng thái hóa đơn", "Paid", pi_d["status"], pe)
    ap2 = cong_no_ap(kt, "2026-11-17", NCC)
    so(kb, "Công nợ ngày 17/11 sau thanh toán (số dòng còn nợ của hóa đơn A)", 0,
       len([x for x in ap2 if x.get("voucher_no") == pi and x.get("outstanding")]), "Accounts Payable")

    # Purchase Order Analysis
    r = kt.goi_ham("frappe.desk.query_report.run", {"report_name": "Purchase Order Analysis", "filters": {
        "company": CTY, "from_date": "2026-11-01", "to_date": "2026-11-30"}})["message"]["result"]
    dong = [x for x in r if isinstance(x, dict) and x.get("purchase_order") == po_ten]
    so(kb, "Purchase Order Analysis có dòng của đơn (SL đặt 5.695, nhận 5.702)", [5695, 5702],
       [dong[0].get("qty"), dong[0].get("received_qty")] if dong else [], po_ten)


# ---------------------------------------------------------------- Kịch bản B
def kich_ban_b(adm, kho_, kt, gd):
    tieu_de("KỊCH BẢN B — Thép bổ sung Đơn 3 (C2 → C6)")
    kb = "B"
    mr = de_nghi_mua(kho_, "b_mr", 1316, "2026-11-17", "2026-11-21",
                     "K4 kịch bản B: thép bổ sung Đơn 3 (949 phôi ≈ 1.316 kg), không gắn dự án")
    mr_d = kho_.lay("Material Request", mr)
    so(kb, "Đề nghị mua (kg), không gắn dự án", [1316, None], [mr_d["items"][0]["qty"], mr_d["items"][0].get("project")], mr)
    if "b_cp" not in tt:
        tt["b_cp"] = {"truoc": chi_phi_du_an(adm, PROJECT_DON3)}
        luu()
    po_ten = don_mua(kt, gd, "b_po", mr, "2026-11-17", "2026-11-21")
    po = kt.lay("Purchase Order", po_ten)
    so(kb, "Đơn mua: thành tiền", 30136400, po["total"], po_ten)
    so(kb, "Đơn mua: VAT", 3013640, po["total_taxes_and_charges"], po_ten)
    so(kb, "Đơn mua: cộng", 33150040, po["grand_total"], po_ten)
    pr = phieu_nhap(kho_, "b_pr", po_ten, 1318, "2026-11-21", "PGH-A-0621")
    pr_d = kho_.lay("Purchase Receipt", pr)
    so(kb, "Phiếu nhập: giá trị (1.318 × 22.900)", 30182200, pr_d["total"], pr)
    pi = hoa_don_mua(kt, "b_pi", pr, "HD-A-0460", "2026-11-21")
    pi_d = kt.lay("Purchase Invoice", pi)
    so(kb, "Hóa đơn mua: thành tiền", 30182200, pi_d["total"], pi)
    so(kb, "Hóa đơn mua: cộng", 33200420, pi_d["grand_total"], pi)
    so(kb, "Hóa đơn: hạn thanh toán (21/11 + 11 ngày)", "2026-12-02", str(pi_d["due_date"]), pi)
    so(kb, "Hóa đơn thép không có project", None, pi_d["items"][0].get("project"), pi)
    if "sau_thep" not in tt["b_cp"]:
        tt["b_cp"]["sau_thep"] = chi_phi_du_an(adm, PROJECT_DON3)
        luu()
    so(kb, "Project Đơn 3: total_purchase_cost không tăng sau hóa đơn thép", tt["b_cp"]["truoc"], tt["b_cp"]["sau_thep"], PROJECT_DON3)

    # xe thuê: hóa đơn dịch vụ không qua đơn mua, gắn project
    if "b_pi_xe" not in tt:
        tt["b_pi_xe"] = kt.tao("Purchase Invoice", {
            "doctype": "Purchase Invoice", "supplier": NCC_XE, "company": CTY, "posting_date": "2026-12-02", "set_posting_time": 1,
            "bill_no": "HD-X-0231", "bill_date": "2026-12-02", "update_stock": 0,
            "remarks": "K4: xe thuê 2 chuyến Đơn 3 (Bệnh viện D), 2 × 3.000.000",
            "items": [{"item_code": "DV-XE-THUE", "qty": 2, "rate": 3000000, "project": PROJECT_DON3}]}, khoa="-")
        kt.xac_nhan("Purchase Invoice", tt["b_pi_xe"])
        luu()
    xe = kt.lay("Purchase Invoice", tt["b_pi_xe"])
    so(kb, "Hóa đơn xe thuê (không qua đơn mua) Submit được; thành tiền", 6000000, xe["total"], tt["b_pi_xe"])
    if "sau_xe" not in tt["b_cp"]:
        tt["b_cp"]["sau_xe"] = chi_phi_du_an(adm, PROJECT_DON3)
        luu()
    so(kb, "Project Đơn 3: total_purchase_cost tăng đúng tiền xe thuê (đo lúc chạy lần đầu)", 6000000,
       tt["b_cp"]["sau_xe"] - tt["b_cp"]["sau_thep"], PROJECT_DON3)
    if "b_pi_xe_trung" not in tt:
        chan, tin = bi_chan(lambda: kt.tao("Purchase Invoice", {
            "doctype": "Purchase Invoice", "supplier": NCC_XE, "company": CTY, "posting_date": "2026-12-03", "set_posting_time": 1,
            "bill_no": "HD-X-0231", "bill_date": "2026-12-03", "update_stock": 0, "remarks": "K4 thử: trùng số hóa đơn (phải bị chặn)",
            "items": [{"item_code": "DV-XE-THUE", "qty": 1, "rate": 1000000}]}, khoa="-"))
        tt["b_pi_xe_trung"] = {"chan": chan, "tin": tin[:200]}
        luu()
    so(kb, "Hóa đơn NCC trùng số bị chặn (check_supplier_invoice_uniqueness)", True, tt["b_pi_xe_trung"]["chan"], NCC_XE)

    # thời gian đặt → hàng về
    so(kb, "Thời gian đặt → hàng về (ngày)", 4,
       (date.fromisoformat(pr_d["posting_date"]) - date.fromisoformat(mr_d["transaction_date"])).days, po_ten)
    # công nợ còn lại
    ap = cong_no_ap(kt, "2026-11-30", NCC)
    so(kb, "Công nợ NCC Thép tấm A ngày 30/11 (chỉ hóa đơn B)", 33200420, round(sum(x.get("outstanding", 0) for x in ap), 2),
       "Accounts Payable")
    so(kb, "Hạn trả trên báo cáo", ["2026-12-02"], sorted({str(x.get("due_date")) for x in ap}), "Accounts Payable")


# ---------------------------------------------------------------- Kiểm phụ C1
def kiem_ncc_moi(adm, kt, gd, kho_):
    tieu_de("KIỂM PHỤ — C1: NCC mới phải qua giám đốc duyệt")
    kb = "C1"
    ten = "NCC thử K4 (xóa được)"
    ten_ep = "NCC thử K4 ép duyệt (xóa được)"
    if "c1" not in tt:
        ds = []
        tt["ncc_moi"] = kt.tao("Supplier", {"doctype": "Supplier", "supplier_name": ten, "supplier_group": "Raw Material",
                                           "supplier_type": "Company", "tax_id": "0400000000", "payment_terms": "Nợ 30 ngày"}, khoa=ten)
        d = adm.lay("Supplier", ten)
        ds.append(["Kế toán tạo NCC mới: chưa duyệt (disabled = 1; đọc bằng Administrator vì ô này ẩn với Purchase User)", 1, d["disabled"], ten])
        chan, tin = bi_chan(lambda: kt.tao("Purchase Order", {
            "doctype": "Purchase Order", "supplier": ten, "company": CTY, "transaction_date": "2026-11-03", "schedule_date": "2026-11-10",
            "items": [{"item_code": THEP, "qty": 1, "schedule_date": "2026-11-10", "warehouse": KHO_NVL}]}, khoa="-"))
        ds.append(["Lập đơn mua cho NCC chưa duyệt bị chặn (PartyDisabled)", True, chan and "PartyDisabled" in tin, ten])
        ds.append(["Hành động kế toán thấy ở NCC nháp", ["CKKLT Gửi giám đốc duyệt NCC"], hanh_dong_duoc(kt, "Supplier", ten), ten])
        workflow(kt, "Supplier", ten, "CKKLT Gửi giám đốc duyệt NCC")
        ds.append(["Hành động kế toán thấy ở 'Chờ giám đốc duyệt'", [], hanh_dong_duoc(kt, "Supplier", ten), ten])
        ds.append(["Hành động giám đốc thấy", ["CKKLT Duyệt NCC mới", "CKKLT Trả lại NCC"], hanh_dong_duoc(gd, "Supplier", ten), ten])
        workflow(gd, "Supplier", ten, "CKKLT Duyệt NCC mới")
        d = adm.lay("Supplier", ten)
        ds.append(["Sau giám đốc duyệt: disabled và trạng thái", [0, "CKKLT NCC đã duyệt"], [d["disabled"], d.get("workflow_state")], ten])
        thu = kt.tao("Supplier", {"doctype": "Supplier", "supplier_name": ten_ep, "supplier_group": "Raw Material",
                                  "supplier_type": "Company", "disabled": 0}, khoa=ten_ep)
        ds.append(["Kế toán tạo NCC với disabled = 0: máy vẫn giữ chưa duyệt (ô chỉ giám đốc sửa)", 1, adm.lay("Supplier", thu)["disabled"], thu])
        ds.append(["Thủ kho không sửa được NCC (PermissionError)", True,
                   bi_chan(lambda: kho_.cap_nhat("Supplier", NCC, {"supplier_details": "thử"}))[0], NCC])
        ds.append(["NCC thép: Payment Terms Template", "Nợ 11 ngày", kt.lay("Supplier", NCC)["payment_terms"], NCC])
        tt["c1"] = ds
        luu()
    for muc, mong, may, ct in tt["c1"]:
        so(kb, muc, mong, may, ct)


def main():
    adm = ERPNext()
    kho_, kt, gd = phien("kho"), phien("ketoan"), phien("giamdoc")
    so_xuat_tuan_44(adm)
    kich_ban_a(adm, kho_, kt, gd)
    kich_ban_b(adm, kho_, kt, gd)
    kiem_ncc_moi(adm, kt, gd, kho_)
    tong = len(ket_qua)
    khop = sum(1 for k in ket_qua if k["khop"])
    print(f"\n=== TỔNG: {khop}/{tong} mục khớp ===")
    for k in ket_qua:
        if not k["khop"]:
            print(f"  LỆCH: [{k['kb']}] {k['muc']}: mong đợi {k['mong_doi']} | máy {k['may_ra']}")
    KQ_FILE.write_text(json.dumps(ket_qua, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()

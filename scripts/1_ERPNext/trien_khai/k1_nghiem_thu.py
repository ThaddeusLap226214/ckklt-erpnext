"""K1 — nghiệm thu 3 kịch bản (A: đơn gấp Bệnh viện D · B: Đại lý E có hạn mức · C: đơn dự án cọc 30%/70%).

Chạy bằng REST, đăng nhập đúng user mẫu (kinhdoanh@, ketoan@, giamdoc@) để quyền được kiểm thật.
Bước "thủ kho ghi xuất" thuộc K3.C9 (chưa dựng) nên do Administrator thay (đánh dấu THAY K3.C9).
Chạy lại không nhân đôi chứng từ: tên chứng từ lưu ở k1_nghiem_thu_trang_thai.json; phần đo số luôn chạy lại.
Cần chạy trước: k1_cau_hinh.py, k1_du_lieu.py.
    python -X utf8 scripts/1_ERPNext/trien_khai/k1_nghiem_thu.py
"""

import json
import os
import time
from pathlib import Path

import _moi_truong

_moi_truong.nap_env()

from du_lieu_xuong import CONG_TY  # noqa: E402
from erp_client import ERPNext, LoiERP  # noqa: E402

TT_FILE = Path(__file__).with_name("k1_nghiem_thu_trang_thai.json")
KQ_FILE = Path(__file__).with_name("k1_nghiem_thu_ket_qua.json")
CTY = CONG_TY["ten"]
VT = CONG_TY["viet_tat"]
KHO = f"Kho thành phẩm - {VT}"
THUE = f"CKKLT VAT 10% - {VT}"
MAU_COC = "Cọc 30% – 70% sau nghiệm thu"
MA = "LOCKER-6N"
GIA_VON_BOM = 1487544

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
    khop = (abs(float(mong) - float(may)) < dung_sai) if isinstance(mong, (int, float)) and isinstance(may, (int, float)) else mong == may
    ket_qua.append({"kb": kich_ban, "muc": muc, "mong_doi": mong, "may_ra": may, "chung_tu": chung_tu, "khop": bool(khop)})
    print(f"    [{'KHỚP' if khop else 'LỆCH'}] {muc}: mong đợi {mong:,} | máy {may:,}" if isinstance(mong, (int, float))
          and isinstance(may, (int, float)) else f"    [{'KHỚP' if khop else 'LỆCH'}] {muc}: mong đợi {mong} | máy {may}")


def workflow(erp, doctype, ten, hanh_dong):
    doc = erp.lay(doctype, ten)
    print(f"[API] Workflow {doctype} {ten}: '{hanh_dong}' (từ '{doc.get('workflow_state')}')")
    return erp.goi_ham("frappe.model.workflow.apply_workflow", {"doc": doc, "action": hanh_dong})["message"]


def goi_ve(erp, ham, nguon):
    return erp.goi_ham(ham, {"source_name": nguon})["message"]


# ---------------------------------------------------------------- dữ liệu nền
def ton_kho(adm):
    tieu_de("0. Tồn kho thử nghiệm (thay sản xuất K2)")
    if "nhap_kho" not in tt:
        tt["nhap_kho"] = adm.tao("Stock Entry", {
            "doctype": "Stock Entry", "stock_entry_type": "Material Receipt", "purpose": "Material Receipt", "company": CTY,
            "posting_date": "2026-11-01", "set_posting_time": 1, "posting_time": "07:00:00",
            "remarks": "Dữ liệu thử nghiệm thu K1 — thay sản xuất K2",
            "items": [{"item_code": MA, "qty": 300, "t_warehouse": KHO, "basic_rate": GIA_VON_BOM, "allow_zero_valuation_rate": 0}]},
            khoa="-")
        adm.xac_nhan("Stock Entry", tt["nhap_kho"])
        luu()
    print(f"    {tt['nhap_kho']}: nhập 300 {MA} vào {KHO}, giá {GIA_VON_BOM:,} (giá BOM)")


# ---------------------------------------------------------------- hàm dùng chung
def dien_gia(erp, doc):
    """REST không chạy phần điền giá của form; gọi get_item_details như trình duyệt rồi điền vào dòng hàng."""
    doc["selling_price_list"] = "Niêm yết"
    doc["taxes_and_charges"] = THUE
    for d in doc["items"]:
        kq = erp.goi_ham("erpnext.stock.get_item_details.get_item_details", {"ctx": json.dumps({
            "item_code": d["item_code"], "company": CTY, "doctype": "Quotation", "currency": "VND", "conversion_rate": 1,
            "selling_price_list": "Niêm yết", "price_list_currency": "VND", "plc_conversion_rate": 1,
            "customer": doc["party_name"], "qty": d["qty"], "transaction_date": doc["transaction_date"],
            "ignore_pricing_rule": 0})})["message"]
        for k in ("item_name", "description", "uom", "conversion_factor", "price_list_rate", "discount_percentage",
                  "discount_amount", "rate", "pricing_rules", "item_group"):
            if k in kq:
                d[k] = kq[k]
    doc["taxes"] = erp.goi_ham("erpnext.controllers.accounts_controller.get_taxes_and_charges", {
        "master_doctype": "Sales Taxes and Charges Template", "master_name": THUE})["message"]


def bao_gia(kd, khoa, khach, so_luong, ngay, them=None):
    if khoa not in tt:
        doc = {"doctype": "Quotation", "quotation_to": "Customer", "party_name": khach, "company": CTY, "order_type": "Sales",
               "transaction_date": ngay, "valid_till": "2026-12-31", "items": [{"item_code": MA, "qty": so_luong}], **(them or {})}
        dien_gia(kd, doc)
        tt[khoa] = kd._goi("POST", "/api/resource/Quotation", doc)["data"]["name"]
        luu()
    return kd.lay("Quotation", tt[khoa])


def don_tu_bao_gia(kd, khoa, bao_gia_ten, thay):
    if khoa not in tt:
        doc = goi_ve(kd, "erpnext.selling.doctype.quotation.quotation.make_sales_order", bao_gia_ten)
        for k, v in thay.items():
            if k != "items_ngay":
                doc[k] = v
        for d in doc["items"]:
            d["delivery_date"] = thay["delivery_date"]
            if d["item_code"] == MA:
                d["warehouse"] = KHO
        tt[khoa] = kd.tao("Sales Order", doc, khoa="-")
        luu()
    return tt[khoa]


def phieu_thu(kt, nguon_dt, nguon, so_tien, ngay, tham_chieu):
    doc = kt.goi_ham("erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry",
                     {"dt": nguon_dt, "dn": nguon})["message"]
    doc.update({"posting_date": ngay, "reference_date": ngay, "reference_no": tham_chieu, "mode_of_payment": "Wire Transfer",
                "paid_amount": so_tien, "received_amount": so_tien, "base_paid_amount": so_tien,
                "base_received_amount": so_tien})
    doc["references"][0]["allocated_amount"] = so_tien
    ten = kt.tao("Payment Entry", doc, khoa="-")
    kt.xac_nhan("Payment Entry", ten)
    return ten


def phieu_giao(kd, kt, adm, khoa, don, so_luong, ngay):
    """KD tạo phiếu giao nháp từ đơn -> gửi yêu cầu xuất -> kế toán xác nhận -> (THAY K3.C9) Administrator ghi xuất."""
    if khoa not in tt:
        doc = goi_ve(kd, "erpnext.selling.doctype.sales_order.sales_order.make_delivery_note", don)
        doc.update({"posting_date": ngay, "set_posting_time": 1, "posting_time": "09:00:00"})
        for d in doc["items"]:
            d["qty"] = so_luong
            d["warehouse"] = KHO
        tt[khoa] = kd.tao("Delivery Note", doc, khoa="-")
        luu()
    ten = tt[khoa]
    dn = kd.lay("Delivery Note", ten)
    if dn["workflow_state"] == "CKKLT Phiếu nháp":
        workflow(kd, "Delivery Note", ten, "CKKLT Gửi yêu cầu xuất")
        dn = kt.lay("Delivery Note", ten)
    if dn["workflow_state"] == "CKKLT Chờ kế toán xác nhận":
        so_don = kt.lay("Sales Order", don)
        print(f"    kế toán thấy đơn {don}: advance_paid = {so_don['advance_paid']:,.0f}, tổng {so_don['grand_total']:,.0f}")
        workflow(kt, "Delivery Note", ten, "CKKLT Xác nhận đủ điều kiện xuất")
        dn = kt.lay("Delivery Note", ten)
    if dn["workflow_state"] == "CKKLT Đã xác nhận xuất":
        workflow(adm, "Delivery Note", ten, "CKKLT Ghi xuất kho")  # THAY K3.C9: thủ kho ghi xuất
    return adm.lay("Delivery Note", ten)


def hoa_don_tu(kt, khoa, ham, nguon, ngay):
    if khoa not in tt:
        doc = goi_ve(kt, ham, nguon)
        doc.update({"posting_date": ngay, "set_posting_time": 1, "payment_schedule": []})
        doc.pop("due_date", None)  # để máy tính lại hạn thanh toán theo ngày hóa đơn (form làm việc này khi đổi ngày)
        tt[khoa] = kt.tao("Sales Invoice", doc, khoa="-")
        kt.xac_nhan("Sales Invoice", tt[khoa])
        luu()
    return kt.lay("Sales Invoice", tt[khoa])


# ---------------------------------------------------------------- Kịch bản A
def kich_ban_a(kd, gd, kt):
    tieu_de("KỊCH BẢN A — Đơn 3, đơn gấp Bệnh viện D")
    if not kd.co_ton_tai("Customer", "Bệnh viện D"):
        kd.tao("Customer", {"doctype": "Customer", "customer_name": "Bệnh viện D", "customer_type": "Company",
                            "customer_group": "Dự án", "territory": "All Territories", "payment_terms": MAU_COC}, khoa="Bệnh viện D")
    q = bao_gia(kd, "A_bao_gia", "Bệnh viện D", 80, "2026-11-17", {
        "ckklt_don_gap": 1, "ckklt_ngay_giao_hua": "2026-12-02", "ckklt_cp_tang_ca": 3040000, "ckklt_cp_xe_thue": 6000000,
        "ckklt_cp_cuoc_thep": 0})
    ten = q["name"]
    hang = next(d for d in q["items"] if d["item_code"] == MA)
    so("A", "Đơn giá sau giảm dự án", 2007000, hang["rate"], ten)
    so("A", "Tiền hàng (trước phụ phí)", 160560000, sum(d["amount"] for d in q["items"] if d["item_code"] == MA), ten)
    so("A", "Giá thành đầy đủ x SL", 155162400, q["ckklt_gia_von_day_du"], ten, dung_sai=100)  # lệch làm tròn: giá thành máy 1.939.530,495/tủ, thiết kế làm tròn 1.939.530
    so("A", "Lãi theo bảng", 5397600, q["ckklt_lai_theo_bang"], ten, dung_sai=100)  # lệch làm tròn: giá thành máy 1.939.530,495/tủ, thiết kế làm tròn 1.939.530
    so("A", "Lãi không phụ phí", -3642400, q["ckklt_lai_khong_phu_phi"], ten, dung_sai=100)  # lệch làm tròn: giá thành máy 1.939.530,495/tủ, thiết kế làm tròn 1.939.530
    so("A", "Phụ phí hòa vốn (%)", 2.27, q["ckklt_hoa_von_pct"], ten)
    if q["workflow_state"] == "CKKLT Nháp":
        workflow(kd, "Quotation", ten, "CKKLT Gửi giám đốc duyệt")
        q = gd.lay("Quotation", ten)
    if q["workflow_state"] == "CKKLT Chờ GĐ duyệt":
        gd.cap_nhat("Quotation", ten, {"ckklt_phu_phi_pct": 0.5})
        bi_chan = False
        try:
            workflow(gd, "Quotation", ten, "CKKLT Giám đốc duyệt")
        except LoiERP as e:
            bi_chan = "hòa vốn" in str(e)
        so("A", "Phụ phí 0,5% (< hòa vốn, không lý do): duyệt bị chặn", "Bị chặn", "Bị chặn" if bi_chan else "Duyệt được", ten)
        gd.cap_nhat("Quotation", ten, {"ckklt_phu_phi_pct": 12})
        workflow(gd, "Quotation", ten, "CKKLT Giám đốc duyệt")
        q = gd.lay("Quotation", ten)
    so("A", "Trạng thái báo giá sau duyệt", "CKKLT Đã duyệt", q["workflow_state"], ten)
    phu = next(d for d in q["items"] if d["item_code"] == "PHU-PHI-DON-GAP")
    so("A", "Phụ phí 12%", 19267200, phu["amount"], ten)
    so("A", "Lãi dự kiến cuối", 15624800, q["ckklt_lai_du_kien"], ten, dung_sai=100)  # lệch làm tròn: giá thành máy 1.939.530,495/tủ, thiết kế làm tròn 1.939.530
    so("A", "Tổng cộng báo giá (đã VAT)", 197809920, q["grand_total"], ten)

    don = don_tu_bao_gia(kd, "A_don", ten, {
        "transaction_date": "2026-11-18", "delivery_date": "2026-12-02", "po_no": "HĐ-26/130/BVD", "po_date": "2026-11-18",
        "payment_terms_template": MAU_COC, "ckklt_phat_tre_pct_ngay": 0.1, "ckklt_phat_tre_tran_pct": 5})
    if kd.lay("Sales Order", don)["docstatus"] == 0:
        kd.xac_nhan("Sales Order", don)
    d = kd.lay("Sales Order", don)
    so("A", "Tổng đơn bán", 197809920, d["grand_total"], don)
    so("A", "Số tiền cọc 30% (lịch thanh toán dòng 1)", 59342976, d["payment_schedule"][0]["payment_amount"], don)
    so("A", "Số tiền còn lại 70%", 138466944, d["payment_schedule"][1]["payment_amount"], don)
    so("A", "Hồ sơ lãi đơn (Project) tự mở khi Submit", "có", "có" if d.get("project") else "không", d.get("project") or don)
    if "A_coc" not in tt:
        tt["A_coc"] = phieu_thu(kt, "Sales Order", don, 59342976, "2026-11-18", "BVD cọc HĐ-26/130/BVD")
        luu()
    d = kt.lay("Sales Order", don)
    so("A", "advance_paid của đơn sau thu cọc", 59342976, d["advance_paid"], tt["A_coc"])


# ---------------------------------------------------------------- Kịch bản B
def kich_ban_b(kd, gd, kt, adm):
    tieu_de("KỊCH BẢN B — Đại lý E có hạn mức")
    q = bao_gia(kd, "B_bao_gia", "Đại lý E", 24, "2026-11-04")
    ten = q["name"]
    hang = next(d for d in q["items"] if d["item_code"] == MA)
    so("B", "Đơn giá đại lý (giảm 16%)", 1873200, hang["rate"], ten)
    so("B", "Tiền hàng", 44956800, q["net_total"], ten)
    so("B", "Tổng báo giá (đã VAT)", 49452480, q["grand_total"], ten)
    if q["workflow_state"] == "CKKLT Nháp":
        workflow(kd, "Quotation", ten, "CKKLT Gửi khách")
        q = kd.lay("Quotation", ten)
    so("B", "Đơn thường: 'Gửi khách' đi thẳng tới Đã duyệt, không qua giám đốc", "CKKLT Đã duyệt", q["workflow_state"], ten)

    thay = {"transaction_date": "2026-11-05", "delivery_date": "2026-11-06", "po_no": "E-1105", "po_date": "2026-11-05"}
    don = don_tu_bao_gia(kd, "B_don", ten, thay)
    d = kd.lay("Sales Order", don)
    so("B", "Mẫu thanh toán của đơn (lấy từ hồ sơ khách)", "Nợ 30 ngày", d.get("payment_terms_template"), don)
    if d["docstatus"] == 0:
        try:
            kd.xac_nhan("Sales Order", don)
            qua = True
        except LoiERP as e:
            qua = False
            ghi_chu.append(f"B: Submit đơn #1 bị chặn: {str(e)[:300]}")
        so("B", "Submit đơn #1 (dư nợ 92.163.456 ≤ hạn mức 100.000.000) không cần giám đốc", "Qua", "Qua" if qua else "Bị chặn", don)
    else:
        so("B", "Submit đơn #1 (dư nợ 92.163.456 ≤ hạn mức 100.000.000) không cần giám đốc", "Qua", "Qua", don)

    dn = phieu_giao(kd, kt, adm, "B_giao", don, 24, "2026-11-06")
    so("B", "Phiếu giao sau 'Ghi xuất kho'", "CKKLT Đã ghi xuất", dn["workflow_state"], dn["name"])
    si = hoa_don_tu(kt, "B_hoa_don", "erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice", dn["name"], "2026-11-06")
    so("B", "Hóa đơn bán: tổng", 49452480, si["grand_total"], si["name"])
    so("B", "Hạn thanh toán hóa đơn", "2026-12-06", str(si["due_date"]), si["name"])
    ar = sum(r["outstanding_amount"] for r in kt.danh_sach("Sales Invoice", loc=[["customer", "=", "Đại lý E"], ["docstatus", "=", 1]],
                                                          truong=["outstanding_amount"]))
    so("B", "Dư nợ Đại lý E sau hóa đơn (tổng outstanding các hóa đơn)", 92163456, ar, si["name"])

    # Thử vượt hạn mức (Giả định, không có trong kịch bản)
    q2 = bao_gia(kd, "B_bao_gia_thu", "Đại lý E", 24, "2026-11-06")
    if q2["workflow_state"] == "CKKLT Nháp":
        workflow(kd, "Quotation", q2["name"], "CKKLT Gửi khách")
    don2 = don_tu_bao_gia(kd, "B_don_thu", q2["name"], {**thay, "transaction_date": "2026-11-06", "po_no": "E-1106-THU"})
    d2 = kd.lay("Sales Order", don2)
    if d2["docstatus"] == 0:
        try:
            kd.xac_nhan("Sales Order", don2)
            ket = "Qua"
        except LoiERP as e:
            ket = "Bị chặn"
            ghi_chu.append(f"B thử: thông báo chặn của máy (kinhdoanh@): {str(e)[:350]}")
        so("B", "Thử: đơn #2 — kinhdoanh@ Submit", "Bị chặn", ket, don2)
        try:
            gd.xac_nhan("Sales Order", don2)
            ket = "Qua"
        except LoiERP as e:
            ket = "Bị chặn"
            ghi_chu.append(f"B thử: giamdoc@ vẫn bị chặn: {str(e)[:350]}")
        so("B", "Thử: đơn #2 — giamdoc@ Submit", "Qua", ket, don2)
    d2 = gd.lay("Sales Order", don2)
    if d2["docstatus"] == 1 and "B_don_thu_huy" not in tt:
        adm.goi_ham("frappe.client.cancel", {"doctype": "Sales Order", "name": don2})
        tt["B_don_thu_huy"] = True
        luu()
        print(f"    (đã hủy đơn thử {don2} bằng Administrator để dư nợ trở lại sạch)")


# ---------------------------------------------------------------- Kịch bản C
def kich_ban_c(kd, gd, kt, adm):
    tieu_de("KỊCH BẢN C — Đơn 1 Trường THPT B, cọc rồi 70% sau nghiệm thu")
    q = bao_gia(kd, "C_bao_gia", "Trường THPT B", 100, "2026-11-03")
    ten = q["name"]
    if q["workflow_state"] == "CKKLT Nháp":
        workflow(kd, "Quotation", ten, "CKKLT Gửi khách")
    don = don_tu_bao_gia(kd, "C_don", ten, {
        "transaction_date": "2026-11-05", "delivery_date": "2026-11-12", "po_no": "HĐ-26/118/THPT-B", "po_date": "2026-11-05",
        "payment_terms_template": MAU_COC, "ckklt_phat_tre_pct_ngay": 0.1, "ckklt_phat_tre_tran_pct": 5})
    if kd.lay("Sales Order", don)["docstatus"] == 0:
        kd.xac_nhan("Sales Order", don)
    d = kd.lay("Sales Order", don)
    so("C", "Tiền hàng", 200700000, d["net_total"], don)
    so("C", "Tổng đơn (VAT 10%)", 220770000, d["grand_total"], don)
    so("C", "Cọc 30% (lịch thanh toán dòng 1)", 66231000, d["payment_schedule"][0]["payment_amount"], don)
    so("C", "Hồ sơ lãi đơn (Project) tự mở (khách nhóm Dự án)", "có", "có" if d.get("project") else "không", d.get("project") or don)
    if "C_coc" not in tt:
        tt["C_coc"] = phieu_thu(kt, "Sales Order", don, 66231000, "2026-11-05", "THPT B cọc HĐ-26/118")
        luu()
    d = kt.lay("Sales Order", don)
    so("C", "advance_paid sau cọc", 66231000, d["advance_paid"], tt["C_coc"])

    dn1 = phieu_giao(kd, kt, adm, "C_giao1", don, 72, "2026-11-11")
    dn2 = phieu_giao(kd, kt, adm, "C_giao2", don, 28, "2026-11-12")
    so("C", "Hai phiếu giao: tổng số tủ", 100, sum(r["qty"] for x in (dn1, dn2) for r in x["items"]), f"{dn1['name']}, {dn2['name']}")
    so("C", "Phiếu giao 1 sau 'Ghi xuất kho'", "CKKLT Đã ghi xuất", dn1["workflow_state"], dn1["name"])
    so("C", "Phiếu giao 2 sau 'Ghi xuất kho'", "CKKLT Đã ghi xuất", dn2["workflow_state"], dn2["name"])

    si = hoa_don_tu(kt, "C_hoa_don", "erpnext.selling.doctype.sales_order.sales_order.make_sales_invoice", don, "2026-11-13")
    so("C", "Hóa đơn 13/11: tổng", 220770000, si["grand_total"], si["name"])
    so("C", "Cọc tự trừ: tổng hóa đơn − tiền ứng tự điền (còn nợ lúc lập)", 154539000, si["grand_total"] - si["total_advance"], si["name"])
    ghi_chu.append("C: hạn thanh toán 70% trên hóa đơn: " + ", ".join(f"{p['due_date']} ({p['payment_amount']:,.0f})" for p in si["payment_schedule"]))
    if "C_70" not in tt:
        tt["C_70"] = phieu_thu(kt, "Sales Invoice", si["name"], 154539000, "2026-12-03", "THPT B thanh toán 70%")
        luu()
    si = kt.lay("Sales Invoice", si["name"])
    so("C", "Sau thanh toán 03/12: còn nợ", 0, si["outstanding_amount"], tt["C_70"])
    so("C", "Trạng thái hóa đơn", "Paid", si["status"], si["name"])


def kiem_them(kd, adm):
    tieu_de("D. Kiểm thêm: Đ7 chỉ đơn dự án/gấp, quyền và thông báo bảo hành (C11)")
    so("D", "Đơn Đại lý E (kênh đại lý, không gấp) không mở Project", "không", "có" if adm.lay("Sales Order", tt["B_don"]).get("project") else "không", tt["B_don"])
    if "D_bao_hanh" not in tt:
        tt["D_bao_hanh"] = kd.tao("Warranty Claim", {
            "doctype": "Warranty Claim", "customer": "Trường THPT B", "item_code": MA, "complaint_date": "2026-11-26",
            "complaint": "2 khóa kẹt, 1 bản lề lệch (thử quyền K1.C11)", "company": CTY, "ckklt_hoa_don": tt["C_hoa_don"],
            "status": "Open"}, khoa="-")
        luu()
    w = kd.lay("Warranty Claim", tt["D_bao_hanh"])
    so("D", "kinhdoanh@ tạo được Warranty Claim; ngày hóa đơn tự lấy", "2026-11-13", str(w["ckklt_ngay_hoa_don"]), w["name"])
    for _ in range(10):  # thông báo chạy nền, chờ tối đa ~20 giây
        thong_bao = adm.danh_sach("Notification Log", loc=[["document_name", "=", w["name"]], ["for_user", "=", "quandoc@ckklt.local"]],
                                  truong=["name"])
        if thong_bao:
            break
        time.sleep(2)
    so("D", "Quản đốc nhận thông báo yêu cầu bảo hành mới", "có", "có" if thong_bao else "không", w["name"])


def main():
    adm = ERPNext()
    kd, gd, kt = phien("kinhdoanh"), phien("giamdoc"), phien("ketoan")
    ton_kho(adm)
    kich_ban_a(kd, gd, kt)
    kich_ban_b(kd, gd, kt, adm)
    kich_ban_c(kd, gd, kt, adm)
    kiem_them(kd, adm)
    KQ_FILE.write_text(json.dumps({"ket_qua": ket_qua, "ghi_chu": ghi_chu}, ensure_ascii=False, indent=1), encoding="utf-8")
    lech = [r for r in ket_qua if not r["khop"]]
    print(f"\n=== TỔNG KẾT: {len(ket_qua) - len(lech)}/{len(ket_qua)} khớp ===")
    for r in lech:
        print(f"  LỆCH {r['kb']} · {r['muc']}: mong đợi {r['mong_doi']} | máy {r['may_ra']} ({r['chung_tu']})")
    for g in ghi_chu:
        print("  ghi chú:", g)


if __name__ == "__main__":
    main()

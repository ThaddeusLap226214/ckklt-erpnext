"""K4 — cấu hình / dữ liệu KHÔNG vào fixtures: dựng lại được từ site sạch (chạy lại an toàn).

Làm: Buying Settings (po_required, pr_required) · Stock Settings (nhận vượt 1%) · Accounts Settings (trùng số hóa đơn NCC, lập hóa đơn
vượt đơn 1%) · mẫu thanh toán "Nợ 11 ngày" · NCC Thép tấm A, NCC Phụ kiện B (qua Workflow duyệt NCC) · cờ NCC xe thuê (không cần đơn mua) ·
mẫu thuế mua "CKKLT VAT 10% mua" mặc định · giá mua có hiệu lực từ 01/10/2026 · vai trò mua hàng cho user mẫu.
Chạy sau k4_cau_hinh.py:
    python -X utf8 scripts/1_ERPNext/trien_khai/k4_du_lieu.py
"""

import _moi_truong

_moi_truong.nap_env()

from du_lieu_xuong import CONG_TY  # noqa: E402
from erp_client import ERPNext  # noqa: E402

CTY = CONG_TY["ten"]
VT = CONG_TY["viet_tat"]
MAU_NO_11 = "Nợ 11 ngày"
MAU_NO_30 = "Nợ 30 ngày"
NCC_THEP = "NCC Thép tấm A"
NCC_PHU_KIEN = "NCC Phụ kiện B"
NCC_XE = "Hãng xe thuê (mẫu)"
THUE_MUA = f"CKKLT VAT 10% mua - {VT}"

# vai trò thêm / bỏ theo thiết kế K4 mục 3 và K3 mục 3 ("không tạo vai trò mới, thêm cho người thật")
VAI_TRO = {
    "ketoan": {"them": ["Purchase User"], "bo": []},
    "giamdoc": {"them": ["Purchase Manager", "Stock Manager"], "bo": []},
    "kho": {"them": ["Item Manager", "Delivery User"], "bo": ["Stock Manager", "Purchase User"]},
}


def cai_dat(erp):
    erp.cap_nhat("Buying Settings", "Buying Settings", {"po_required": "Yes", "pr_required": "Yes"})
    erp.cap_nhat("Stock Settings", "Stock Settings", {"over_delivery_receipt_allowance": 1})
    erp.cap_nhat("Accounts Settings", "Accounts Settings", {"check_supplier_invoice_uniqueness": 1, "over_billing_allowance": 1})


def mau_thanh_toan(erp):
    erp.tao("Payment Term", {"doctype": "Payment Term", "payment_term_name": "Nợ 11 ngày (toàn bộ)", "invoice_portion": 100,
                             "due_date_based_on": "Day(s) after invoice date", "credit_days": 11}, khoa="Nợ 11 ngày (toàn bộ)")
    erp.tao("Payment Terms Template", {
        "doctype": "Payment Terms Template", "template_name": MAU_NO_11,
        "terms": [{"payment_term": "Nợ 11 ngày (toàn bộ)", "description": "Nợ 11 ngày (toàn bộ)", "invoice_portion": 100,
                   "due_date_based_on": "Day(s) after invoice date", "credit_days": 11}]}, khoa=MAU_NO_11)


def duyet_qua_workflow(erp, ten):
    """NCC mới tạo xong ở trạng thái nháp (chưa duyệt); đi hai bước Workflow tới 'đã duyệt' (Administrator thay giám đốc)."""
    for hanh_dong in ("CKKLT Gửi giám đốc duyệt NCC", "CKKLT Duyệt NCC mới"):
        doc = erp.lay("Supplier", ten)
        erp.goi_ham("frappe.model.workflow.apply_workflow", {"doc": doc, "action": hanh_dong})


def nha_cung_cap(erp):
    for ten, mau in [(NCC_THEP, MAU_NO_11), (NCC_PHU_KIEN, MAU_NO_30)]:
        if not erp.co_ton_tai("Supplier", ten):
            erp.tao("Supplier", {"doctype": "Supplier", "supplier_name": ten, "supplier_group": "Raw Material",
                                 "supplier_type": "Company", "payment_terms": mau}, khoa=ten)
            duyet_qua_workflow(erp, ten)
        d = erp.lay("Supplier", ten)
        print(f"    {ten}: disabled={d['disabled']}, trạng thái={d.get('workflow_state')}, mẫu thanh toán={d['payment_terms']}")
    xe = erp.lay("Supplier", NCC_XE)
    if not xe.get("allow_purchase_invoice_creation_without_purchase_order"):
        erp.cap_nhat("Supplier", NCC_XE, {"allow_purchase_invoice_creation_without_purchase_order": 1})
        if erp.lay("Supplier", NCC_XE).get("workflow_state") != "CKKLT NCC đã duyệt":
            duyet_qua_workflow(erp, NCC_XE)


def mau_thue_mua(erp):
    erp.tao("Purchase Taxes and Charges Template", {
        "doctype": "Purchase Taxes and Charges Template", "title": "CKKLT VAT 10% mua", "company": CTY, "is_default": 1,
        "taxes": [{"category": "Total", "add_deduct_tax": "Add", "charge_type": "On Net Total", "account_head": f"VAT - {VT}",
                   "description": "VAT 10%", "rate": 10, "cost_center": f"Main - {VT}"}]}, khoa=THUE_MUA)
    for t in erp.danh_sach("Purchase Taxes and Charges Template", truong=["name", "is_default"]):
        mong = 1 if t["name"] == THUE_MUA else 0
        if t["is_default"] != mong:
            erp.cap_nhat("Purchase Taxes and Charges Template", t["name"], {"is_default": mong})


def gia_mua_co_hieu_luc(erp):
    """Giá mua nạp 04/12 có hiệu lực từ 04/12; chứng từ tháng 11 lập lùi ngày nên không thấy giá. Lùi về 01/10/2026 (cùng giá)."""
    for r in erp.danh_sach("Item Price", loc=[["price_list", "=", "Standard Buying"], ["valid_from", ">", "2026-10-01"]],
                           truong=["name"], gioi_han=500):
        erp.cap_nhat("Item Price", r["name"], {"valid_from": "2026-10-01"})


def vai_tro_user(erp):
    for u, thay in VAI_TRO.items():
        ten = f"{u}@ckklt.local"
        co = [r["role"] for r in erp.lay("User", ten)["roles"]]
        moi = [r for r in co if r not in thay["bo"]] + [r for r in thay["them"] if r not in co]
        if moi != co:
            erp.cap_nhat("User", ten, {"roles": [{"role": r} for r in moi]})
        else:
            print(f"[API] User {ten} đã đủ vai trò")


def main():
    erp = ERPNext()
    cai_dat(erp)
    mau_thanh_toan(erp)
    nha_cung_cap(erp)
    mau_thue_mua(erp)
    gia_mua_co_hieu_luc(erp)
    vai_tro_user(erp)


if __name__ == "__main__":
    main()

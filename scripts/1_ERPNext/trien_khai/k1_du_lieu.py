"""K1 — cấu hình / dữ liệu KHÔNG vào fixtures: dựng lại được từ site sạch (chạy lại an toàn).

Làm: Accounts Settings (người duyệt vượt hạn mức) · Stock Settings (giữ hàng) · Payment Terms Template (2 mẫu) ·
Pricing Rule lẻ chỉ áp từ 5 tủ (M3) · mẫu thuế mặc định · khách Đại lý E (hạn mức 100 triệu) và Trường THPT B ·
dư nợ đầu Đại lý E (hóa đơn 00001540, dữ liệu nền kịch bản B).
    python -X utf8 scripts/1_ERPNext/trien_khai/k1_du_lieu.py
"""

import _moi_truong

_moi_truong.nap_env()

from du_lieu_xuong import CONG_TY  # noqa: E402
from erp_client import ERPNext  # noqa: E402

CTY = CONG_TY["ten"]
VT = CONG_TY["viet_tat"]
MAU_NO_30 = "Nợ 30 ngày"
MAU_COC = "Cọc 30% – 70% sau nghiệm thu"
HAN_MUC_DAI_LY_E = 100_000_000
SO_HD_NEN = "00001540"


def cai_dat(erp):
    # Máy chỉ cho người có vai trò này Submit đơn vượt hạn mức; để trống thì không ai được, kể cả giám đốc
    erp.cap_nhat("Accounts Settings", "Accounts Settings", {"credit_controller": "Sales Master Manager"})
    erp.cap_nhat("Stock Settings", "Stock Settings", {
        "enable_stock_reservation": 1, "auto_reserve_stock": 1, "allow_partial_reservation": 1})


def mau_thanh_toan(erp):
    for ten, ty_le, ngay in [("Cọc 30% khi ký", 30, 0), ("70% sau nghiệm thu", 70, 30), ("Nợ 30 ngày (toàn bộ)", 100, 30)]:
        erp.tao("Payment Term", {"doctype": "Payment Term", "payment_term_name": ten, "invoice_portion": ty_le,
                                 "due_date_based_on": "Day(s) after invoice date", "credit_days": ngay}, khoa=ten)

    def dong(ten, ty_le, ngay):
        return {"payment_term": ten, "description": ten, "invoice_portion": ty_le,
                "due_date_based_on": "Day(s) after invoice date", "credit_days": ngay}
    erp.tao("Payment Terms Template", {"doctype": "Payment Terms Template", "template_name": MAU_NO_30,
                                       "terms": [dong("Nợ 30 ngày (toàn bộ)", 100, 30)]}, khoa=MAU_NO_30)
    erp.tao("Payment Terms Template", {"doctype": "Payment Terms Template", "template_name": MAU_COC,
                                       "terms": [dong("Cọc 30% khi ký", 30, 0), dong("70% sau nghiệm thu", 70, 30)]},
            khoa=MAU_COC)


def gia_le_tu_5_tu(erp):
    for r in erp.danh_sach("Pricing Rule", loc=[["title", "=", "CKKLT Giảm kênh Khách lẻ 4%"]], truong=["name", "min_qty"]):
        if r["min_qty"] != 5:
            erp.cap_nhat("Pricing Rule", r["name"], {"min_qty": 5})
        else:
            print(f"[API] Pricing Rule {r['name']} đã min_qty = 5")


def gia_co_hieu_luc_tu_thang_10(erp):
    """Bảng giá và Pricing Rule nạp 04/12 có hiệu lực từ 04/12; kịch bản tháng 11 lập chứng từ lùi ngày nên không thấy giá.
    Lùi ngày hiệu lực về 01/10/2026 (cùng giá trị, chỉ đổi ngày bắt đầu)."""
    moc = "2026-10-01"
    for dt in ("Item Price", "Pricing Rule"):
        loc = [["valid_from", ">", moc]] + ([["price_list", "=", "Niêm yết"]] if dt == "Item Price" else [])
        for r in erp.danh_sach(dt, loc=loc, truong=["name"], gioi_han=500):
            erp.cap_nhat(dt, r["name"], {"valid_from": moc})


def mau_thue_mac_dinh(erp):
    for t in erp.danh_sach("Sales Taxes and Charges Template", truong=["name", "is_default"]):
        mong = 1 if t["name"] == f"CKKLT VAT 10% - {VT}" else 0
        if t["is_default"] != mong:
            erp.cap_nhat("Sales Taxes and Charges Template", t["name"], {"is_default": mong})


def khach_hang(erp):
    erp.tao("Customer", {
        "doctype": "Customer", "customer_name": "Đại lý E", "customer_type": "Company", "customer_group": "Đại lý",
        "territory": "All Territories", "payment_terms": MAU_NO_30,
        "credit_limits": [{"company": CTY, "credit_limit": HAN_MUC_DAI_LY_E}]}, khoa="Đại lý E")
    erp.tao("Customer", {
        "doctype": "Customer", "customer_name": "Trường THPT B", "customer_type": "Company", "customer_group": "Dự án",
        "territory": "All Territories", "payment_terms": MAU_COC}, khoa="Trường THPT B")


def du_no_dau_dai_ly_e(erp):
    """24 tủ 4N x 1.617.840 = 38.828.160 + VAT 3.882.816 = 42.710.976 (BoChungTu: hóa đơn 00001540). Không xuất kho."""
    if erp.danh_sach("Sales Invoice", loc=[["customer", "=", "Đại lý E"], ["ckklt_so_hoa_don_misa", "=", SO_HD_NEN], ["docstatus", "=", 1]],
                     truong=["name"]):
        print(f"[API] Hóa đơn nền {SO_HD_NEN} của Đại lý E đã có, bỏ qua")
        return
    thue = erp.lay("Sales Taxes and Charges Template", f"CKKLT VAT 10% - {VT}")["taxes"]
    ten = erp.tao("Sales Invoice", {
        "doctype": "Sales Invoice", "customer": "Đại lý E", "company": CTY, "posting_date": "2026-10-22",
        "set_posting_time": 1, "due_date": "2026-11-21", "update_stock": 0, "currency": "VND",
        "ckklt_so_hoa_don_misa": SO_HD_NEN, "ckklt_ngay_hoa_don_misa": "2026-10-22",
        "remarks": "Dữ liệu nền kịch bản B: dư nợ đầu Đại lý E (hóa đơn 00001540)",
        "items": [{"item_code": "LOCKER-4N", "qty": 24, "rate": 1617840, "ignore_pricing_rule": 1}],
        "ignore_pricing_rule": 1,
        "taxes_and_charges": f"CKKLT VAT 10% - {VT}",
        "taxes": [{k: t[k] for k in ("charge_type", "account_head", "description", "rate")} for t in thue]}, khoa="-")
    erp.xac_nhan("Sales Invoice", ten)
    so = erp.lay("Sales Invoice", ten)
    print(f"    {ten}: tổng {so['grand_total']:,.0f}, còn nợ {so['outstanding_amount']:,.0f}")


def main():
    erp = ERPNext()
    cai_dat(erp)
    mau_thanh_toan(erp)
    gia_le_tu_5_tu(erp)
    gia_co_hieu_luc_tu_thang_10(erp)
    mau_thue_mac_dinh(erp)
    khach_hang(erp)
    du_no_dau_dai_ly_e(erp)


if __name__ == "__main__":
    main()

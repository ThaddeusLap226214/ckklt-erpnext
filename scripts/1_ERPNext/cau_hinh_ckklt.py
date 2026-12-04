"""Cấu hình ERPNext cho luồng MVP "đơn gấp 100 tủ 6N" qua REST API (chạy lại được, bỏ qua cái đã có).

Làm: Custom Field (Item, Quotation, Sales Invoice) · vai trò CKKLT · nhóm khách + Pricing Rule giảm theo kênh ·
mẫu thuế VAT · mặt hàng dịch vụ (phụ phí, xe thuê, cước) · Workflow duyệt báo giá đơn gấp · user mẫu ·
báo cáo K9 (xuất Excel cho MISA).
Mọi bản ghi có module "CKKLT" hoặc tên bắt đầu "CKKLT" để `export-fixtures --app ckklt` đưa vào git.

    $env:ERP_PASSWORD = "<ADMIN_PASSWORD trong dev/.env>"
    $env:CKKLT_USER_PASSWORD = "<USER_MAU_PASSWORD trong dev/.env>"
    python -X utf8 scripts/1_ERPNext/cau_hinh_ckklt.py
"""

import os

from du_lieu_xuong import CONG_TY
from erp_client import ERPNext

MODULE = "CKKLT"

# (doctype, fieldname, dữ liệu) — insert_after nối tiếp nhau
TRUONG_ITEM = [
    {"fieldname": "ckklt_sec_gia_thanh", "fieldtype": "Section Break", "label": "Giá thành CKKLT (K7)",
     "insert_after": "standard_rate", "collapsible": 1},
    {"fieldname": "ckklt_gia_thanh_san_xuat", "fieldtype": "Currency", "label": "Giá thành sản xuất (= BOM mặc định)",
     "insert_after": "ckklt_sec_gia_thanh", "read_only": 1,
     "description": "Tự lấy từ BOM mặc định: vật tư + chi phí giờ trạm. Đây là giá trị tủ trong kho."},
    {"fieldname": "ckklt_phu_phi_ngoai_sx", "fieldtype": "Currency", "label": "Phụ phí ngoài sản xuất / tủ",
     "insert_after": "ckklt_gia_thanh_san_xuat",
     "description": "Văn phòng, bán hàng, quản lý chia theo năng lực 1.300 tủ/tháng (Giả định D5). Không vào giá tồn kho."},
    {"fieldname": "ckklt_col_gia_thanh", "fieldtype": "Column Break", "insert_after": "ckklt_phu_phi_ngoai_sx"},
    {"fieldname": "ckklt_phu_phi_cong_suat", "fieldtype": "Currency", "label": "Phụ phí công suất chưa dùng / tủ",
     "insert_after": "ckklt_col_gia_thanh",
     "description": "Chi phí xưởng cố định không chia hết vào tủ vì chia theo giờ chạy bình thường (K7 H1 mục 5). Không vào giá tồn kho."},
    {"fieldname": "ckklt_gia_thanh_day_du", "fieldtype": "Currency", "label": "Giá thành đầy đủ (dùng báo giá, lãi)",
     "insert_after": "ckklt_phu_phi_cong_suat", "read_only": 1, "bold": 1,
     "description": "= sản xuất + hai phụ phí. Khớp bảng giá thành của giám đốc (K7 mục 2 C2)."},
]

TRUONG_QUOTATION = [
    {"fieldname": "ckklt_sec_don_gap", "fieldtype": "Section Break", "label": "Đơn lớn/gấp CKKLT (K1, K7)",
     "insert_after": "items", "collapsible": 0},
    {"fieldname": "ckklt_don_gap", "fieldtype": "Check", "label": "Đơn lớn/gấp", "insert_after": "ckklt_sec_don_gap",
     "description": "Hạn giao dưới 3 tuần và vượt phần năng lực còn trống. Tick thì phải giám đốc duyệt."},
    {"fieldname": "ckklt_ngay_giao_hua", "fieldtype": "Date", "label": "Ngày giao hứa", "insert_after": "ckklt_don_gap",
     "depends_on": "ckklt_don_gap", "mandatory_depends_on": "ckklt_don_gap"},
    {"fieldname": "ckklt_cp_tang_ca", "fieldtype": "Currency", "label": "Tăng ca dự kiến", "insert_after": "ckklt_ngay_giao_hua",
     "depends_on": "ckklt_don_gap"},
    {"fieldname": "ckklt_cp_xe_thue", "fieldtype": "Currency", "label": "Xe thuê dự kiến", "insert_after": "ckklt_cp_tang_ca",
     "depends_on": "ckklt_don_gap"},
    {"fieldname": "ckklt_cp_cuoc_thep", "fieldtype": "Currency", "label": "Cước lô thép nhỏ dự kiến",
     "insert_after": "ckklt_cp_xe_thue", "depends_on": "ckklt_don_gap"},
    {"fieldname": "ckklt_col_lai", "fieldtype": "Column Break", "insert_after": "ckklt_cp_cuoc_thep"},
    {"fieldname": "ckklt_gia_von_day_du", "fieldtype": "Currency", "label": "Giá thành đầy đủ x SL", "read_only": 1,
     "insert_after": "ckklt_col_lai", "depends_on": "ckklt_don_gap"},
    {"fieldname": "ckklt_lai_theo_bang", "fieldtype": "Currency", "label": "Lãi theo bảng (giá kênh - giá thành)",
     "read_only": 1, "insert_after": "ckklt_gia_von_day_du", "depends_on": "ckklt_don_gap"},
    {"fieldname": "ckklt_lai_khong_phu_phi", "fieldtype": "Currency", "label": "Lãi không phụ phí (đã trừ tăng ca, xe, cước)",
     "read_only": 1, "insert_after": "ckklt_lai_theo_bang", "depends_on": "ckklt_don_gap"},
    {"fieldname": "ckklt_hoa_von_pct", "fieldtype": "Percent", "label": "Phụ phí hòa vốn (%)", "read_only": 1,
     "insert_after": "ckklt_lai_khong_phu_phi", "depends_on": "ckklt_don_gap", "bold": 1},
    {"fieldname": "ckklt_phu_phi_pct", "fieldtype": "Percent", "label": "Phụ phí chọn (%) — giám đốc nhập",
     "insert_after": "ckklt_hoa_von_pct", "depends_on": "ckklt_don_gap",
     "description": "Cộng vào báo giá bằng dòng 'Phụ phí đơn gấp'. Không thấp hơn hòa vốn (trừ khi ghi lý do)."},
    {"fieldname": "ckklt_ly_do_duoi_hoa_von", "fieldtype": "Small Text", "label": "Lý do duyệt dưới hòa vốn",
     "insert_after": "ckklt_phu_phi_pct", "depends_on": "ckklt_don_gap"},
    {"fieldname": "ckklt_lai_du_kien", "fieldtype": "Currency", "label": "Lãi dự kiến cuối (đã có phụ phí)", "read_only": 1,
     "insert_after": "ckklt_ly_do_duoi_hoa_von", "depends_on": "ckklt_don_gap", "bold": 1},
]

TRUONG_SALES_INVOICE = [
    {"fieldname": "ckklt_so_hoa_don_misa", "fieldtype": "Data", "label": "Số hóa đơn MISA", "insert_after": "due_date",
     "allow_on_submit": 1, "description": "Kế toán chép số hóa đơn điện tử phát hành ở MISA (H4)."},
    {"fieldname": "ckklt_ngay_hoa_don_misa", "fieldtype": "Date", "label": "Ngày hóa đơn MISA",
     "insert_after": "ckklt_so_hoa_don_misa", "allow_on_submit": 1},
]

# Giảm theo kênh: G3 trong NguonThamKhao.md (lẻ ~4%, đại lý 16%, dự án 10%) — Giả định
GIAM_THEO_KENH = [("Khách lẻ", 4), ("Đại lý", 16), ("Dự án", 10)]


def tao_truong(erp, doctype, ds):
    for t in ds:
        d = {"doctype": "Custom Field", "dt": doctype, "module": MODULE, **t}
        erp.tao("Custom Field", d, khoa=f"{doctype}-{t['fieldname']}")


def tao_vai_tro(erp):
    erp.tao("Role", {"doctype": "Role", "role_name": "CKKLT Kế toán giá thành", "desk_access": 1},
            khoa="CKKLT Kế toán giá thành")


def tao_gia_theo_kenh(erp, viet_tat):
    for nhom, _ in GIAM_THEO_KENH:
        erp.cap_nhat("Customer Group", nhom, {"default_price_list": "Niêm yết"})
    for nhom, phan_tram in GIAM_THEO_KENH:
        tieu_de = f"CKKLT Giảm kênh {nhom} {phan_tram}%"
        if erp.danh_sach("Pricing Rule", loc=[["title", "=", tieu_de]], truong=["name"]):
            print(f"[API] Pricing Rule '{tieu_de}' đã có, bỏ qua")
            continue
        erp.tao("Pricing Rule", {
            "doctype": "Pricing Rule", "title": tieu_de, "apply_on": "Item Group",
            "item_groups": [{"item_group": "Thành phẩm"}], "selling": 1, "company": CONG_TY["ten"],
            "applicable_for": "Customer Group", "customer_group": nhom,
            "price_or_product_discount": "Price", "rate_or_discount": "Discount Percentage",
            "discount_percentage": phan_tram, "priority": 1, "currency": "VND",
        }, khoa="-")


def tao_thue_va_dich_vu(erp, viet_tat):
    # Thuế suất 10% là Giả định phổ thông (chưa kiểm mức giảm thuế đang áp dụng ở thời điểm chạy thật)
    ten = f"CKKLT VAT 10% - {viet_tat}"
    erp.tao("Sales Taxes and Charges Template", {
        "doctype": "Sales Taxes and Charges Template", "title": "CKKLT VAT 10%", "company": CONG_TY["ten"],
        "is_default": 1,
        "taxes": [{"charge_type": "On Net Total", "account_head": f"VAT - {viet_tat}", "description": "VAT 10%",
                   "rate": 10}],
    }, khoa=ten)
    for ma, ten_hang, mo_ta in [
        ("PHU-PHI-DON-GAP", "Phụ phí đơn gấp", "Phụ phí đơn lớn/gấp do giám đốc chọn (K7 C4)"),
        ("DV-XE-THUE", "Xe thuê vận chuyển", "Dịch vụ xe thuê, mua có gắn dự án của đơn"),
        ("DV-CUOC-THEP", "Cước lô thép nhỏ", "Cước vận chuyển lô thép nhỏ, mua có gắn dự án của đơn"),
    ]:
        erp.tao("Item", {
            "doctype": "Item", "item_code": ma, "item_name": ten_hang, "item_group": "Services", "stock_uom": "Cái",
            "is_stock_item": 0, "is_sales_item": 1 if ma.startswith("PHU") else 0,
            "is_purchase_item": 0 if ma.startswith("PHU") else 1, "description": mo_ta,
        })
    erp.tao("Supplier", {"doctype": "Supplier", "supplier_name": "Hãng xe thuê (mẫu)", "supplier_group": "All Supplier Groups"},
            khoa="Hãng xe thuê (mẫu)")
    erp.tao("Activity Type", {"doctype": "Activity Type", "activity_type": "Tăng ca xưởng", "costing_rate": 100000,
                              "billing_rate": 0}, khoa="Tăng ca xưởng")


def tao_workflow(erp):
    ten_wf = "CKKLT Duyệt báo giá đơn gấp"
    for s, kieu in [("CKKLT Nháp", "Warning"), ("CKKLT Chờ GĐ duyệt", "Primary"), ("CKKLT Đã duyệt", "Success")]:
        erp.tao("Workflow State", {"doctype": "Workflow State", "workflow_state_name": s, "style": kieu}, khoa=s)
    for a in ["CKKLT Gửi giám đốc duyệt", "CKKLT Duyệt (đơn thường)", "CKKLT Giám đốc duyệt", "CKKLT Trả lại kinh doanh"]:
        erp.tao("Workflow Action Master", {"doctype": "Workflow Action Master", "workflow_action_name": a}, khoa=a)
    erp.tao("Workflow", {
        "doctype": "Workflow", "workflow_name": ten_wf, "document_type": "Quotation", "is_active": 1,
        "workflow_state_field": "workflow_state", "send_email_alert": 0,
        "states": [
            {"state": "CKKLT Nháp", "doc_status": "0", "allow_edit": "Sales User"},
            {"state": "CKKLT Chờ GĐ duyệt", "doc_status": "0", "allow_edit": "Sales Manager"},
            {"state": "CKKLT Đã duyệt", "doc_status": "1", "allow_edit": "Sales Manager"},
        ],
        "transitions": [
            {"state": "CKKLT Nháp", "action": "CKKLT Gửi giám đốc duyệt", "next_state": "CKKLT Chờ GĐ duyệt",
             "allowed": "Sales User", "allow_self_approval": 1, "condition": "doc.ckklt_don_gap == 1"},
            {"state": "CKKLT Nháp", "action": "CKKLT Duyệt (đơn thường)", "next_state": "CKKLT Đã duyệt",
             "allowed": "Sales User", "allow_self_approval": 1, "condition": "not doc.ckklt_don_gap"},
            {"state": "CKKLT Chờ GĐ duyệt", "action": "CKKLT Giám đốc duyệt", "next_state": "CKKLT Đã duyệt",
             "allowed": "Sales Manager", "allow_self_approval": 1},
            {"state": "CKKLT Chờ GĐ duyệt", "action": "CKKLT Trả lại kinh doanh", "next_state": "CKKLT Nháp",
             "allowed": "Sales Manager", "allow_self_approval": 1},
        ],
    }, khoa=ten_wf)


USER_MAU = [
    # email, tên, vai trò
    ("kinhdoanh@ckklt.local", "Kinh doanh (mẫu)", ["Sales User", "Stock User"]),
    ("giamdoc@ckklt.local", "Giám đốc (mẫu)", ["Sales Manager", "Sales Master Manager", "Projects Manager",
                                               "Accounts User", "Stock User", "Manufacturing User", "Report Manager"]),
    ("ketoan@ckklt.local", "Kế toán (mẫu)", ["Accounts Manager", "Accounts User", "Projects User", "Sales User",
                                             "CKKLT Kế toán giá thành", "Report Manager"]),
    ("kho@ckklt.local", "Thủ kho (mẫu)", ["Stock Manager", "Stock User", "Purchase User"]),
    ("quandoc@ckklt.local", "Quản đốc (mẫu)", ["Manufacturing Manager", "Manufacturing User", "Stock User"]),
]


def tao_user(erp):
    mat_khau = os.environ.get("CKKLT_USER_PASSWORD")
    if not mat_khau:
        raise SystemExit("Thiếu biến môi trường CKKLT_USER_PASSWORD (USER_MAU_PASSWORD trong dev/.env)")
    for email, ten, vai_tro in USER_MAU:
        if erp.co_ton_tai("User", email):
            print(f"[API] User '{email}' đã có, bỏ qua")
            continue
        erp.tao("User", {
            "doctype": "User", "email": email, "first_name": ten, "send_welcome_email": 0, "enabled": 1,
            "user_type": "System User", "new_password": mat_khau,
            "roles": [{"role": r} for r in vai_tro],
        }, khoa=email)


SQL_MISA = """SELECT
  si.posting_date AS `Ngày:Date:95`,
  si.name AS `Hóa đơn bán (nội bộ):Link/Sales Invoice:150`,
  IFNULL(si.ckklt_so_hoa_don_misa, '') AS `Số hóa đơn MISA:Data:120`,
  si.ckklt_ngay_hoa_don_misa AS `Ngày hóa đơn MISA:Date:110`,
  sii.delivery_note AS `Phiếu giao:Link/Delivery Note:150`,
  dn.posting_date AS `Ngày giao:Date:95`,
  si.customer_name AS `Khách hàng:Data:220`,
  IFNULL(si.tax_id, '') AS `Mã số thuế:Data:110`,
  sii.item_code AS `Mã hàng:Link/Item:120`,
  sii.item_name AS `Tên hàng:Data:220`,
  sii.qty AS `SL:Float:70`,
  sii.uom AS `ĐVT:Data:60`,
  sii.rate AS `Đơn giá:Currency:120`,
  sii.net_amount AS `Thành tiền:Currency:130`,
  ROUND(si.total_taxes_and_charges * sii.net_amount / NULLIF(si.net_total, 0)) AS `Thuế GTGT:Currency:120`
FROM `tabSales Invoice` si
JOIN `tabSales Invoice Item` sii ON sii.parent = si.name
LEFT JOIN `tabDelivery Note` dn ON dn.name = sii.delivery_note
WHERE si.docstatus = 1
ORDER BY si.posting_date DESC, si.name, sii.idx"""


def tao_bao_cao_misa(erp):
    erp.tao("Report", {
        "doctype": "Report", "report_name": "CKKLT Xuất Excel cho MISA - Hóa đơn bán", "ref_doctype": "Sales Invoice",
        "report_type": "Query Report", "is_standard": "No", "module": MODULE, "query": SQL_MISA,
        "roles": [{"role": r} for r in ["Accounts User", "Accounts Manager", "CKKLT Kế toán giá thành", "System Manager"]],
    }, khoa="CKKLT Xuất Excel cho MISA - Hóa đơn bán")


def dat_kho_mac_dinh(erp, viet_tat):
    # Lệnh sản xuất bắt buộc có kho dở dang khi Submit; lấy từ Company
    erp.cap_nhat("Company", CONG_TY["ten"], {
        "default_wip_warehouse": f"Kho sản phẩm dở dang - {viet_tat}",
        "default_fg_warehouse": f"Kho thành phẩm - {viet_tat}",
        "default_scrap_warehouse": f"Kho phế phẩm - {viet_tat}"})


def gan_tai_khoan_chi_phi_tram(erp, viet_tat):
    """Mỗi thành phần chi phí giờ trạm cần tài khoản đối ứng khi nhập kho thành phẩm (K7 H1: mỗi khoản một tài khoản).
    Bảng tài khoản chuẩn của ERPNext chưa có tài khoản 627x kiểu Việt Nam nên cả sáu thành phần cùng dùng
    'Expenses Included In Valuation' (chi phí tính vào giá trị hàng tồn kho) — Giả định, kế toán MISA mới là sổ chính thức."""
    for tp in erp.danh_sach("Workstation Operating Component", truong=["name"]):
        ct = erp.lay("Workstation Operating Component", tp["name"])
        if not ct.get("accounts"):
            erp.cap_nhat("Workstation Operating Component", tp["name"], {"accounts": [
                {"company": CONG_TY["ten"], "expense_account": f"Expenses Included In Valuation - {viet_tat}"}]})


SQL_LAI_DON = """SELECT
  t.don AS `Đơn bán:Link/Sales Order:150`,
  t.du_an AS `Dự án:Link/Project:110`,
  t.khach AS `Khách hàng:Data:210`,
  t.doanh_thu AS `Doanh thu (chưa thuế):Currency:140`,
  t.vat_tu AS `Vật tư:Currency:130`,
  t.chuyen_doi AS `Chuyển đổi tại xưởng:Currency:140`,
  t.cp_don AS `Chi phí đơn (xe, cước, tăng ca):Currency:150`,
  t.cp_chung AS `Phụ phí ngoài SX và công suất:Currency:150`,
  t.lai_du_kien AS `Lãi dự kiến (báo giá):Currency:140`,
  t.doanh_thu - t.vat_tu - t.chuyen_doi - t.cp_don - t.cp_chung AS `Lãi thực:Currency:130`,
  t.doanh_thu - t.vat_tu - t.chuyen_doi - t.cp_don - t.cp_chung - t.lai_du_kien AS `Chênh (thực - dự kiến):Currency:150`,
  ROUND((t.doanh_thu - t.vat_tu - t.chuyen_doi - t.cp_don - t.cp_chung) * 100 / NULLIF(t.doanh_thu, 0), 2) AS `Lãi thực (phần trăm):Percent:110`,
  t.lai_gop_erpnext AS `Lãi gộp ERPNext (Project):Currency:150`
FROM (
  SELECT
    p.sales_order AS don,
    p.name AS du_an,
    p.customer AS khach,
    p.total_billed_amount AS doanh_thu,
    p.total_consumed_material_cost - (
      SELECT IFNULL(SUM(lc.base_amount), 0) FROM `tabStock Entry` se
      JOIN `tabLanded Cost Taxes and Charges` lc ON lc.parent = se.name
      WHERE se.docstatus = 1 AND se.project = p.name AND se.purpose = 'Manufacture') AS vat_tu,
    (SELECT IFNULL(SUM(lc.base_amount), 0) FROM `tabStock Entry` se
      JOIN `tabLanded Cost Taxes and Charges` lc ON lc.parent = se.name
      WHERE se.docstatus = 1 AND se.project = p.name AND se.purpose = 'Manufacture') AS chuyen_doi,
    p.total_purchase_cost + p.total_costing_amount AS cp_don,
    (SELECT IFNULL(SUM(sii.qty * (IFNULL(i.ckklt_phu_phi_ngoai_sx, 0) + IFNULL(i.ckklt_phu_phi_cong_suat, 0))), 0)
      FROM `tabSales Invoice` si
      JOIN `tabSales Invoice Item` sii ON sii.parent = si.name
      JOIN `tabItem` i ON i.name = sii.item_code
      WHERE si.docstatus = 1 AND si.project = p.name) AS cp_chung,
    (SELECT q.ckklt_lai_du_kien FROM `tabQuotation` q
      WHERE q.name = (SELECT soi.prevdoc_docname FROM `tabSales Order Item` soi
                      WHERE soi.parent = p.sales_order AND soi.prevdoc_docname IS NOT NULL LIMIT 1)) AS lai_du_kien,
    p.gross_margin AS lai_gop_erpnext
  FROM `tabProject` p
  WHERE p.sales_order IS NOT NULL AND p.sales_order != ''
) t
ORDER BY t.don"""


def tao_bao_cao_lai_don(erp):
    erp.tao("Report", {
        "doctype": "Report", "report_name": "Lãi đơn", "ref_doctype": "Project",
        "report_type": "Query Report", "is_standard": "No", "module": MODULE, "query": SQL_LAI_DON,
        "roles": [{"role": r} for r in ["Accounts User", "Accounts Manager", "Sales Manager", "Projects Manager",
                                        "CKKLT Kế toán giá thành", "System Manager"]],
    }, khoa="Lãi đơn")


def main():
    erp = ERPNext()
    viet_tat = erp.lay("Company", CONG_TY["ten"])["abbr"]
    dat_kho_mac_dinh(erp, viet_tat)
    gan_tai_khoan_chi_phi_tram(erp, viet_tat)
    print("\n=== Custom Field ===")
    tao_truong(erp, "Item", TRUONG_ITEM)
    tao_truong(erp, "Quotation", TRUONG_QUOTATION)
    tao_truong(erp, "Sales Invoice", TRUONG_SALES_INVOICE)
    print("\n=== Vai trò, giá theo kênh, thuế, mặt hàng dịch vụ ===")
    tao_vai_tro(erp)
    tao_gia_theo_kenh(erp, viet_tat)
    tao_thue_va_dich_vu(erp, viet_tat)
    print("\n=== Workflow duyệt báo giá ===")
    tao_workflow(erp)
    print("\n=== User mẫu ===")
    tao_user(erp)
    print("\n=== Báo cáo K9 ===")
    tao_bao_cao_misa(erp)
    tao_bao_cao_lai_don(erp)


if __name__ == "__main__":
    main()

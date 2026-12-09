"""K9 — cấu hình đi vào fixtures (module CKKLT): Custom Field `ckklt_da_xuat_misa` (Stock Entry, Purchase Invoice), Custom DocPerm cho
kế toán (đọc, báo cáo, xuất Excel; Stock Entry thêm ghi + Gửi (Frappe đòi quyền Gửi khi sửa ô cho phép sửa sau Submit) để điền ô đánh dấu), 2 Query Report mới (xuất vật tư tháng, hóa đơn mua)
và bộ lọc kỳ + chống xuất trùng cho Query Report hóa đơn bán đã dựng 04/12.

C3 (Salary Slip) chưa dựng: site chưa cài Frappe HR (K6) nên chưa có DocType Salary Slip.
Chạy lại được (bỏ qua cái đã có). Dữ liệu không vào fixtures nằm ở k9_du_lieu.py.
    python -X utf8 scripts/1_ERPNext/trien_khai/k9_cau_hinh.py
"""

import _moi_truong

_moi_truong.nap_env()

from erp_client import ERPNext  # noqa: E402
from k7_cau_hinh import quyen  # noqa: E402

MODULE = "CKKLT"
VAI_TRO_BC = ["Accounts User", "Accounts Manager", "CKKLT Kế toán giá thành", "System Manager"]
TEN_VT = "CKKLT Xuất vật tư tháng cho MISA"
TEN_MUA = "CKKLT Xuất Excel cho MISA - Hóa đơn mua"
TEN_BAN = "CKKLT Xuất Excel cho MISA - Hóa đơn bán"

TONG_HOP = "Tổng hợp theo vật tư"
CHI_TIET = "Chi tiết theo phiếu"
CHUA_XUAT = "Chỉ phiếu chưa xuất"
GOM_DA_XUAT = "Gồm cả phiếu đã xuất"
CHUA_PH = "Chỉ hóa đơn chưa có số MISA"
GOM_DA_PH = "Gồm cả hóa đơn đã có số MISA"

TRUONG = [
    {"dt": "Stock Entry", "fieldname": "ckklt_da_xuat_misa", "fieldtype": "Date", "label": "Ngày đã xuất sang MISA", "insert_after": "project",
     "allow_on_submit": 1, "no_copy": 1, "read_only_depends_on": "eval:doc.ckklt_da_xuat_misa",
     "description": "Kế toán điền sau khi nhập file Excel vào MISA; báo cáo xuất vật tư tháng bỏ qua phiếu đã có ngày (chống nhập trùng)."},
    {"dt": "Purchase Invoice", "fieldname": "ckklt_da_xuat_misa", "fieldtype": "Date", "label": "Ngày đã xuất sang MISA", "insert_after": "bill_date",
     "allow_on_submit": 1, "no_copy": 1, "read_only_depends_on": "eval:doc.ckklt_da_xuat_misa",
     "description": "Kế toán điền sau khi nhập file Excel vào MISA; báo cáo hóa đơn mua bỏ qua hóa đơn đã có ngày."},
]

LOC_KY = [
    {"fieldname": "tu_ngay", "label": "Từ ngày", "fieldtype": "Date", "mandatory": 1},
    {"fieldname": "den_ngay", "label": "Đến ngày", "fieldtype": "Date", "mandatory": 1},
]

SQL_VAT_TU = f"""SELECT
  IF(%(tong_hop)s = '{TONG_HOP}', %(den_ngay)s, MAX(se.posting_date)) AS `Ngày hạch toán:Date:100`,
  IF(%(tong_hop)s = '{TONG_HOP}', '', MAX(se.name)) AS `Số phiếu kho:Link/Stock Entry:150`,
  IFNULL(MAX(i.ckklt_ma_misa), '') AS `Mã vật tư MISA:Data:130`,
  sed.item_code AS `Mã vật tư:Link/Item:130`,
  MAX(sed.item_name) AS `Tên vật tư:Data:230`,
  sed.uom AS `ĐVT:Data:60`,
  SUM(sed.qty) AS `Số lượng:Float:90`,
  ROUND(SUM(sed.basic_amount) / NULLIF(SUM(sed.qty), 0), 2) AS `Đơn giá:Currency:110`,
  SUM(sed.amount) AS `Thành tiền:Currency:130`,
  IF(%(tong_hop)s = '{TONG_HOP}', '', IFNULL(MAX(se.project), '')) AS `Mã đơn (dự án):Link/Project:110`,
  IF(%(tong_hop)s = '{TONG_HOP}', '', MAX(se.stock_entry_type)) AS `Loại phiếu:Data:200`
FROM `tabStock Entry` se
JOIN `tabStock Entry Detail` sed ON sed.parent = se.name
JOIN `tabItem` i ON i.name = sed.item_code
WHERE se.docstatus = 1
  AND se.posting_date BETWEEN %(tu_ngay)s AND %(den_ngay)s
  AND se.stock_entry_type IN ('Material Transfer for Manufacture', 'Material Issue')
  AND (%(da_xuat)s = '{GOM_DA_XUAT}' OR se.ckklt_da_xuat_misa IS NULL)
GROUP BY sed.item_code, sed.uom, IF(%(tong_hop)s = '{TONG_HOP}', '', sed.name)
ORDER BY 1, 2, sed.item_code"""

SQL_MUA = f"""SELECT
  pi.bill_date AS `Ngày hóa đơn NCC:Date:110`,
  IFNULL(pi.bill_no, '') AS `Số hóa đơn NCC:Data:120`,
  pi.name AS `Chứng từ nội bộ:Link/Purchase Invoice:150`,
  pi.posting_date AS `Ngày hạch toán:Date:100`,
  pi.supplier_name AS `Nhà cung cấp:Data:200`,
  IFNULL(pi.tax_id, '') AS `Mã số thuế:Data:110`,
  pii.item_code AS `Mã hàng:Link/Item:130`,
  IFNULL(i.ckklt_ma_misa, '') AS `Mã MISA:Data:120`,
  pii.item_name AS `Tên hàng:Data:220`,
  IF(i.is_stock_item = 1, 'Qua kho', 'Không qua kho') AS `Hình thức MISA:Data:110`,
  pii.uom AS `ĐVT:Data:60`,
  pii.qty AS `SL:Float:80`,
  pii.rate AS `Đơn giá:Currency:110`,
  pii.net_amount AS `Thành tiền:Currency:130`,
  ROUND(pi.total_taxes_and_charges * pii.net_amount / NULLIF(pi.net_total, 0)) AS `Thuế GTGT:Currency:110`
FROM `tabPurchase Invoice` pi
JOIN `tabPurchase Invoice Item` pii ON pii.parent = pi.name
JOIN `tabItem` i ON i.name = pii.item_code
WHERE pi.docstatus = 1
  AND pi.posting_date BETWEEN %(tu_ngay)s AND %(den_ngay)s
  AND (%(da_xuat)s = '{GOM_DA_XUAT}' OR pi.ckklt_da_xuat_misa IS NULL)
ORDER BY pi.posting_date, pi.name, pii.idx"""

SQL_BAN = f"""SELECT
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
  AND si.posting_date BETWEEN %(tu_ngay)s AND %(den_ngay)s
  AND (%(da_ph)s = '{GOM_DA_PH}' OR IFNULL(si.ckklt_so_hoa_don_misa, '') = '')
ORDER BY si.posting_date, si.name, sii.idx"""


def loc(fieldname, label, lua_chon):
    return {"fieldname": fieldname, "label": label, "fieldtype": "Select", "options": "\n".join(lua_chon), "default": lua_chon[0], "mandatory": 1}


def bao_cao(erp, ten, ref, sql, bo_loc):
    d = {"report_name": ten, "ref_doctype": ref, "report_type": "Query Report", "is_standard": "No", "module": MODULE,
         "query": sql, "filters": bo_loc, "roles": [{"role": r} for r in VAI_TRO_BC]}
    if erp.co_ton_tai("Report", ten):
        erp.cap_nhat("Report", ten, {"query": sql, "filters": bo_loc, "ref_doctype": ref, "roles": d["roles"]})
    else:
        erp.tao("Report", {"doctype": "Report", **d}, khoa=ten)


def main():
    erp = ERPNext()
    print("\n=== C1, C4: ô đánh dấu đã xuất MISA (Custom Field) ===")
    for t in TRUONG:
        erp.tao("Custom Field", {"doctype": "Custom Field", "module": MODULE, **t}, khoa=f"{t['dt']}-{t['fieldname']}")
    print("\n=== Quyền: kế toán xuất Excel được 3 loại chứng từ; Stock Entry thêm ghi + Gửi (Frappe đòi quyền Gửi khi sửa ô cho phép sửa sau Submit) để điền ô đánh dấu ===")
    quyen(erp, "Stock Entry", "Accounts User", bat=["read", "write", "submit", "report", "export"])
    for dt in ("Sales Invoice", "Purchase Invoice"):
        for vt in ("Accounts User", "Accounts Manager"):
            quyen(erp, dt, vt, bat=["export"])
    print("\n=== C1 #1 Xuất vật tư tháng · C4 #1 Hóa đơn mua · C2 #1 Hóa đơn bán (thêm lọc kỳ + chống trùng) ===")
    bao_cao(erp, TEN_VT, "Stock Entry", SQL_VAT_TU,
            LOC_KY + [loc("tong_hop", "Cách xuất", [CHI_TIET, TONG_HOP]), loc("da_xuat", "Phiếu đã xuất", [CHUA_XUAT, GOM_DA_XUAT])])
    bao_cao(erp, TEN_MUA, "Purchase Invoice", SQL_MUA, LOC_KY + [loc("da_xuat", "Hóa đơn đã xuất", [CHUA_XUAT.replace("phiếu", "hóa đơn"), GOM_DA_XUAT.replace("phiếu", "hóa đơn")])])
    bao_cao(erp, TEN_BAN, "Sales Invoice", SQL_BAN, LOC_KY + [loc("da_ph", "Hóa đơn đã phát hành", [CHUA_PH, GOM_DA_PH])])
    print("\nXong K9 cấu hình.")


if __name__ == "__main__":
    main()

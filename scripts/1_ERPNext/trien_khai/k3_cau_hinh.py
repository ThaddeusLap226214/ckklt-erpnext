"""K3 — cấu hình đi vào fixtures (module CKKLT): Custom Field (7), Workflow kiểm kê, Custom DocPerm, Notification kiểm nghiệm không đạt,
3 mẫu in (01-VT, 02-VT, 05-VT), 2 Query Report (Xe còn trống, Chuyến xe theo đơn).

Chạy lại được (bỏ qua cái đã có). Dữ liệu không vào fixtures nằm ở k3_du_lieu.py.
Cần chạy trước: k1_cau_hinh.py (Workflow xuất hàng) và k4_cau_hinh.py (hàm dùng chung).
    python -X utf8 scripts/1_ERPNext/trien_khai/k3_cau_hinh.py
"""

import _moi_truong

_moi_truong.nap_env()

from erp_client import ERPNext  # noqa: E402
from k1_cau_hinh import quyen, tao_truong, thong_bao  # noqa: E402
from k4_cau_hinh import dat_quyen, workflow  # noqa: E402

MODULE = "CKKLT"

TRUONG = {
    "Item": [{"fieldname": "ckklt_ma_misa", "fieldtype": "Data", "label": "Mã MISA", "insert_after": "item_name", "unique": 1,
              "description": "Mã vật tư bên phần mềm kế toán MISA; K9 đọc khi xuất file nhập khẩu."}],
    "Vehicle": [
        {"fieldname": "ckklt_sec_cong_suat", "fieldtype": "Section Break", "label": "Công suất giao hàng", "insert_after": "fuel_type"},
        {"fieldname": "ckklt_chuyen_moi_ngay", "fieldtype": "Float", "label": "Số chuyến mỗi ngày", "insert_after": "ckklt_sec_cong_suat",
         "description": "Xe tải 2,5 t công ty: 2,5 (Giả định G20). Chỉ để cảnh báo, không chặn."},
        {"fieldname": "ckklt_so_tu_moi_chuyen", "fieldtype": "Int", "label": "Số tủ mỗi chuyến", "insert_after": "ckklt_chuyen_moi_ngay",
         "description": "24 tủ/chuyến (Giả định G21)."},
        {"fieldname": "ckklt_xe_thue", "fieldtype": "Check", "label": "Là xe thuê ngoài", "insert_after": "ckklt_so_tu_moi_chuyen"},
    ],
    "Delivery Trip": [
        {"fieldname": "ckklt_phi_chuyen", "fieldtype": "Currency", "label": "Phí chuyến phát sinh (bốc xếp, cầu đường)",
         "insert_after": "driver_address", "allow_on_submit": 1,
         "description": "Chỉ để theo dõi, không cộng vào lãi thực (phí xe công ty nằm trong chi phí chung)."},
        {"fieldname": "ckklt_hoa_don_xe", "fieldtype": "Link", "options": "Purchase Invoice", "label": "Hóa đơn xe thuê",
         "insert_after": "ckklt_phi_chuyen", "allow_on_submit": 1},
    ],
    "Delivery Stop": [
        {"fieldname": "ckklt_so_luong", "fieldtype": "Int", "label": "Số tủ chở chuyến này", "insert_after": "delivery_note",
         "in_list_view": 1, "allow_on_submit": 1},
    ],
}

TRANG_THAI_KK = [
    ("CKKLT Kiểm kê nháp", "0", "Stock User", "Warning"),
    ("CKKLT Kiểm kê chờ giám đốc xử lý", "0", "Stock Manager", "Primary"),
    ("CKKLT Kiểm kê đã điều chỉnh", "1", "Stock Manager", "Success"),
    ("CKKLT Kiểm kê đã hủy", "2", "Stock Manager", "Danger"),
]
HANH_DONG_KK = [
    ("CKKLT Kiểm kê nháp", "CKKLT Gửi giám đốc xử lý chênh lệch", "CKKLT Kiểm kê chờ giám đốc xử lý", "Stock User"),
    ("CKKLT Kiểm kê chờ giám đốc xử lý", "CKKLT Điều chỉnh tồn theo số đếm", "CKKLT Kiểm kê đã điều chỉnh", "Stock Manager"),
    ("CKKLT Kiểm kê chờ giám đốc xử lý", "CKKLT Trả lại kiểm kê", "CKKLT Kiểm kê nháp", "Stock Manager"),
    ("CKKLT Kiểm kê đã điều chỉnh", "CKKLT Hủy kiểm kê", "CKKLT Kiểm kê đã hủy", "Stock Manager"),
]

KHUNG_IN = """<style>
.k3 td, .k3 th {{ border: 1px solid #444; padding: 4px 6px; font-size: 12px; }}
.k3 table {{ border-collapse: collapse; width: 100%; }}
.k3 .ky td {{ border: none; text-align: center; padding-top: 40px; }}
</style>
<div class="k3">
<h3 style="text-align:center">{tieu_de}</h3>
<p>Số: <b>{{{{ doc.name }}}}</b> &nbsp; Ngày: {{{{ frappe.utils.formatdate(doc.posting_date) }}}}</p>
{than}
<table class="ky"><tr>{ky}</tr></table>
</div>"""

DONG_HANG = """<table>
<tr><th>Mặt hàng</th><th>Kho</th><th>Số lượng</th><th>Đơn vị</th></tr>
{% for d in doc.items %}
<tr><td>{{ d.item_name or d.item_code }}</td><td>{{ d.warehouse }}</td><td style="text-align:right">{{ "{:,.2f}".format(d.qty) }}</td><td>{{ d.uom or d.stock_uom }}</td></tr>
{% endfor %}
</table>"""

MAU_IN = {
    ("CKKLT 01-VT Phiếu nhập kho", "Purchase Receipt"): KHUNG_IN.format(
        tieu_de="PHIẾU NHẬP KHO (01-VT)",
        than="<p>Nhà cung cấp: {{ doc.supplier_name or doc.supplier }} &nbsp; Số phiếu giao NCC: {{ doc.supplier_delivery_note or \"\" }}</p>" + DONG_HANG,
        ky="<td>Người lập phiếu</td><td>Người giao hàng</td><td>Thủ kho</td><td>Kế toán</td>"),
    ("CKKLT 02-VT Phiếu xuất kho", "Delivery Note"): KHUNG_IN.format(
        tieu_de="PHIẾU XUẤT KHO (02-VT) — 3 liên",
        than="<p>Khách hàng: {{ doc.customer_name or doc.customer }} &nbsp; Đơn bán: {{ doc.items[0].against_sales_order if doc.items else \"\" }}</p>"
             "<p>Chuyến xe: {{ doc.get(\"delivery_trip\") or \"\" }} &nbsp; Lái xe: {{ doc.get(\"driver_name\") or \"\" }}</p>" + DONG_HANG,
        ky="<td>Người lập (liên 1)</td><td>Kế toán (liên 2)</td><td>Lái xe / khách nhận (liên 3)</td><td>Thủ kho</td>"),
    ("CKKLT 05-VT Biên bản kiểm kê", "Stock Reconciliation"): KHUNG_IN.format(
        tieu_de="BIÊN BẢN KIỂM KÊ (05-VT)",
        than="""<table>
<tr><th>Mặt hàng</th><th>Kho</th><th>Số sổ</th><th>Số đếm</th><th>Chênh lệch</th></tr>
{% for d in doc.items %}
<tr><td>{{ d.item_name or d.item_code }}</td><td>{{ d.warehouse }}</td><td style="text-align:right">{{ "{:,.2f}".format(d.current_qty or 0) }}</td><td style="text-align:right">{{ "{:,.2f}".format(d.qty or 0) }}</td><td style="text-align:right">{{ d.quantity_difference }}</td></tr>
{% endfor %}
</table>""",
        ky="<td>Thủ kho</td><td>Kế toán chứng kiến</td><td>Quản đốc xác nhận dở dang</td><td>Giám đốc</td>"),
}

SQL_XE_TRONG = """SELECT DATE(dt.departure_time) AS `Ngày:Date:100`,
 dt.vehicle AS `Xe:Link/Vehicle:140`,
 COUNT(DISTINCT dt.name) AS `Số chuyến:Int:90`,
 IFNULL(SUM(ds.ckklt_so_luong), 0) AS `Số tủ:Int:80`,
 MAX(v.ckklt_chuyen_moi_ngay) AS `Chuyến tối đa/ngày:Float:140`,
 ROUND(MAX(v.ckklt_chuyen_moi_ngay) - COUNT(DISTINCT dt.name), 1) AS `Chuyến còn trống:Float:130`,
 CASE WHEN COUNT(DISTINCT dt.name) > MAX(v.ckklt_chuyen_moi_ngay) THEN 'Vượt'
      WHEN COUNT(DISTINCT dt.name) = MAX(v.ckklt_chuyen_moi_ngay) THEN 'Kín' ELSE 'Còn trống' END AS `Tình trạng:Data:100`
FROM `tabDelivery Trip` dt
LEFT JOIN `tabDelivery Stop` ds ON ds.parent = dt.name
LEFT JOIN `tabVehicle` v ON v.name = dt.vehicle
WHERE dt.docstatus < 2
GROUP BY DATE(dt.departure_time), dt.vehicle
ORDER BY 1, 2"""

SQL_CHUYEN_THEO_DON = """SELECT COALESCE(dn.project, (SELECT pii.project FROM `tabPurchase Invoice Item` pii
   WHERE pii.parent = dt.ckklt_hoa_don_xe AND pii.project IS NOT NULL LIMIT 1)) AS `Dự án:Link/Project:110`,
 dt.name AS `Chuyến:Link/Delivery Trip:130`,
 DATE(dt.departure_time) AS `Ngày:Date:100`,
 dt.vehicle AS `Xe:Link/Vehicle:130`,
 ds.delivery_note AS `Phiếu giao:Link/Delivery Note:150`,
 ds.ckklt_so_luong AS `Số tủ:Int:80`,
 dt.ckklt_phi_chuyen AS `Phí chuyến:Currency:110`,
 dt.ckklt_hoa_don_xe AS `Hóa đơn xe thuê:Link/Purchase Invoice:160`
FROM `tabDelivery Trip` dt
JOIN `tabDelivery Stop` ds ON ds.parent = dt.name
LEFT JOIN `tabDelivery Note` dn ON dn.name = ds.delivery_note
WHERE dt.docstatus < 2
ORDER BY 3, 2"""


def bao_cao(erp, ten, sql, vai_tro):
    erp.tao("Report", {"doctype": "Report", "report_name": ten, "ref_doctype": "Delivery Trip", "report_type": "Query Report",
                       "is_standard": "No", "module": MODULE, "query": sql, "roles": [{"role": r} for r in vai_tro]}, khoa=ten)


def main():
    erp = ERPNext()
    print("\n=== Custom Field (7) ===")
    for dt, ds in TRUONG.items():
        tao_truong(erp, dt, ds)
    print("\n=== C7.3 Workflow kiểm kê (Stock Reconciliation) ===")
    workflow(erp, "CKKLT Kiểm kê", "Stock Reconciliation", TRANG_THAI_KK, HANH_DONG_KK)
    print("\n=== C7.2 Quyền: thủ kho tạo, sửa phiếu kiểm kê, không Submit ===")
    quyen(erp, "Stock Reconciliation", "Stock User", ["read", "create", "write"])
    print("\n=== C8.3 Thủ kho lập chuyến xe: Delivery Trip ghi lại phiếu giao, máy dựng địa chỉ giao → cần đọc Address ===")
    dat_quyen(erp, "Address", "Stock User", ["read"], 1)
    print("\n=== C8.4, C10.4 Kinh doanh (K1.C3.3) và kế toán đọc chuyến xe để chạy 2 báo cáo xe ===")
    for vai_tro in ("Sales User", "Accounts User"):
        dat_quyen(erp, "Delivery Trip", vai_tro, ["read", "report"], 1)
    print("\n=== C9.3 Workflow xuất hàng là cửa duy nhất: Sales User không có quyền Submit phiếu giao ===")
    dat_quyen(erp, "Delivery Note", "Sales User", ["submit"], 0)
    print("\n=== C3.3 Notification: kiểm nghiệm không đạt → kế toán kiêm mua hàng ===")
    thong_bao(erp, "CKKLT Kiểm nghiệm không đạt", "Quality Inspection", "Submit", ["Purchase User"],
              "<p>Phiếu kiểm nghiệm {{ doc.name }} ({{ doc.item_code }}, phiếu nhập {{ doc.reference_name }}) kết luận KHÔNG ĐẠT. "
              "Báo nhà cung cấp, xem xét đổi hàng.</p>", 'doc.status == "Rejected"')
    print("\n=== Mẫu in 01-VT, 02-VT, 05-VT ===")
    for (ten, doctype), html in MAU_IN.items():
        erp.tao("Print Format", {"doctype": "Print Format", "name": ten, "doc_type": doctype, "module": MODULE,
                                 "print_format_type": "Jinja", "custom_format": 1, "standard": "No", "html": html}, khoa=ten)
        if erp.lay("Print Format", ten)["html"] != html:
            erp.cap_nhat("Print Format", ten, {"html": html})
    print("\n=== C8.4, C10.4 Query Report ===")
    bao_cao(erp, "CKKLT Xe còn trống", SQL_XE_TRONG, ["Stock User", "Sales User", "Delivery User", "Fleet Manager"])
    bao_cao(erp, "CKKLT Chuyến xe theo đơn", SQL_CHUYEN_THEO_DON, ["Accounts User", "Stock User", "Delivery User", "Fleet Manager"])


if __name__ == "__main__":
    main()

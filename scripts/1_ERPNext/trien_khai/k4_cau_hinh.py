"""K4 — cấu hình đi vào fixtures (module CKKLT): Workflow duyệt NCC mới, Workflow duyệt đơn mua, Notification,
Custom DocPerm Supplier, Property Setter (số đơn mua, NCC mới mặc định chưa duyệt), Print Format 05-TT.

Chạy lại được (bỏ qua cái đã có). Dữ liệu không vào fixtures nằm ở k4_du_lieu.py.
    python -X utf8 scripts/1_ERPNext/trien_khai/k4_cau_hinh.py
"""

import _moi_truong

_moi_truong.nap_env()

from erp_client import ERPNext  # noqa: E402
from k1_cau_hinh import quyen, thong_bao  # noqa: E402

MODULE = "CKKLT"

# (trạng thái, docstatus, vai trò sửa, kiểu, cờ disabled của Supplier hoặc None)
TRANG_THAI_NCC = [
    ("CKKLT NCC nháp", "0", "Purchase User", "Warning", 1),
    ("CKKLT NCC chờ giám đốc duyệt", "0", "Purchase Manager", "Primary", 1),
    ("CKKLT NCC đã duyệt", "0", "Purchase Manager", "Success", 0),
]
HANH_DONG_NCC = [
    ("CKKLT NCC nháp", "CKKLT Gửi giám đốc duyệt NCC", "CKKLT NCC chờ giám đốc duyệt", "Purchase User"),
    ("CKKLT NCC chờ giám đốc duyệt", "CKKLT Duyệt NCC mới", "CKKLT NCC đã duyệt", "Purchase Manager"),
    ("CKKLT NCC chờ giám đốc duyệt", "CKKLT Trả lại NCC", "CKKLT NCC nháp", "Purchase Manager"),
]

TRANG_THAI_PO = [
    ("CKKLT Đơn mua nháp", "0", "Purchase User", "Warning"),
    ("CKKLT Đơn mua chờ giám đốc duyệt", "0", "Purchase Manager", "Primary"),
    ("CKKLT Đơn mua đã duyệt", "1", "Purchase Manager", "Success"),
    ("CKKLT Đơn mua đã hủy", "2", "Purchase Manager", "Danger"),
]
HANH_DONG_PO = [
    ("CKKLT Đơn mua nháp", "CKKLT Gửi giám đốc duyệt đơn mua", "CKKLT Đơn mua chờ giám đốc duyệt", "Purchase User"),
    ("CKKLT Đơn mua chờ giám đốc duyệt", "CKKLT Duyệt đơn mua", "CKKLT Đơn mua đã duyệt", "Purchase Manager"),
    ("CKKLT Đơn mua chờ giám đốc duyệt", "CKKLT Trả lại đơn mua", "CKKLT Đơn mua nháp", "Purchase Manager"),
    ("CKKLT Đơn mua đã duyệt", "CKKLT Hủy đơn mua", "CKKLT Đơn mua đã hủy", "Purchase Manager"),
]

MAU_IN_05TT = """<style>
.k4 td, .k4 th { border: 1px solid #444; padding: 4px 6px; font-size: 12px; }
.k4 table { border-collapse: collapse; width: 100%; }
.k4 .ky td { border: none; text-align: center; padding-top: 40px; }
</style>
<div class="k4">
<h3 style="text-align:center">ĐỀ NGHỊ THANH TOÁN (05-TT)</h3>
<p>Số hồ sơ: <b>{{ doc.name }}</b> &nbsp; Ngày lập: {{ frappe.utils.formatdate(doc.posting_date) }}</p>
<table>
<tr><td width="30%">Người nhận (nhà cung cấp)</td><td>{{ doc.supplier_name or doc.supplier }}</td></tr>
<tr><td>Hóa đơn của nhà cung cấp</td><td>Số {{ doc.bill_no or "" }} ngày {{ frappe.utils.formatdate(doc.bill_date) if doc.bill_date else "" }}</td></tr>
<tr><td>Số tiền đề nghị thanh toán</td><td><b>{{ "{:,.0f}".format(doc.outstanding_amount or 0) }} đ</b> (cộng hóa đơn {{ "{:,.0f}".format(doc.grand_total or 0) }} đ)</td></tr>
<tr><td>Hạn thanh toán</td><td>{{ frappe.utils.formatdate(doc.due_date) if doc.due_date else "" }}</td></tr>
<tr><td>Đơn mua đính kèm</td><td>{% set ds = [] %}{% for d in doc.items %}{% if d.purchase_order and d.purchase_order not in ds %}{% set _ = ds.append(d.purchase_order) %}{% endif %}{% endfor %}{{ ds | join(", ") }}</td></tr>
<tr><td>Phiếu nhập kho đính kèm</td><td>{% set dr = [] %}{% for d in doc.items %}{% if d.purchase_receipt and d.purchase_receipt not in dr %}{% set _ = dr.append(d.purchase_receipt) %}{% endif %}{% endfor %}{{ dr | join(", ") }}</td></tr>
</table>
<br>
<table>
<tr><th>Mặt hàng</th><th>Số lượng</th><th>Đơn giá</th><th>Thành tiền</th></tr>
{% for d in doc.items %}
<tr><td>{{ d.item_name }}</td><td style="text-align:right">{{ "{:,.2f}".format(d.qty) }} {{ d.uom }}</td><td style="text-align:right">{{ "{:,.0f}".format(d.rate) }}</td><td style="text-align:right">{{ "{:,.0f}".format(d.amount) }}</td></tr>
{% endfor %}
</table>
<table class="ky"><tr><td>Người lập (kế toán)</td><td>Giám đốc ký duyệt</td></tr></table>
</div>"""


def workflow(erp, ten, doctype, trang_thai, hanh_dong, cap_nhat_truong=None):
    for t in trang_thai:
        erp.tao("Workflow State", {"doctype": "Workflow State", "workflow_state_name": t[0], "style": t[3]}, khoa=t[0])
    for a in {h[1] for h in hanh_dong}:
        erp.tao("Workflow Action Master", {"doctype": "Workflow Action Master", "workflow_action_name": a}, khoa=a)
    states = []
    for t in trang_thai:
        d = {"state": t[0], "doc_status": t[1], "allow_edit": t[2]}
        if cap_nhat_truong:
            d.update({"update_field": cap_nhat_truong, "update_value": str(t[4])})
        states.append(d)
    erp.tao("Workflow", {
        "doctype": "Workflow", "workflow_name": ten, "document_type": doctype, "is_active": 1,
        "workflow_state_field": "workflow_state", "send_email_alert": 0, "states": states,
        "transitions": [{"state": a, "action": h, "next_state": b, "allowed": vt, "allow_self_approval": 1}
                        for a, h, b, vt in hanh_dong]}, khoa=ten)
    cf = f"{doctype}-workflow_state"
    if erp.co_ton_tai("Custom Field", cf) and erp.lay("Custom Field", cf).get("module") != MODULE:
        erp.cap_nhat("Custom Field", cf, {"module": MODULE})


def property_setter(erp, doctype, truong, thuoc_tinh, gia_tri, kieu="Text"):
    ten = f"{doctype}-{truong}-{thuoc_tinh}"
    if erp.co_ton_tai("Property Setter", ten):
        print(f"[API] Property Setter {ten} đã có, bỏ qua")
        return
    erp.tao("Property Setter", {"doctype": "Property Setter", "name": ten, "doc_type": doctype,
                                "doctype_or_field": "DocField", "field_name": truong, "property": thuoc_tinh,
                                "property_type": kieu, "value": gia_tri, "module": MODULE}, khoa=ten)


def dat_quyen(erp, doctype, vai_tro, ptypes, gia_tri, permlevel=0):
    """Bật / tắt quyền qua Custom DocPerm (lần đầu máy tự chép quyền chuẩn của DocType sang Custom DocPerm)."""
    p = "frappe.core.page.permission_manager.permission_manager"
    loc = [["parent", "=", doctype], ["role", "=", vai_tro], ["permlevel", "=", permlevel]]
    co = erp.danh_sach("Custom DocPerm", loc=loc, truong=["name"] + ptypes)
    if not co:
        erp.goi_ham(f"{p}.add", {"parent": doctype, "role": vai_tro, "permlevel": permlevel})
        co = erp.danh_sach("Custom DocPerm", loc=loc, truong=["name"] + ptypes)
    for pt in ptypes:
        if int(bool(co[0].get(pt))) != gia_tri:
            erp.goi_ham(f"{p}.update", {"doctype": doctype, "role": vai_tro, "permlevel": permlevel, "ptype": pt, "value": gia_tri})
            print(f"[API] Custom DocPerm {doctype} / {vai_tro} (mức {permlevel}): {pt} = {gia_tri}")


def main():
    erp = ERPNext()
    print("\n=== C1.3 Workflow duyệt NCC mới (Supplier) ===")
    workflow(erp, "CKKLT Duyệt NCC mới", "Supplier", TRANG_THAI_NCC, HANH_DONG_NCC, cap_nhat_truong="disabled")
    print("\n=== C4 Workflow duyệt đơn mua (Purchase Order) ===")
    workflow(erp, "CKKLT Duyệt đơn mua", "Purchase Order", TRANG_THAI_PO, HANH_DONG_PO)
    print("\n=== C1.1 Quyền: Purchase User tạo, sửa Supplier ===")
    quyen(erp, "Supplier", "Purchase User", ["read", "write", "create"])
    print("\n=== C4.2 Workflow là cửa duy nhất: Purchase User không có quyền Submit đơn mua ===")
    dat_quyen(erp, "Purchase Order", "Purchase User", ["submit"], 0)
    print("\n=== C5.1 Thủ kho (Stock User) lập phiếu nhập từ đơn mua có dòng thuế: cần đọc tài khoản, trung tâm chi phí, mẫu thuế ===")
    for dt in ("Account", "Cost Center", "Purchase Taxes and Charges Template"):
        dat_quyen(erp, dt, "Stock User", ["read"], 1)
    print("\n=== C1.3 Ô 'disabled' của NCC chỉ giám đốc (Purchase Manager) sửa được ===")
    property_setter(erp, "Supplier", "disabled", "permlevel", "1", "Int")
    dat_quyen(erp, "Supplier", "Purchase Manager", ["read", "write"], 1, permlevel=1)
    print("\n=== C4.1 Notification: đơn mua chờ giám đốc duyệt ===")
    thong_bao(erp, "CKKLT Đơn mua chờ giám đốc duyệt", "Purchase Order", "Value Change", ["Purchase Manager"],
              "<p>Đơn mua {{ doc.name }} (nhà cung cấp {{ doc.supplier_name }}, cộng {{ '{:,.0f}'.format(doc.grand_total) }} đ) chờ giám đốc duyệt.</p>",
              'doc.workflow_state == "CKKLT Đơn mua chờ giám đốc duyệt"', "workflow_state")
    thong_bao(erp, "CKKLT NCC mới chờ giám đốc duyệt", "Supplier", "Value Change", ["Purchase Manager"],
              "<p>Nhà cung cấp mới {{ doc.name }} chờ giám đốc duyệt trước khi đặt hàng.</p>",
              'doc.workflow_state == "CKKLT NCC chờ giám đốc duyệt"', "workflow_state")
    print("\n=== C3.3 Số đơn mua tự sinh; NCC mới mặc định chưa duyệt ===")
    property_setter(erp, "Purchase Order", "naming_series", "options", "DH-.YY.-.MM.DD.-.##\nPUR-ORD-.YYYY.-")
    property_setter(erp, "Purchase Order", "naming_series", "default", "DH-.YY.-.MM.DD.-.##")
    property_setter(erp, "Supplier", "disabled", "default", "1")
    print("\n=== C5.5 Mẫu in 05-TT trên Purchase Invoice ===")
    erp.tao("Print Format", {"doctype": "Print Format", "name": "CKKLT 05-TT Đề nghị thanh toán", "doc_type": "Purchase Invoice",
                             "module": MODULE, "print_format_type": "Jinja", "custom_format": 1, "standard": "No",
                             "html": MAU_IN_05TT}, khoa="CKKLT 05-TT Đề nghị thanh toán")


if __name__ == "__main__":
    main()

"""K1 — cấu hình đi vào fixtures (module CKKLT): Custom Field, Workflow xuất hàng, Custom DocPerm, Notification, Property Setter.

Chạy lại được (bỏ qua cái đã có). Dữ liệu không vào fixtures nằm ở k1_du_lieu.py.
    python -X utf8 scripts/1_ERPNext/trien_khai/k1_cau_hinh.py
"""

import _moi_truong

_moi_truong.nap_env()

from erp_client import ERPNext  # noqa: E402

MODULE = "CKKLT"

TRUONG_SALES_ORDER = [
    {"fieldname": "ckklt_sec_phat_tre", "fieldtype": "Section Break", "label": "Phạt trễ hợp đồng (K14)",
     "insert_after": "payment_schedule", "collapsible": 1},
    {"fieldname": "ckklt_phat_tre_pct_ngay", "fieldtype": "Percent", "label": "Phạt trễ (% giá trị phần trễ mỗi ngày)",
     "insert_after": "ckklt_sec_phat_tre", "description": "Ghi điều khoản hợp đồng (Giả định K14: 0,1). Chưa tự tính phạt."},
    {"fieldname": "ckklt_col_phat_tre", "fieldtype": "Column Break", "insert_after": "ckklt_phat_tre_pct_ngay"},
    {"fieldname": "ckklt_phat_tre_tran_pct", "fieldtype": "Percent", "label": "Trần phạt (% giá trị phần trễ)",
     "insert_after": "ckklt_col_phat_tre", "description": "Giả định K14: 5."},
]

TRUONG_WARRANTY = [
    {"fieldname": "ckklt_hoa_don", "fieldtype": "Link", "options": "Sales Invoice", "label": "Hóa đơn bán (tra hạn bảo hành)",
     "insert_after": "customer", "description": "Tủ không có serial nên tra bảo hành bằng hóa đơn. Hạn 12 tháng kể từ ngày giao."},
    {"fieldname": "ckklt_ngay_hoa_don", "fieldtype": "Date", "label": "Ngày hóa đơn", "insert_after": "ckklt_hoa_don",
     "fetch_from": "ckklt_hoa_don.posting_date", "read_only": 1},
]

TRANG_THAI_DN = [
    ("CKKLT Phiếu nháp", "0", "Sales User", "Warning"),
    ("CKKLT Chờ kế toán xác nhận", "0", "Accounts User", "Primary"),
    ("CKKLT Đã xác nhận xuất", "0", "Stock User", "Info"),
    ("CKKLT Đã ghi xuất", "1", "Stock User", "Success"),
]
HANH_DONG_DN = [
    # (trạng thái, hành động, trạng thái tiếp, vai trò, điều kiện)
    ("CKKLT Phiếu nháp", "CKKLT Gửi yêu cầu xuất", "CKKLT Chờ kế toán xác nhận", "Sales User"),
    ("CKKLT Chờ kế toán xác nhận", "CKKLT Xác nhận đủ điều kiện xuất", "CKKLT Đã xác nhận xuất", "Accounts User"),
    ("CKKLT Chờ kế toán xác nhận", "CKKLT Giám đốc duyệt xuất ngoại lệ", "CKKLT Đã xác nhận xuất", "Sales Manager"),
    ("CKKLT Chờ kế toán xác nhận", "CKKLT Chưa đủ điều kiện, trả kinh doanh", "CKKLT Phiếu nháp", "Accounts User"),
    ("CKKLT Đã xác nhận xuất", "CKKLT Ghi xuất kho", "CKKLT Đã ghi xuất", "Stock User"),
]


def tao_truong(erp, doctype, ds):
    for t in ds:
        erp.tao("Custom Field", {"doctype": "Custom Field", "dt": doctype, "module": MODULE, **t},
                khoa=f"{doctype}-{t['fieldname']}")


def workflow_xuat_hang(erp):
    ten = "CKKLT Xuất hàng"
    for s, _, _, kieu in TRANG_THAI_DN:
        erp.tao("Workflow State", {"doctype": "Workflow State", "workflow_state_name": s, "style": kieu}, khoa=s)
    for a in {h[1] for h in HANH_DONG_DN}:
        erp.tao("Workflow Action Master", {"doctype": "Workflow Action Master", "workflow_action_name": a}, khoa=a)
    erp.tao("Workflow", {
        "doctype": "Workflow", "workflow_name": ten, "document_type": "Delivery Note", "is_active": 1,
        "workflow_state_field": "workflow_state", "send_email_alert": 0,
        "states": [{"state": s, "doc_status": ds, "allow_edit": vt} for s, ds, vt, _ in TRANG_THAI_DN],
        "transitions": [{"state": a, "action": h, "next_state": b, "allowed": vt, "allow_self_approval": 1}
                        for a, h, b, vt in HANH_DONG_DN],
    }, khoa=ten)


def quyen(erp, doctype, vai_tro, ptypes):
    """Quyền thêm qua Custom DocPerm; lần đầu máy tự chép toàn bộ quyền chuẩn của DocType sang Custom DocPerm."""
    p = "frappe.core.page.permission_manager.permission_manager"
    co = erp.danh_sach("Custom DocPerm", loc=[["parent", "=", doctype], ["role", "=", vai_tro], ["permlevel", "=", 0]],
                       truong=["name"] + ptypes)
    if not co:
        erp.goi_ham(f"{p}.add", {"parent": doctype, "role": vai_tro, "permlevel": 0})
        co = erp.danh_sach("Custom DocPerm", loc=[["parent", "=", doctype], ["role", "=", vai_tro], ["permlevel", "=", 0]],
                           truong=["name"] + ptypes)
    for pt in ptypes:
        if not co[0].get(pt):
            erp.goi_ham(f"{p}.update", {"doctype": doctype, "role": vai_tro, "permlevel": 0, "ptype": pt, "value": 1})
            print(f"[API] Custom DocPerm {doctype} / {vai_tro}: bật {pt}")


def thong_bao(erp, ten, doctype, su_kien, vai_tro, noi_dung, dieu_kien=None, truong_doi=None):
    if erp.co_ton_tai("Notification", ten):
        print(f"[API] Notification '{ten}' đã có, bỏ qua")
        return
    d = {"doctype": "Notification", "name": ten, "subject": ten, "document_type": doctype, "event": su_kien,
         "channel": "System Notification", "enabled": 1, "module": MODULE, "message": noi_dung,
         "message_type": "HTML",
         "recipients": [{"receiver_by_role": r} for r in vai_tro]}
    if dieu_kien:
        d["condition"] = dieu_kien
    if truong_doi:
        d["value_changed"] = truong_doi
    erp.tao("Notification", d, khoa=ten)


def main():
    erp = ERPNext()
    print("\n=== Custom Field ===")
    tao_truong(erp, "Sales Order", TRUONG_SALES_ORDER)
    tao_truong(erp, "Warranty Claim", TRUONG_WARRANTY)
    print("\n=== Workflow xuất hàng (Delivery Note) ===")
    workflow_xuat_hang(erp)
    print("\n=== Quyền ===")
    quyen(erp, "Delivery Note", "Accounts User", ["read", "write"])
    quyen(erp, "Warranty Claim", "Sales User", ["read", "write", "create"])
    print("\n=== Notification ===")
    thong_bao(erp, "CKKLT Yêu cầu xuất chờ kế toán xác nhận", "Delivery Note", "Value Change", ["Accounts User", "Stock User"],
              "<p>Phiếu giao {{ doc.name }} (khách {{ doc.customer_name }}) đang chờ kế toán xác nhận điều kiện thanh toán.</p>",
              'doc.workflow_state == "CKKLT Chờ kế toán xác nhận"', "workflow_state")
    thong_bao(erp, "CKKLT Phiếu giao đã xác nhận xuất", "Delivery Note", "Value Change", ["Stock User"],
              "<p>Phiếu giao {{ doc.name }} (khách {{ doc.customer_name }}) đã được xác nhận, thủ kho soạn và ghi xuất.</p>",
              'doc.workflow_state == "CKKLT Đã xác nhận xuất"', "workflow_state")
    thong_bao(erp, "CKKLT Yêu cầu bảo hành mới", "Warranty Claim", "New", ["Manufacturing Manager"],
              "<p>Yêu cầu bảo hành {{ doc.name }} của khách {{ doc.customer_name }}: {{ doc.complaint }}</p>")
    print("\n=== Property Setter: cọc tự trừ khi lập hóa đơn ===")
    ten_ps = "Sales Invoice-allocate_advances_automatically-default"
    erp.tao("Property Setter", {
        "doctype": "Property Setter", "name": ten_ps, "doc_type": "Sales Invoice", "doctype_or_field": "DocField",
        "field_name": "allocate_advances_automatically", "property": "default", "property_type": "Text", "value": "1",
        "module": MODULE}, khoa=ten_ps)
    print("\n=== M4: đổi tên hành động báo giá đơn thường thành 'Gửi khách' ===")
    erp.tao("Workflow Action Master", {"doctype": "Workflow Action Master", "workflow_action_name": "CKKLT Gửi khách"},
            khoa="CKKLT Gửi khách")
    wf = erp.lay("Workflow", "CKKLT Duyệt báo giá đơn gấp")
    doi = [t for t in wf["transitions"] if t["action"] == "CKKLT Duyệt (đơn thường)"]
    if doi:
        for t in wf["transitions"]:
            if t["action"] == "CKKLT Duyệt (đơn thường)":
                t["action"] = "CKKLT Gửi khách"
        erp.cap_nhat("Workflow", "CKKLT Duyệt báo giá đơn gấp", {"transitions": wf["transitions"]})
    else:
        print("[API] Workflow báo giá đã dùng 'Gửi khách', bỏ qua")


if __name__ == "__main__":
    main()

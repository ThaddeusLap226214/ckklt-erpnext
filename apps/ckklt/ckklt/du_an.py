"""Hồ sơ lãi đơn (K1.C5, K7.C5): tự mở `Project` khi xác nhận đơn dự án / đơn gấp.

Chạy ở `Sales Order.on_submit`. Đơn thuộc diện khi khách thuộc nhóm "Dự án" hoặc báo giá nguồn có `ckklt_don_gap`.
Chạy lại không tạo trùng: đã có Project gắn đơn thì bỏ qua. Lưu Project thì ERPNext ghi ngược `Sales Order.project`.
"""

import frappe

NHOM_DU_AN = "Dự án"


def tu_tao_project(doc, method=None):
    if doc.get("project") or frappe.db.exists("Project", {"sales_order": doc.name}):
        return
    if not _thuoc_dien(doc):
        return
    du_an = frappe.get_doc({
        "doctype": "Project",
        "project_name": f"{doc.customer_name or doc.customer} - {doc.name}",
        "company": doc.company,
        "customer": doc.customer,
        "sales_order": doc.name,
        "expected_end_date": doc.delivery_date,
        "status": "Open",
        "is_active": "Yes",
        "cost_center": doc.get("cost_center") or frappe.get_cached_value("Company", doc.company, "cost_center"),
    })
    du_an.insert(ignore_permissions=True)
    frappe.db.set_value("Sales Order", doc.name, "project", du_an.name, update_modified=False)
    doc.project = du_an.name
    frappe.msgprint(f"Đã mở hồ sơ lãi đơn {du_an.name}", alert=True)


def _thuoc_dien(doc):
    if frappe.db.get_value("Customer", doc.customer, "customer_group") == NHOM_DU_AN:
        return True
    bao_gia = {d.prevdoc_docname for d in doc.items if d.get("prevdoc_docname")}
    return any(frappe.db.get_value("Quotation", q, "ckklt_don_gap") for q in bao_gia)

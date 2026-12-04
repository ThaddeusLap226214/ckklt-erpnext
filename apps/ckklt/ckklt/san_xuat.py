"""Lệnh sản xuất của kế hoạch có đơn bán gắn dự án."""

import frappe


def gan_du_an_cho_lenh(doc, method=None):
    """Production Plan chỉ chép `project` xuống lệnh của thành phẩm; lệnh của bán thành phẩm (cụm thân, cánh) không có.
    Nếu không gắn, vật tư của hai cụm này không vào `Project.total_consumed_material_cost` và lãi thực bị thổi lên.
    Lấy dự án của đơn bán trong kế hoạch (chỉ khi các đơn trong kế hoạch cùng một dự án)."""
    if doc.get("project") or not doc.get("production_plan"):
        return
    don_ban = frappe.get_all("Production Plan Sales Order", filters={"parent": doc.production_plan}, pluck="sales_order")
    du_an = {frappe.db.get_value("Sales Order", s, "project") for s in don_ban} - {None, ""}
    if len(du_an) == 1:
        doc.project = du_an.pop()

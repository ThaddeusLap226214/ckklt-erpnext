"""Phiếu kho của lệnh sản xuất gắn dự án (đơn hàng)."""

import frappe

NHOM_BAN_THANH_PHAM = "Bán thành phẩm"


def bo_du_an_dong_ban_thanh_pham(doc, method=None):
    """Phiếu Manufacture của tủ tiêu thụ cụm thân / cánh (bán thành phẩm) đã được tính vào dự án
    ở phiếu Manufacture của chính bán thành phẩm đó. Để dự án trên cả hai thì `Project.total_consumed_material_cost`
    cộng hai lần (ERPNext cộng mọi dòng phiếu kho có `project` và không có kho nhận). Bỏ dự án khỏi dòng bán thành phẩm."""
    if doc.purpose != "Manufacture" or not doc.get("project"):
        return
    for dong in doc.items:
        if dong.s_warehouse and not dong.t_warehouse and dong.project:
            if frappe.db.get_value("Item", dong.item_code, "item_group") == NHOM_BAN_THANH_PHAM:
                dong.project = None

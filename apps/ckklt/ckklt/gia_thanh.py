"""Giá thành đầy đủ của mẫu tủ (K7, phương án C của H1).

BOM.total_cost = giá thành SẢN XUẤT (vật tư + chi phí giờ trạm) -> giá trị tủ trong kho.
Giá thành ĐẦY ĐỦ = giá thành sản xuất + phụ phí ngoài sản xuất + phụ phí công suất chưa dùng
-> chỉ dùng cho báo giá, lãi dự kiến, lãi thực; không vào giá tồn kho.
Hai phụ phí là Custom Field trên Item, kế toán giá thành cập nhật đầu quý.
"""

import frappe
from frappe.utils import flt


def lay_gia_thanh(item_code):
    """Trả về (sản xuất, ngoài sản xuất, công suất chưa dùng, đầy đủ) tính trực tiếp từ BOM mặc định."""
    bom, ngoai_sx, cong_suat = frappe.db.get_value(
        "Item", item_code, ["default_bom", "ckklt_phu_phi_ngoai_sx", "ckklt_phu_phi_cong_suat"]
    ) or (None, 0, 0)
    san_xuat = flt(frappe.db.get_value("BOM", bom, "total_cost")) if bom else 0
    if not bom:
        return 0, 0, 0, 0
    return san_xuat, flt(ngoai_sx), flt(cong_suat), san_xuat + flt(ngoai_sx) + flt(cong_suat)


@frappe.whitelist()
def cap_nhat_item(item_code):
    """Ghi lại hai ô chỉ đọc trên Item cho khớp với BOM mặc định."""
    san_xuat, _, _, day_du = lay_gia_thanh(item_code)
    frappe.db.set_value(
        "Item",
        item_code,
        {"ckklt_gia_thanh_san_xuat": san_xuat, "ckklt_gia_thanh_day_du": day_du},
        update_modified=False,
    )


def cap_nhat_tu_bom(doc, method=None):
    if doc.item:
        cap_nhat_item(doc.item)


def cap_nhat_tu_item(doc, method=None):
    """Item đang được lưu: lấy hai phụ phí từ chính form (chưa vào DB), giá thành sản xuất từ BOM mặc định."""
    bom = doc.get("default_bom")
    san_xuat = flt(frappe.db.get_value("BOM", bom, "total_cost")) if bom else 0
    doc.ckklt_gia_thanh_san_xuat = san_xuat
    doc.ckklt_gia_thanh_day_du = (
        san_xuat + flt(doc.get("ckklt_phu_phi_ngoai_sx")) + flt(doc.get("ckklt_phu_phi_cong_suat")) if bom else 0
    )


@frappe.whitelist()
def cap_nhat_tat_ca():
    """Chạy hằng ngày (scheduler) và sau khi kế toán chạy BOM Update Tool."""
    for ten in frappe.get_all("Item", filters={"default_bom": ["is", "set"]}, pluck="name"):
        cap_nhat_item(ten)

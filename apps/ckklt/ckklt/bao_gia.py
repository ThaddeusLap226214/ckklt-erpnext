"""Báo giá đơn lớn/gấp (K7 C4, K1): lãi dự kiến, phụ phí hòa vốn, dòng phụ phí.

Chạy ở sự kiện `validate` của Quotation (sau khi ERPNext tự tính giá, giảm theo nhóm khách).
Công thức theo K7 mục 2 C4:
    lãi theo bảng        = doanh thu (sau giảm theo kênh) - giá thành đầy đủ x SL
    lãi không phụ phí    = lãi theo bảng - (tăng ca + xe thuê + cước lô thép)
    phụ phí hòa vốn (%)  = lỗ / doanh thu            (0 nếu không lỗ)
    lãi dự kiến cuối     = lãi không phụ phí + doanh thu x phụ phí chọn (%)
Phụ phí chọn được cộng vào báo giá bằng MỘT dòng riêng (mã PHU-PHI-DON-GAP): dùng `margin_type` trên dòng hàng
không được vì ERPNext xóa margin của dòng đang áp Pricing Rule (taxes_and_totals.py, calculate_item_rate).
"""

import frappe
from frappe import _
from frappe.utils import date_diff, flt, getdate, nowdate

from ckklt.gia_thanh import lay_gia_thanh

MA_PHU_PHI = "PHU-PHI-DON-GAP"
TRANG_THAI_DA_DUYET = "CKKLT Đã duyệt"
SO_NGAY_GAP = 21  # K7: đơn gấp = hạn < 3 tuần (và vượt phần năng lực trống, phần này chưa có K2 nên không tự xét)


def tinh_lai_du_kien(doc, method=None):
    if doc.get("ckklt_don_gap") and not doc.get("ckklt_ngay_giao_hua"):
        frappe.throw(_("Đơn lớn/gấp phải nhập 'Ngày giao hứa'."))

    hang = [r for r in doc.items if r.item_code != MA_PHU_PHI]
    doanh_thu = sum(flt(r.amount) for r in hang)
    gia_von = sum(flt(r.qty) * lay_gia_thanh(r.item_code)[3] for r in hang)
    phat_sinh = (
        flt(doc.get("ckklt_cp_tang_ca")) + flt(doc.get("ckklt_cp_xe_thue")) + flt(doc.get("ckklt_cp_cuoc_thep"))
    )
    lai_bang = doanh_thu - gia_von
    lai_khong_pp = lai_bang - phat_sinh
    hoa_von = (max(0, -lai_khong_pp) / doanh_thu * 100) if doanh_thu else 0
    phu_phi_pct = flt(doc.get("ckklt_phu_phi_pct"))
    phu_phi_tien = round(doanh_thu * phu_phi_pct / 100)

    doc.ckklt_gia_von_day_du = gia_von
    doc.ckklt_lai_theo_bang = lai_bang
    doc.ckklt_lai_khong_phu_phi = lai_khong_pp
    doc.ckklt_hoa_von_pct = round(hoa_von, 2)
    doc.ckklt_lai_du_kien = lai_khong_pp + phu_phi_tien

    _dat_dong_phu_phi(doc, phu_phi_tien)

    if doc.get("ckklt_ngay_giao_hua") and not doc.get("ckklt_don_gap"):
        if date_diff(getdate(doc.ckklt_ngay_giao_hua), getdate(doc.transaction_date or nowdate())) < SO_NGAY_GAP:
            frappe.msgprint(
                _("Hạn giao dưới 3 tuần: xem có phải đơn gấp không (nếu muốn duyệt bởi giám đốc, tick 'Đơn lớn/gấp')."),
                indicator="orange",
                alert=True,
            )

    if (
        doc.get("ckklt_don_gap")
        and doc.get("workflow_state") == TRANG_THAI_DA_DUYET
        and phu_phi_pct < hoa_von
        and not doc.get("ckklt_ly_do_duoi_hoa_von")
    ):
        frappe.throw(
            _("Phụ phí {0}% thấp hơn mức hòa vốn {1}%. Nhập 'Lý do duyệt dưới hòa vốn' nếu vẫn muốn duyệt.").format(
                phu_phi_pct, round(hoa_von, 2)
            )
        )


def _dat_dong_phu_phi(doc, phu_phi_tien):
    """Thêm / sửa / bỏ dòng phụ phí rồi tính lại tổng. Gọi sau khi controller đã tính giá các dòng hàng."""
    dong = next((r for r in doc.items if r.item_code == MA_PHU_PHI), None)
    if not phu_phi_tien:
        if dong:
            doc.remove(dong)
            doc.calculate_taxes_and_totals()
        return
    if not dong:
        item = frappe.get_cached_doc("Item", MA_PHU_PHI)
        dong = doc.append(
            "items",
            {
                "item_code": item.name,
                "item_name": item.item_name,
                "description": item.description or item.item_name,
                "uom": item.stock_uom,
                "conversion_factor": 1,
                "qty": 1,
            },
        )
    if flt(dong.rate) == flt(phu_phi_tien) and flt(dong.qty) == 1:
        return
    dong.qty = 1
    dong.rate = phu_phi_tien
    doc.calculate_taxes_and_totals()

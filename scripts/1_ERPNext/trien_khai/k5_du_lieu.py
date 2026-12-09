"""K5 — dữ liệu không vào fixtures: 15 máy M01–M15 thành `Asset` (chỉ để bảo trì, tắt khấu hao), 2 người bảo trì, đội bảo trì,
lịch bảo trì tuần 5 máy chấn / đột, NCC phụ tùng thủy lực (cờ không cần đơn mua) và mặt hàng dịch vụ "Phụ tùng sửa máy".
Nguyên giá và kiểu máy: NguonLuc_ChiTiet.md mục 2.1 (Giả định G10, G11); ngày mua 01/01/2022 là Giả định (doanh nghiệp chạy 4 năm).
Máy M16–M19 (bàn lắp) không dựng: công cụ dụng cụ, thợ tự chăm (K5 thiết kế Đ1).
Chạy lại được. Cần chạy trước: k5_cau_hinh.py.
    python -X utf8 scripts/1_ERPNext/trien_khai/k5_du_lieu.py
"""

import os

import _moi_truong

_moi_truong.nap_env()

from du_lieu_xuong import CONG_TY  # noqa: E402
from erp_client import ERPNext  # noqa: E402
from k4_du_lieu import duyet_qua_workflow  # noqa: E402

CTY = CONG_TY["ten"]
VT = CONG_TY["viet_tat"]
NHOM = "Máy sản xuất"
VI_TRI = "Xưởng CKKLT"
NGAY_MUA = "2022-01-01"
DOI = "Đội bảo trì cơ–điện"
NCC_THUY_LUC = "Cửa hàng thủy lực (mẫu)"
HANG_PHU_TUNG = "DV-PHU-TUNG-MAY"
BAO_TRI = [("baotri1@ckklt.local", "Bảo trì 1 (mẫu)"), ("baotri2@ckklt.local", "Bảo trì 2 (mẫu)")]
QUAN_DOC = "quandoc@ckklt.local"

# kiểu máy: (mã mặt hàng, tên kiểu máy)
KIEU = {
    "CAT": ("MAY-CAT-THUY-LUC", "Cắt thủy lực QC12Y-4×2500"),
    "DOT": ("MAY-DOT-CNC", "Đột CNC tháp dao Yawei HPE-3044"),
    "CH110": ("MAY-CHAN-110T", "Chấn lớn Yawei PBA-110/3100 (110 t)"),
    "CH30": ("MAY-CHAN-30T", "Chấn nhỏ Yawei PBE-30/1250 (30 t)"),
    "HD": ("MAY-HAN-DIEM", "Hàn điểm khí nén 25 kVA"),
    "MIG": ("MAY-HAN-MIG", "Hàn MIG Jasic MIG-250F + đồ gá"),
    "PHOS": ("MAY-PHOSPHAT", "Dây chuyền tẩy dầu–phosphat 7 bể"),
    "SON": ("MAY-SON-TINH-DIEN", "Buồng phun sơn tĩnh điện"),
    "LO": ("MAY-LO-SAY-GAS", "Lò sấy gas"),
}

# mã máy, kiểu, trạm, nguyên giá (triệu đồng), có lịch bảo trì tuần (Đ2)
MAY = [
    ("MC-CAT-01", "CAT", "Cắt thủy lực", 350, False),
    ("MC-DOT-01", "DOT", "Đột CNC", 1800, True),
    ("MC-DOT-02", "DOT", "Đột CNC", 1800, True),
    ("MC-CH110-01", "CH110", "Chấn CNC", 925, True),
    ("MC-CH30-01", "CH30", "Chấn CNC", 450, True),
    ("MC-CH30-02", "CH30", "Chấn CNC", 450, True),
    ("MC-HD-01", "HD", "Hàn điểm", 33.5, False),
    ("MC-HD-02", "HD", "Hàn điểm", 33.5, False),
    ("MC-MIG-01", "MIG", "Hàn MIG", 33.8, False),
    ("MC-MIG-02", "MIG", "Hàn MIG", 33.8, False),
    ("MC-MIG-03", "MIG", "Hàn MIG", 33.8, False),
    ("MC-PHOS-01", "PHOS", "Dây chuyền tẩy dầu - phosphat", 150, False),
    ("MC-SON-01", "SON", "Buồng phun sơn tĩnh điện", 150, False),
    ("MC-SON-02", "SON", "Buồng phun sơn tĩnh điện", 150, False),
    ("MC-LO-01", "LO", "Lò sấy gas", 150, False),
]
VIEC_TUAN = "Kiểm dầu, bôi trơn, kiểm dao"
BAT_DAU_LICH = "2026-10-31"  # thứ Bảy; hạn đầu = +7 ngày = 07/11 (calculate_next_due_date)
HAN_DAU = "2026-11-07"


def nen(erp):
    erp.tao("Location", {"doctype": "Location", "location_name": VI_TRI}, khoa=VI_TRI)
    erp.tao("Item Group", {"doctype": "Item Group", "item_group_name": NHOM, "parent_item_group": "All Item Groups"}, khoa=NHOM)
    erp.tao("Asset Category", {"doctype": "Asset Category", "asset_category_name": NHOM, "non_depreciable_category": 1,
                               "accounts": [{"company_name": CTY, "fixed_asset_account": f"Plants and Machineries - {VT}"}]}, khoa=NHOM)
    for ma, ten in KIEU.values():
        erp.tao("Item", {"doctype": "Item", "item_code": ma, "item_name": ten, "item_group": NHOM, "stock_uom": "Cái",
                         "is_stock_item": 0, "is_fixed_asset": 1, "asset_category": NHOM, "is_purchase_item": 0, "is_sales_item": 0,
                         "description": f"Loại tài sản: {ten} (chỉ để bảo trì, không khấu hao)"})


def tai_san(erp):
    ten_asset = {}
    for ma, kieu, tram, gia_tr, _ in MAY:
        co = erp.danh_sach("Asset", loc=[["asset_name", "=", ma]], truong=["name", "docstatus"])
        if co:
            ten_asset[ma] = co[0]["name"]
            continue
        ten = erp.tao("Asset", {
            "doctype": "Asset", "asset_name": ma, "item_code": KIEU[kieu][0], "asset_category": NHOM, "company": CTY,
            "location": VI_TRI, "purchase_date": NGAY_MUA, "available_for_use_date": NGAY_MUA, "asset_type": "Existing Asset",
            "net_purchase_amount": round(gia_tr * 1e6), "calculate_depreciation": 0, "maintenance_required": 1 if _ else 0,
            "ckklt_tram": tram}, khoa="-")
        erp.xac_nhan("Asset", ten)
        ten_asset[ma] = ten
    return ten_asset


def nguoi_bao_tri(erp):
    mat_khau = os.environ["CKKLT_USER_PASSWORD"]
    for email, ten in BAO_TRI:
        erp.tao("User", {"doctype": "User", "email": email, "first_name": ten, "send_welcome_email": 0, "enabled": 1,
                         "user_type": "System User", "new_password": mat_khau, "roles": [{"role": "Manufacturing User"}]}, khoa=email)
    erp.tao("Asset Maintenance Team", {
        "doctype": "Asset Maintenance Team", "maintenance_team_name": DOI, "maintenance_manager": QUAN_DOC,
        "maintenance_team_members": [{"team_member": e, "maintenance_role": "Manufacturing User"} for e, _ in BAO_TRI]}, khoa=DOI)


def lich_bao_tri(erp, ten_asset):
    for ma, _kieu, _tram, _gia, co_lich in MAY:
        if not co_lich:
            continue
        a = ten_asset[ma]
        if erp.danh_sach("Asset Maintenance", loc=[["asset_name", "=", a]], truong=["name"]):
            continue
        erp.tao("Asset Maintenance", {
            "doctype": "Asset Maintenance", "asset_name": a, "company": CTY, "maintenance_team": DOI,
            "asset_maintenance_tasks": [{"maintenance_task": VIEC_TUAN, "maintenance_type": "Preventive Maintenance",
                                         "maintenance_status": "Planned", "start_date": BAT_DAU_LICH, "periodicity": "Weekly",
                                         "assign_to": BAO_TRI[0][0], "next_due_date": HAN_DAU}]}, khoa="-")


def phu_tung(erp):
    erp.tao("Item", {"doctype": "Item", "item_code": HANG_PHU_TUNG, "item_name": "Phụ tùng sửa máy", "item_group": "Services",
                     "stock_uom": "Cái", "is_stock_item": 0, "is_purchase_item": 1, "is_sales_item": 0,
                     "description": "Phụ tùng, dầu mua ngoài để sửa máy (không nhập kho; chọn vào Asset Repair)"})
    moi = not erp.co_ton_tai("Supplier", NCC_THUY_LUC)
    if moi:
        erp.tao("Supplier", {"doctype": "Supplier", "supplier_name": NCC_THUY_LUC, "supplier_group": "All Supplier Groups",
                             "supplier_type": "Company", "allow_purchase_invoice_creation_without_purchase_order": 1}, khoa=NCC_THUY_LUC)
    d = erp.lay("Supplier", NCC_THUY_LUC)
    if not d.get("allow_purchase_invoice_creation_without_purchase_order"):
        erp.cap_nhat("Supplier", NCC_THUY_LUC, {"allow_purchase_invoice_creation_without_purchase_order": 1})
    if d.get("workflow_state") != "CKKLT NCC đã duyệt":
        duyet_qua_workflow(erp, NCC_THUY_LUC)
    d = erp.lay("Supplier", NCC_THUY_LUC)
    print(f"    {NCC_THUY_LUC}: disabled={d['disabled']}, trạng thái={d.get('workflow_state')}, "
          f"không cần đơn mua={d.get('allow_purchase_invoice_creation_without_purchase_order')}")


def main():
    erp = ERPNext()
    print("\n=== Nền: vị trí, nhóm, loại tài sản, 9 mặt hàng loại máy ===")
    nen(erp)
    print("\n=== 15 Asset (M01–M15), tắt khấu hao ===")
    ten_asset = tai_san(erp)
    print("\n=== Người bảo trì, đội bảo trì ===")
    nguoi_bao_tri(erp)
    print("\n=== Lịch bảo trì tuần 5 máy chấn / đột ===")
    lich_bao_tri(erp, ten_asset)
    print("\n=== NCC phụ tùng thủy lực, mặt hàng dịch vụ ===")
    phu_tung(erp)
    print("\nXong K5 dữ liệu.")


if __name__ == "__main__":
    main()

"""K3 — cấu hình / dữ liệu KHÔNG vào fixtures: dựng lại được từ site sạch (chạy lại an toàn).

Làm: Stock Settings (cho lập phiếu kiểm nghiệm sau khi đã nhập; chặn xuất âm) · quy đổi bột sơn thùng = 25 kg (Giả định) ·
xe công ty (2,5 chuyến/ngày, 24 tủ/chuyến; G20, G21), xe thuê chung · 2 lái xe mẫu · vai trò Quality Manager cho quản đốc.
Chạy sau k3_cau_hinh.py và k4_du_lieu.py:
    python -X utf8 scripts/1_ERPNext/trien_khai/k3_du_lieu.py
"""

import _moi_truong

_moi_truong.nap_env()

from erp_client import ERPNext  # noqa: E402

XE_CONG_TY = "XE-CONG-TY-01"
XE_THUE = "XE-THUE-CHUNG"
LAI_XE_CT = "Lái xe công ty (mẫu)"
LAI_XE_THUE = "Tài xế hãng xe (mẫu)"


def cai_dat(erp):
    erp.cap_nhat("Stock Settings", "Stock Settings", {
        "allow_to_make_quality_inspection_after_purchase_or_delivery": 1, "allow_negative_stock": 0})


def quy_doi_bot_son(erp):
    item = erp.lay("Item", "NVL-BOTSON")
    if any(r["uom"] == "Thùng" for r in item.get("uoms", [])):
        print("[API] NVL-BOTSON đã có quy đổi Thùng")
        return
    erp.cap_nhat("Item", "NVL-BOTSON", {"uoms": item["uoms"] + [{"uom": "Thùng", "conversion_factor": 25}]})


def xe_va_lai_xe(erp):
    don_vi = next(u for u in ("Kilometer", "Meter") if erp.co_ton_tai("UOM", u))
    chung = {"doctype": "Vehicle", "model": "Mẫu", "last_odometer": 0, "fuel_type": "Diesel", "uom": don_vi}
    erp.tao("Vehicle", {**chung, "license_plate": XE_CONG_TY, "make": "Xe tải 2,5 tấn (công ty)",
                        "ckklt_chuyen_moi_ngay": 2.5, "ckklt_so_tu_moi_chuyen": 24, "ckklt_xe_thue": 0}, khoa=XE_CONG_TY)
    erp.tao("Vehicle", {**chung, "license_plate": XE_THUE, "make": "Xe thuê ngoài (hãng xe, chung)",
                        "ckklt_chuyen_moi_ngay": 99, "ckklt_so_tu_moi_chuyen": 24, "ckklt_xe_thue": 1}, khoa=XE_THUE)
    for ten in (LAI_XE_CT, LAI_XE_THUE):
        if not erp.danh_sach("Driver", loc=[["full_name", "=", ten]], truong=["name"]):
            erp.tao("Driver", {"doctype": "Driver", "full_name": ten, "status": "Active"}, khoa="-")


def vai_tro_quan_doc(erp):
    ten = "quandoc@ckklt.local"
    co = [r["role"] for r in erp.lay("User", ten)["roles"]]
    if "Quality Manager" not in co:
        erp.cap_nhat("User", ten, {"roles": [{"role": r} for r in co + ["Quality Manager"]]})
    else:
        print(f"[API] User {ten} đã có Quality Manager")


def main():
    erp = ERPNext()
    cai_dat(erp)
    quy_doi_bot_son(erp)
    xe_va_lai_xe(erp)
    vai_tro_quan_doc(erp)


if __name__ == "__main__":
    main()

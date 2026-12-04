"""Nạp dữ liệu nền (master data) của xưởng tủ locker vào ERPNext qua REST API.

Chạy lại được nhiều lần: cái gì đã có thì bỏ qua, nên cài lại hệ thống là nạp lại được ngay.

    python scripts/nap_du_lieu.py
"""

import sys
from datetime import date, timedelta

from du_lieu_xuong import (
    BOM,
    CONG_DOAN,
    CONG_TY,
    DON_VI_TINH,
    GIA_BAN,
    KHACH_HANG,
    KHO,
    NGAY_NGHI_2026,
    NHA_CUNG_CAP,
    NHOM_VAT_TU,
    QUY_DOI_UOM,
    TRAM_MAY,
    VAT_TU,
)
from erp_client import ERPNext, LoiERP

TEN_LICH_NGHI = "Lịch làm việc xưởng 2026"


def don_vi_tinh(erp):
    for ten, so_le in DON_VI_TINH:
        erp.tao("UOM", {"uom_name": ten, "must_be_whole_number": 0 if so_le else 1}, khoa=ten)


def nhom_vat_tu(erp):
    for ten in NHOM_VAT_TU:
        erp.tao(
            "Item Group",
            {"item_group_name": ten, "parent_item_group": "All Item Groups", "is_group": 0},
            khoa=ten,
        )


def cay_kho(erp, viet_tat):
    for ten, _ in KHO:
        erp.tao(
            "Warehouse",
            {"warehouse_name": ten, "company": CONG_TY["ten"], "is_group": 0},
            khoa=f"{ten} - {viet_tat}",
        )


def vat_tu(erp):
    quy_doi = {q["item"]: q for q in QUY_DOI_UOM}
    for ma, ten, nhom, uom, gia_von, lead, ton_min, _ghi_chu in VAT_TU:
        la_nvl = nhom == "Nguyên vật liệu"
        doc = {
            "item_code": ma,
            "item_name": ten,
            "item_group": nhom,
            "stock_uom": uom,
            "is_stock_item": 1,
            "include_item_in_manufacturing": 1,
            "is_purchase_item": 1 if la_nvl else 0,
            "is_sales_item": 1 if ma in GIA_BAN else 0,
            "valuation_rate": gia_von,
            "lead_time_days": lead,
            "default_material_request_type": "Purchase" if la_nvl else "Manufacture",
        }
        if ma in quy_doi:
            q = quy_doi[ma]
            doc["uoms"] = [
                {"uom": uom, "conversion_factor": 1},
                {"uom": q["uom"], "conversion_factor": q["he_so"]},
            ]
            doc["purchase_uom"] = q["uom"]
        erp.tao("Item", doc, khoa=ma)


def lich_nghi(erp):
    if erp.co_ton_tai("Holiday List", TEN_LICH_NGHI):
        print(f"[API] Holiday List '{TEN_LICH_NGHI}' đã có, bỏ qua")
        return
    ngay_le = {n for n, _ in NGAY_NGHI_2026}
    holidays = [{"holiday_date": n, "description": m} for n, m in NGAY_NGHI_2026]
    d = date(2026, 1, 1)
    while d <= date(2026, 12, 31):  # thêm mọi Chủ nhật, trừ ngày đã là lễ
        if d.weekday() == 6 and d.isoformat() not in ngay_le:
            holidays.append({"holiday_date": d.isoformat(), "description": "Chủ nhật"})
        d += timedelta(days=1)
    erp.tao(
        "Holiday List",
        {
            "holiday_list_name": TEN_LICH_NGHI,
            "from_date": "2026-01-01",
            "to_date": "2026-12-31",
            "holidays": sorted(holidays, key=lambda h: h["holiday_date"]),
        },
        khoa=TEN_LICH_NGHI,
    )


def tram_may(erp):
    gio_lam = [{"start_time": "08:00:00", "end_time": "17:00:00"}]
    for ten, _kw, chi_phi_gio in TRAM_MAY:
        erp.tao(
            "Workstation",
            {
                "workstation_name": ten,
                "hour_rate": chi_phi_gio,
                "production_capacity": 1,
                "holiday_list": TEN_LICH_NGHI,
                "working_hours": gio_lam,
            },
            khoa=ten,
        )


def cong_doan(erp):
    for ten, tram in CONG_DOAN:
        erp.tao("Operation", {"name": ten, "workstation": tram}, khoa=ten)


def bom(erp):
    uom_cua_item = {ma: uom for ma, _, _, uom, *_ in VAT_TU}
    for ma in ["CANH-01", "THAN-01", "LOCKER-6N"]:  # từ dưới lên
        dinh_muc = BOM[ma]
        da_co = erp.danh_sach("BOM", loc=[["item", "=", ma], ["docstatus", "<", 2]], truong=["name"])
        if da_co:
            print(f"[API] BOM của {ma} đã có ({da_co[0]['name']}), bỏ qua")
            continue
        doc = {
            "item": ma,
            "company": CONG_TY["ten"],
            "quantity": dinh_muc["so_luong"],
            "uom": uom_cua_item[ma],
            "currency": CONG_TY["tien_te"],
            "rm_cost_as_per": "Valuation Rate",
            "with_operations": 1,
            "is_active": 1,
            "is_default": 1,
            "items": [
                {"item_code": m, "qty": sl, "uom": uom_cua_item[m]}
                for m, sl in dinh_muc["vat_tu"]
            ],
            "operations": [
                {
                    "operation": op,
                    "workstation": dict(CONG_DOAN)[op],
                    "time_in_mins": phut,
                    "hour_rate": dict((t, c) for t, _, c in TRAM_MAY)[dict(CONG_DOAN)[op]],
                }
                for op, phut in dinh_muc["cong_doan"]
            ],
        }
        ten_bom = erp.tao("BOM", doc, khoa=None)
        erp.xac_nhan("BOM", ten_bom)


def doi_tac(erp):
    for ten, _vat_tu in NHA_CUNG_CAP:
        erp.tao("Supplier", {"supplier_name": ten, "supplier_type": "Company"}, khoa=ten)
    for ten, _dia_chi in KHACH_HANG:
        erp.tao("Customer", {"customer_name": ten, "customer_type": "Company"}, khoa=ten)


def gia_ban(erp):
    for ma, gia in GIA_BAN.items():
        da_co = erp.danh_sach(
            "Item Price",
            loc=[["item_code", "=", ma], ["price_list", "=", "Standard Selling"]],
            truong=["name"],
        )
        if da_co:
            print(f"[API] Giá bán của {ma} đã có, bỏ qua")
            continue
        erp.tao(
            "Item Price",
            {"item_code": ma, "price_list": "Standard Selling", "price_list_rate": gia},
            khoa=None,
        )


def main():
    erp = ERPNext()
    pb = erp.phien_ban()
    print(f"[API] ERPNext {pb.get('erpnext', {}).get('version')} · Frappe {pb.get('frappe', {}).get('version')}")

    if not erp.co_ton_tai("Company", CONG_TY["ten"]):
        print(f"!! Chưa có công ty '{CONG_TY['ten']}'. Chạy Setup Wizard trước.")
        sys.exit(1)
    viet_tat = erp.lay("Company", CONG_TY["ten"])["abbr"]

    buoc = [
        ("Đơn vị tính", lambda: don_vi_tinh(erp)),
        ("Nhóm vật tư", lambda: nhom_vat_tu(erp)),
        ("Cây kho", lambda: cay_kho(erp, viet_tat)),
        ("Vật tư", lambda: vat_tu(erp)),
        ("Lịch nghỉ", lambda: lich_nghi(erp)),
        ("Trạm máy", lambda: tram_may(erp)),
        ("Công đoạn", lambda: cong_doan(erp)),
        ("Định mức BOM", lambda: bom(erp)),
        ("Nhà cung cấp và khách hàng", lambda: doi_tac(erp)),
        ("Giá bán", lambda: gia_ban(erp)),
    ]
    for ten, ham in buoc:
        print(f"\n=== {ten} ===")
        try:
            ham()
        except LoiERP as e:
            print(f"!! Lỗi ở bước '{ten}':\n{e}")
            sys.exit(1)
    print("\nXong. Mở http://localhost:8080 để xem.")


if __name__ == "__main__":
    main()

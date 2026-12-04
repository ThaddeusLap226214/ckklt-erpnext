"""Nạp dữ liệu nền (master data) CKKLT vào ERPNext qua REST API — SỐ MỚI (bản 04/12/2026).

Chạy lại được nhiều lần: cái gì đã có thì bỏ qua. Cần biến môi trường ERP_URL, ERP_PASSWORD (xem erp_client.py).

    python -X utf8 scripts/1_ERPNext/nap_du_lieu.py
"""

import sys
from datetime import date, timedelta

import du_lieu_xuong as d
from erp_client import ERPNext, LoiERP

TEN_LICH_NGHI = "Lịch làm việc xưởng 2026"
TEN_CTY = d.CONG_TY["ten"]
UOM_CUA_ITEM = {}


def don_vi_tinh(erp):
    for ten, so_le in d.DON_VI_TINH:
        erp.tao("UOM", {"uom_name": ten, "must_be_whole_number": 0 if so_le else 1}, khoa=ten)


def nhom_vat_tu(erp):
    for ten, cha, la_nhom in d.NHOM_VAT_TU:
        erp.tao("Item Group", {"item_group_name": ten, "parent_item_group": cha, "is_group": la_nhom}, khoa=ten)


def cay_kho(erp, viet_tat):
    for ten in d.KHO:
        erp.tao("Warehouse", {"warehouse_name": ten, "company": TEN_CTY, "is_group": 0}, khoa=f"{ten} - {viet_tat}")


def _item(erp, ma, ten, nhom, uom, **them):
    UOM_CUA_ITEM[ma] = uom
    doc = {
        "item_code": ma, "item_name": ten, "item_group": nhom, "stock_uom": uom,
        "is_stock_item": 1, "include_item_in_manufacturing": 1,
    }
    doc.update(them)
    erp.tao("Item", doc, khoa=ma)


def vat_tu(erp):
    for ma, ten, nhom, uom, don_gia, _ghi_chu in d.VAT_TU:
        _item(erp, ma, ten, nhom, uom, is_purchase_item=1, is_sales_item=0, valuation_rate=don_gia,
              default_material_request_type="Purchase")
    for ma, ten, nhom, uom in d.BAN_THANH_PHAM:
        _item(erp, ma, ten, nhom, uom, is_purchase_item=0, is_sales_item=0,
              default_material_request_type="Manufacture")
    for ma, ten, _kich_thuoc, _gia, che_do in d.MAU_TU:
        _item(erp, ma, f"{ten} ({ma})", "Thành phẩm", "Cái", is_purchase_item=0, is_sales_item=1,
              default_material_request_type="Manufacture", description=f"{ten}; {_kich_thuoc} mm; {che_do}")


def lich_nghi(erp):
    if erp.co_ton_tai("Holiday List", TEN_LICH_NGHI):
        print(f"[API] Holiday List '{TEN_LICH_NGHI}' đã có, bỏ qua")
        return
    ngay_le = {n for n, _ in d.NGAY_NGHI_2026}
    holidays = [{"holiday_date": n, "description": m} for n, m in d.NGAY_NGHI_2026]
    x = date(2026, 1, 1)
    while x <= date(2026, 12, 31):  # mọi Chủ nhật, trừ ngày đã là lễ
        if x.weekday() == 6 and x.isoformat() not in ngay_le:
            holidays.append({"holiday_date": x.isoformat(), "description": "Chủ nhật"})
        x += timedelta(days=1)
    erp.tao("Holiday List", {
        "holiday_list_name": TEN_LICH_NGHI, "from_date": "2026-01-01", "to_date": "2026-12-31",
        "holidays": sorted(holidays, key=lambda h: h["holiday_date"]),
    }, khoa=TEN_LICH_NGHI)


def thanh_phan_chi_phi(erp):
    for ten in d.THANH_PHAN_TRAM:
        erp.tao("Workstation Operating Component", {"component_name": ten}, khoa=ten)


def tram_may(erp):
    chi_phi = d.chi_phi_gio_tram()
    for t in d.TRAM:
        ma, ten, so_may, co_ca2 = t[0], t[1], t[2], t[3]
        # ca 1 07:30–16:30; trạm chạy ca 2 bán phần thì ca 2 nối liền ca 1 (16:30–22:00) nên gộp một khung 07:30–22:00
        gio_lam = [{"start_time": "07:30:00", "end_time": "22:00:00" if co_ca2 else "16:30:00"}]
        erp.tao("Workstation", {
            "workstation_name": ten,
            "production_capacity": so_may,
            "holiday_list": TEN_LICH_NGHI,
            "working_hours": gio_lam,
            "workstation_costs": [
                {"operating_component": tp, "operating_cost": gia}
                for tp, gia in chi_phi[ma]["gio"].items()
            ],
            "description": f"{so_may} máy; chi phí giờ máy chia theo phương án C (K7 mục 6, H1); số: Giả định D4",
        }, khoa=ten)


def cong_doan(erp):
    ten_tram = {t[0]: t[1] for t in d.TRAM}
    for ten, ma in d.CONG_DOAN:
        erp.tao("Operation", {"name": ten, "workstation": ten_tram[ma]}, khoa=ten)


def bom(erp):
    ten_tram = {t[0]: t[1] for t in d.TRAM}
    cd_tram = {ten: ten_tram[ma] for ten, ma in d.CONG_DOAN}
    for ma in ["CANH-01", "THAN-01", "LOCKER-6N"]:  # từ dưới lên
        dm = d.BOM[ma]
        da_co = erp.danh_sach("BOM", loc=[["item", "=", ma], ["docstatus", "<", 2]], truong=["name"])
        if da_co:
            print(f"[API] BOM của {ma} đã có ({da_co[0]['name']}), bỏ qua")
            continue
        doc = {
            "item": ma, "company": TEN_CTY, "quantity": dm["so_luong"], "uom": UOM_CUA_ITEM[ma],
            "currency": d.CONG_TY["tien_te"], "rm_cost_as_per": "Valuation Rate",
            "with_operations": 1, "is_active": 1, "is_default": 1,
            "items": [{"item_code": m, "qty": sl, "uom": UOM_CUA_ITEM[m]} for m, sl in dm["vat_tu"]],
            "operations": [
                {"operation": op, "workstation": cd_tram[op], "time_in_mins": phut}
                for op, phut in dm["cong_doan"]
            ],
        }
        ten_bom = erp.tao("BOM", doc, khoa=None)
        erp.xac_nhan("BOM", ten_bom)


def doi_tac(erp):
    for ten in d.NHOM_KHACH:
        erp.tao("Customer Group", {"customer_group_name": ten, "parent_customer_group": "All Customer Groups",
                                   "is_group": 0}, khoa=ten)
    for ten, _nhom in d.NHA_CUNG_CAP:
        erp.tao("Supplier", {"supplier_name": ten, "supplier_type": "Company", "supplier_group": "Raw Material"},
                khoa=ten)
    for ten, nhom in d.KHACH_HANG:
        erp.tao("Customer", {"customer_name": ten, "customer_type": "Company", "customer_group": nhom}, khoa=ten)


def gia_ban(erp):
    erp.tao("Price List", {"price_list_name": d.BANG_GIA_BAN, "currency": d.CONG_TY["tien_te"],
                           "selling": 1, "enabled": 1}, khoa=d.BANG_GIA_BAN)
    for ma, _ten, _kt, gia, _cd in d.MAU_TU:
        da_co = erp.danh_sach("Item Price", loc=[["item_code", "=", ma], ["price_list", "=", d.BANG_GIA_BAN]],
                              truong=["name"])
        if da_co:
            print(f"[API] Giá bán của {ma} đã có, bỏ qua")
            continue
        erp.tao("Item Price", {"item_code": ma, "price_list": d.BANG_GIA_BAN, "price_list_rate": gia,
                               "selling": 1, "currency": d.CONG_TY["tien_te"]}, khoa=None)


def main():
    erp = ERPNext()
    pb = erp.phien_ban()
    print(f"[API] ERPNext {pb.get('erpnext', {}).get('version')} · Frappe {pb.get('frappe', {}).get('version')}")
    if not erp.co_ton_tai("Company", TEN_CTY):
        print(f"!! Chưa có công ty '{TEN_CTY}'. Chạy chay_setup_wizard.py trước.")
        sys.exit(1)
    viet_tat = erp.lay("Company", TEN_CTY)["abbr"]
    for ma, ten, nhom, uom in d.BAN_THANH_PHAM:
        UOM_CUA_ITEM[ma] = uom
    for ma, _ten, nhom, uom, *_ in d.VAT_TU:
        UOM_CUA_ITEM[ma] = uom
    UOM_CUA_ITEM.update({m[0]: "Cái" for m in d.MAU_TU})

    buoc = [
        ("Đơn vị tính", lambda: don_vi_tinh(erp)),
        ("Nhóm vật tư", lambda: nhom_vat_tu(erp)),
        ("Cây kho", lambda: cay_kho(erp, viet_tat)),
        ("Vật tư, bán thành phẩm, 7 mẫu tủ", lambda: vat_tu(erp)),
        ("Lịch nghỉ 2026", lambda: lich_nghi(erp)),
        ("Thành phần chi phí giờ máy", lambda: thanh_phan_chi_phi(erp)),
        ("Trạm máy (có Workstation Cost)", lambda: tram_may(erp)),
        ("Công đoạn", lambda: cong_doan(erp)),
        ("Định mức BOM 3 cấp LOCKER-6N", lambda: bom(erp)),
        ("Nhóm khách, nhà cung cấp, khách hàng mẫu", lambda: doi_tac(erp)),
        ("Bảng giá Niêm yết + Item Price", lambda: gia_ban(erp)),
    ]
    for ten, ham in buoc:
        print(f"\n=== {ten} ===")
        try:
            ham()
        except LoiERP as e:
            print(f"!! Lỗi ở bước '{ten}':\n{e}")
            sys.exit(1)
    print("\nXong nạp dữ liệu nền. Kiểm bằng: python -X utf8 scripts/1_ERPNext/kiem_tra_bom.py")


if __name__ == "__main__":
    main()

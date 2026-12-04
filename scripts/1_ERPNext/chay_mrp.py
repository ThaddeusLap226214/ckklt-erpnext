"""Chạy trọn vòng đời MRP cho đơn 100 tủ locker, giao sau 45 ngày.

Script đi đúng đường mà người dùng bấm trên giao diện: mỗi nút trên form gọi một hàm
Python của chính tài liệu đó, nên ở đây dùng `run_doc_method` để gọi cùng những hàm ấy.

    python scripts/chay_mrp.py
"""

import json
from datetime import date, timedelta

from du_lieu_xuong import CONG_TY, GIA_BAN, KHACH_HANG
from erp_client import ERPNext

SO_LUONG = 100
HOM_NAY = date.today()
NGAY_GIAO = HOM_NAY + timedelta(days=45)


def chay_ham_tai_lieu(erp, doctype, ten, ham, tham_so=None):
    """Gọi một hàm của tài liệu — đúng thứ mà nút bấm trên giao diện gọi."""
    print(f"[API] {doctype} {ten} → {ham}()")
    return erp.goi_ham(
        "run_doc_method",
        {"dt": doctype, "dn": ten, "method": ham, "args": json.dumps(tham_so or {})},
    )


def don_ban_hang(erp, kho_thanh_pham):
    print("\n=== ① Sales Order (đơn bán hàng) ===")
    ten = erp.tao(
        "Sales Order",
        {
            "customer": KHACH_HANG[0][0],
            "company": CONG_TY["ten"],
            "currency": CONG_TY["tien_te"],
            "conversion_rate": 1,
            "transaction_date": HOM_NAY.isoformat(),
            "delivery_date": NGAY_GIAO.isoformat(),
            "items": [
                {
                    "item_code": "LOCKER-6N",
                    "qty": SO_LUONG,
                    "rate": GIA_BAN["LOCKER-6N"],
                    "delivery_date": NGAY_GIAO.isoformat(),
                    "warehouse": kho_thanh_pham,
                }
            ],
        },
    )
    erp.xac_nhan("Sales Order", ten)
    return ten


def ke_hoach_san_xuat(erp, don_hang, viet_tat):
    print("\n=== ② Production Plan (kế hoạch sản xuất) — nơi MRP chạy ===")
    so = erp.lay("Sales Order", don_hang)
    dong_so = so["items"][0]
    bom_tp = erp.danh_sach(
        "BOM", loc=[["item", "=", "LOCKER-6N"], ["is_default", "=", 1]], truong=["name"]
    )[0]["name"]

    # Production Plan bắt buộc có sẵn danh sách thành phẩm (po_items) ngay khi tạo,
    # nên điền thẳng thay vì bấm nút "Get Items" sau.
    ten = erp.tao(
        "Production Plan",
        {
            "company": CONG_TY["ten"],
            "posting_date": HOM_NAY.isoformat(),
            "get_items_from": "Sales Order",
            # Kho đích của bán thành phẩm — bắt buộc khi nổ BOM ra cấp dưới
            "sub_assembly_warehouse": f"Kho bán thành phẩm - {viet_tat}",
            "sales_orders": [{"sales_order": don_hang}],
            "po_items": [
                {
                    "item_code": "LOCKER-6N",
                    "bom_no": bom_tp,
                    "planned_qty": SO_LUONG,
                    "stock_uom": "Cái",
                    "planned_start_date": f"{HOM_NAY.isoformat()} 08:00:00",
                    "warehouse": f"Kho thành phẩm - {viet_tat}",
                    "sales_order": don_hang,
                    "sales_order_item": dong_so["name"],
                }
            ],
        },
    )
    # Nút "Get Sub Assembly Items" → nổ BOM ra bán thành phẩm (THAN-01, CANH-01).
    # Hàm chỉ sửa tài liệu trong bộ nhớ và trả về ở khóa "docs"; trên giao diện người dùng
    # phải bấm Save sau đó, nên ở đây phải tự lưu lại.
    kq = chay_ham_tai_lieu(erp, "Production Plan", ten, "get_sub_assembly_items")
    dong = (kq.get("docs") or [{}])[0].get("sub_assembly_items", [])
    for r in dong:
        print(f"    Bán thành phẩm cần làm: {r['production_item']} × {r['qty']}")
    if dong:
        erp.cap_nhat(
            "Production Plan",
            ten,
            {"sub_assembly_items": [{k: v for k, v in r.items() if not k.startswith("__")} for r in dong]},
        )
    erp.xac_nhan("Production Plan", ten)
    return ten


def yeu_cau_mua(erp, ke_hoach):
    print("\n=== ③ Material Request (yêu cầu mua vật tư) ===")
    chay_ham_tai_lieu(erp, "Production Plan", ke_hoach, "make_material_request")
    ds = erp.danh_sach(
        "Material Request",
        loc=[["Material Request Item", "production_plan", "=", ke_hoach]],
        truong=["name", "material_request_type"],
    )
    for mr in ds:
        print(f"    Material Request {mr['name']} ({mr['material_request_type']})")
    return [mr["name"] for mr in ds]


def lenh_san_xuat(erp, ke_hoach):
    print("\n=== ⑥ Work Order (lệnh sản xuất) ===")
    chay_ham_tai_lieu(erp, "Production Plan", ke_hoach, "make_work_order")
    ds = erp.danh_sach(
        "Work Order",
        loc=[["production_plan", "=", ke_hoach]],
        truong=["name", "production_item", "qty", "status"],
    )
    for wo in ds:
        print(f"    Work Order {wo['name']}: {wo['production_item']} × {wo['qty']} ({wo['status']})")
    return ds


def main():
    erp = ERPNext()
    viet_tat = erp.lay("Company", CONG_TY["ten"])["abbr"]
    kho_tp = f"Kho thành phẩm - {viet_tat}"

    so = don_ban_hang(erp, kho_tp)
    pp = ke_hoach_san_xuat(erp, so, viet_tat)
    yeu_cau_mua(erp, pp)
    lenh_san_xuat(erp, pp)

    print("\nXem trên giao diện:")
    print(f"  Đơn bán hàng:      http://localhost:8080/app/sales-order/{so}")
    print(f"  Kế hoạch sản xuất: http://localhost:8080/app/production-plan/{pp}")
    print("  Lệnh sản xuất:     http://localhost:8080/app/work-order")
    print("  Phiếu công đoạn:   http://localhost:8080/app/job-card")


if __name__ == "__main__":
    main()

"""Chuỗi mua hàng: Material Request → Purchase Order → Purchase Receipt.

Vật tư được tách theo nhà cung cấp phụ trách (khai trong du_lieu_xuong.NHA_CUNG_CAP),
giống thực tế: mỗi nhà cung cấp một đơn đặt hàng riêng.

    python scripts/mua_hang.py
"""

from datetime import date, timedelta

from du_lieu_xuong import CONG_TY, NHA_CUNG_CAP, VAT_TU
from erp_client import ERPNext

GIA_VON = {ma: gia for ma, _, _, _, gia, *_ in VAT_TU}
NCC_CUA_VAT_TU = {ma: ncc for ncc, ds in NHA_CUNG_CAP for ma in ds}


def main():
    erp = ERPNext()
    viet_tat = erp.lay("Company", CONG_TY["ten"])["abbr"]
    kho_nvl = f"Kho nguyên vật liệu - {viet_tat}"
    ngay_nhan = (date.today() + timedelta(days=7)).isoformat()

    # --- ③ Material Request: xác nhận yêu cầu mua do MRP sinh ra ---
    print("\n=== ③ Material Request (yêu cầu mua vật tư) ===")
    yeu_cau = erp.danh_sach("Material Request", loc=[["docstatus", "=", 0]], truong=["name"])
    for mr in yeu_cau:
        erp.xac_nhan("Material Request", mr["name"])
    ten_mr = yeu_cau[0]["name"] if yeu_cau else erp.danh_sach(
        "Material Request", loc=[["docstatus", "=", 1]], truong=["name"]
    )[0]["name"]
    mr = erp.lay("Material Request", ten_mr)

    # Gom vật tư theo nhà cung cấp
    theo_ncc = {}
    for dong in mr["items"]:
        ncc = NCC_CUA_VAT_TU[dong["item_code"]]
        theo_ncc.setdefault(ncc, []).append(dong)

    # --- ④ Purchase Order: mỗi nhà cung cấp một đơn ---
    print("\n=== ④ Purchase Order (đơn đặt hàng nhà cung cấp) ===")
    don_mua = []
    for ncc, dong_hang in theo_ncc.items():
        ten_po = erp.tao(
            "Purchase Order",
            {
                "supplier": ncc,
                "company": CONG_TY["ten"],
                "currency": CONG_TY["tien_te"],
                "conversion_rate": 1,
                "transaction_date": date.today().isoformat(),
                "schedule_date": ngay_nhan,
                "items": [
                    {
                        "item_code": d["item_code"],
                        "qty": d["qty"],
                        "uom": d["uom"],
                        "conversion_factor": d.get("conversion_factor", 1),
                        "rate": GIA_VON[d["item_code"]] * d.get("conversion_factor", 1),
                        "schedule_date": ngay_nhan,
                        "warehouse": kho_nvl,
                        "material_request": ten_mr,
                        "material_request_item": d["name"],
                    }
                    for d in dong_hang
                ],
            },
        )
        erp.xac_nhan("Purchase Order", ten_po)
        po = erp.lay("Purchase Order", ten_po)
        print(f"    {ten_po} — {ncc}: {len(po['items'])} dòng, tổng {po['grand_total']:,.0f} đ")
        don_mua.append(ten_po)

    # --- ⑤ Purchase Receipt: hàng về kho ---
    print("\n=== ⑤ Purchase Receipt (phiếu nhập kho) ===")
    for ten_po in don_mua:
        po = erp.lay("Purchase Order", ten_po)
        ten_pr = erp.tao(
            "Purchase Receipt",
            {
                "supplier": po["supplier"],
                "company": CONG_TY["ten"],
                "currency": CONG_TY["tien_te"],
                "conversion_rate": 1,
                "posting_date": date.today().isoformat(),
                "items": [
                    {
                        "item_code": d["item_code"],
                        "qty": d["qty"],
                        "uom": d["uom"],
                        "conversion_factor": d["conversion_factor"],
                        "rate": d["rate"],
                        "warehouse": kho_nvl,
                        "purchase_order": ten_po,
                        "purchase_order_item": d["name"],
                    }
                    for d in po["items"]
                ],
            },
        )
        erp.xac_nhan("Purchase Receipt", ten_pr)
        print(f"    {ten_pr} ← {ten_po}")

    # --- Tồn kho sau khi nhập ---
    print("\n=== Tồn kho nguyên vật liệu sau khi nhập ===")
    for b in erp.danh_sach(
        "Bin",
        loc=[["warehouse", "=", kho_nvl]],
        truong=["item_code", "actual_qty", "stock_uom", "valuation_rate"],
        gioi_han=50,
    ):
        print(f"    {b['item_code']:14s} {b['actual_qty']:>10.2f} {b['stock_uom']:4s}"
              f" | giá vốn {b['valuation_rate']:>10,.0f} đ")


if __name__ == "__main__":
    main()

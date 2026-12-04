"""Kiểm BOM LOCKER-6N: nổ 100 tủ ra bao nhiêu cánh, thép; total_cost so với tài liệu. Chỉ đọc (không ghi DB).

    python -X utf8 scripts/1_ERPNext/kiem_tra_bom.py
"""

import du_lieu_xuong as d
from erp_client import ERPNext

TEN_CTY = d.CONG_TY["ten"]


def main():
    erp = ERPNext()
    ds = erp.danh_sach("BOM", loc=[["item", "=", "LOCKER-6N"], ["docstatus", "=", 1]],
                       truong=["name", "raw_material_cost", "operating_cost", "total_cost", "is_default"])
    b = ds[0]
    print(f"BOM: {b['name']}  vật tư {b['raw_material_cost']:,.0f}  chuyển đổi {b['operating_cost']:,.0f}  total_cost {b['total_cost']:,.0f}")

    # BOM Explorer: cấp 1 của 100 tủ (fetch_exploded=0), và nổ hết tới vật tư (fetch_exploded=1)
    cap1 = erp.goi_ham("erpnext.manufacturing.doctype.bom.bom.get_bom_items",
                       {"bom": b["name"], "company": TEN_CTY, "qty": 100, "fetch_exploded": 0})["message"]
    print("\n100 tủ LOCKER-6N, cấp 1 (BOM Explorer):")
    for r in cap1:
        print(f"  {r['item_code']:<14} {r['qty']:>10,.3f} {r.get('stock_uom', '')}  bom_no={r.get('bom_no')}")
    canh = next(r["qty"] for r in cap1 if r["item_code"] == "CANH-01")
    print(f"  => CANH-01 = {canh:g} (kỳ vọng 600)  {'ĐẠT' if canh == 600 else 'KHÔNG ĐẠT'}")

    nổ = erp.goi_ham("erpnext.manufacturing.doctype.bom.bom.get_bom_items",
                     {"bom": b["name"], "company": TEN_CTY, "qty": 100, "fetch_exploded": 1})["message"]
    print("\n100 tủ nổ hết tới vật tư:")
    for r in nổ:
        print(f"  {r['item_code']:<14} {r['qty']:>12,.3f}")
    thep = next(r["qty"] for r in nổ if r["item_code"] == "NVL-THEP-06")
    print(f"  => thép {thep:,.3f} kg = {thep / 100:.4f} kg/tủ (tài liệu: 22,57 kg/tủ)")

    # raw_material_cost của BOM cha đã gồm giá thành (cả công đoạn) của cụm con, nên tách lại: vật tư = Σ nổ hết × đơn giá
    tong = b["total_cost"]
    vt = sum(r["qty"] * r["rate"] for r in nổ) / 100
    cd = tong - vt
    print("\nSo với tài liệu (chỉ ghi lệch, không sửa số nguồn):")
    print(f"  vật tư BOM {vt:,.0f}  | tài liệu {d.VAT_TU_6N_TAI_LIEU:,}  | lệch {vt - d.VAT_TU_6N_TAI_LIEU:+,.0f}")
    print(f"  chuyển đổi BOM {cd:,.0f}  | tài liệu 883.740 (gồm cả bán hàng, văn phòng)")
    print(f"  giá thành BOM {tong:,.0f}  | tài liệu {d.VAT_TU_6N_TAI_LIEU + d.CHI_PHI_CHUYEN_DOI_6N_TAI_LIEU:,}"
          f"  | lệch {tong - d.VAT_TU_6N_TAI_LIEU - d.CHI_PHI_CHUYEN_DOI_6N_TAI_LIEU:+,.0f}")


if __name__ == "__main__":
    main()

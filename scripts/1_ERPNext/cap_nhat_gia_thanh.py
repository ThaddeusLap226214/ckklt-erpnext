"""K7 bước 1: đối chiếu giá thành 6N trong ERPNext với thiết kế rồi ghi hai phụ phí lên Item (chạy lại được).

Phương án C của H1 (K7 mục 6):
  giá thành sản xuất (BOM.total_cost)  = vật tư + chi phí giờ trạm, vào giá tồn kho
  giá thành đầy đủ = sản xuất + phụ phí ngoài sản xuất + phụ phí công suất chưa dùng, chỉ dùng cho báo giá / lãi
Hai phụ phí tính lại từ chính số liệu nạp (du_lieu_xuong.py), theo cùng cách chia D4, D5:
  ngoài sản xuất / tủ = Σ chi phí tháng ngoài sản xuất ÷ 1.300 tủ/tháng
  công suất chưa dùng / tủ = (Σ chi phí tháng của trạm ÷ 1.300) − chi phí chuyển đổi 6N trong BOM
    (thiết kế chia theo NĂNG LỰC 1.300 tủ/tháng — K7 mục 2 C2 — còn BOM chỉ tính phút thật của 6N tại trạm)

    python -X utf8 scripts/1_ERPNext/cap_nhat_gia_thanh.py
"""

import du_lieu_xuong as d
from erp_client import ERPNext

TEN_CTY = d.CONG_TY["ten"]
MA = "LOCKER-6N"


def tinh_phu_phi(chuyen_doi_bom):
    tong_sx_thang = sum(sum(v["thang_tr"].values()) for v in d.chi_phi_gio_tram().values()) * 1e6
    ngoai_sx = sum(d.CHI_PHI_NGOAI_SX_TR.values()) * 1e6 / d.SO_TU_THANG_NANG_LUC
    cong_suat = tong_sx_thang / d.SO_TU_THANG_NANG_LUC - chuyen_doi_bom
    return round(ngoai_sx), round(cong_suat)


def main():
    erp = ERPNext()
    b = erp.danh_sach("BOM", loc=[["item", "=", MA], ["docstatus", "=", 1], ["is_default", "=", 1]],
                      truong=["name", "total_cost"])[0]
    no = erp.goi_ham("erpnext.manufacturing.doctype.bom.bom.get_bom_items",
                     {"bom": b["name"], "company": TEN_CTY, "qty": 100, "fetch_exploded": 1})["message"]
    vat_tu = sum(r["qty"] * r["rate"] for r in no) / 100
    chuyen_doi = b["total_cost"] - vat_tu
    ngoai_sx, cong_suat = tinh_phu_phi(chuyen_doi)

    erp.cap_nhat("Item", MA, {"ckklt_phu_phi_ngoai_sx": ngoai_sx, "ckklt_phu_phi_cong_suat": cong_suat})
    erp.goi_ham("ckklt.gia_thanh.cap_nhat_tat_ca")
    it = erp.lay("Item", MA)

    tai_lieu = d.VAT_TU_6N_TAI_LIEU + d.CHI_PHI_CHUYEN_DOI_6N_TAI_LIEU
    print(f"\nGiá thành {MA} (đ/tủ)")
    print(f"  vật tư                        {vat_tu:>12,.0f}   (tài liệu {d.VAT_TU_6N_TAI_LIEU:,}, lệch {vat_tu - d.VAT_TU_6N_TAI_LIEU:+,.0f})")
    print(f"  chuyển đổi tại xưởng (BOM)    {chuyen_doi:>12,.0f}")
    print(f"  = giá thành SẢN XUẤT (BOM)    {b['total_cost']:>12,.0f}   -> giá tồn kho")
    print(f"  + phụ phí ngoài sản xuất      {ngoai_sx:>12,.0f}")
    print(f"  + phụ phí công suất chưa dùng {cong_suat:>12,.0f}")
    print(f"  = giá thành ĐẦY ĐỦ (Item)     {it['ckklt_gia_thanh_day_du']:>12,.0f}   -> báo giá, lãi dự kiến, lãi thực")
    print(f"  tài liệu K7 (1.055.544 + 883.740) {tai_lieu:>8,}   lệch {it['ckklt_gia_thanh_day_du'] - tai_lieu:+,.0f} đ/tủ")


if __name__ == "__main__":
    main()

"""K7 — dữ liệu không vào fixtures: BOM 1K (mẫu thứ 7), quy cách 7 mẫu, phụ phí giá thành đầy đủ cho cả 7 mẫu.

Phụ phí (phương án C của H1, K7 mục 6, điểm 3: phụ phí theo giờ sản xuất của tủ):
  hệ số h = tổng phút công đoạn của tủ (thân + cánh + tủ, đọc từ BOM trên site) ÷ tổng phút của 6N
  phụ phí ngoài sản xuất  = h × Σ chi phí tháng ngoài sản xuất ÷ 1.300 tủ
  phụ phí công suất chưa dùng = h × Σ chi phí tháng của các trạm ÷ 1.300 tủ − chi phí chuyển đổi tủ đó trong BOM
Với 6N h = 1: ra đúng 248.357 và 203.629 như cap_nhat_gia_thanh.py (04/12).
Chạy lại được. Giá thành chuẩn (09/12): mọi BOM tính vật tư theo bảng giá mua "Standard Buying" (không theo giá tồn Bin) để BOM Update Tool không làm giá tụt.
Cần chạy trước: k2_du_lieu.py (BOM 6 mẫu), k7_cau_hinh.py (Custom Field).
    python -X utf8 scripts/1_ERPNext/trien_khai/k7_du_lieu.py
"""

import _moi_truong

_moi_truong.nap_env()

import du_lieu_xuong as d  # noqa: E402
import k2_du_lieu as k2  # noqa: E402
from erp_client import ERPNext  # noqa: E402

TEN_CTY = d.CONG_TY["ten"]
MA_6N = "LOCKER-6N"
MAU_7 = ["LOCKER-6N", "LOCKER-4N", "LOCKER-3N", "LOCKER-6V", "LOCKER-1T", "LOCKER-2K", "LOCKER-1K"]

# DinhMuc_CongDoan_7Mau.md mục 2.7 (vật tư) và mục 3 (phút); lô ngày 12 = Giả định K7 (2K lô 11, tổng phút 1K thấp hơn 2K chút)
MAU_1K = dict(stt="07", ten="quần áo 1 khoang", canh="350×1810", n=1, thep_than=16.281, thep_canh=3.440, day_han=0.019,
              ban_le=3, dinh=8, bot=1.05, suot=1, nep=30,
              phut=dict(CAT=1.0, DOT=9.8, CHAN=13.2, HANDIEM=10.0, MIG=13.4, MAI=4.6, PHOSPHAT=5.0, SON=14.9, LO=7.5, LAP=20.5))
LO_1K = 12

QUY_CACH = {  # DinhMuc_CongDoan_7Mau.md mục 2 (kích thước bao, thép 0,6 mm) và SanPham_ChiTiet.md (hình thức)
    "LOCKER-6N": ("378×450×1830", "Làm sẵn"), "LOCKER-4N": ("378×450×1830", "Làm sẵn"), "LOCKER-3N": ("378×450×1830", "Làm sẵn"),
    "LOCKER-6V": ("378×450×1830", "Làm sẵn"), "LOCKER-1T": ("300×600×1200", "Làm sẵn"),
    "LOCKER-2K": ("378×457×1830", "Theo đơn"), "LOCKER-1K": ("378×457×1830", "Theo đơn"),
}


def bom_1k(erp):
    k2.MAU["LOCKER-1K"] = MAU_1K
    k2.LO_NGAY["LOCKER-1K"] = LO_1K
    k2.vat_tu_moi(erp)
    k2.bom_nam_mau(erp)
    ten = erp.danh_sach("BOM", loc=[["item", "=", "LOCKER-1K"], ["docstatus", "=", 1], ["is_default", "=", 1]], truong=["name"])[0]["name"]
    if not erp.lay("Item", "LOCKER-1K").get("default_bom"):
        erp.cap_nhat("Item", "LOCKER-1K", {"default_bom": ten})
    print(f"[API] BOM mặc định của LOCKER-1K: {ten}")


BANG_GIA_MUA = "Standard Buying"
GIA_SUOT_TREO = 12000  # G38: DinhMuc_CongDoan_7Mau.md; chưa từng mua nên K4 chưa nạp giá


def gia_thanh_chuan(erp):
    """Giá vật tư trên BOM lấy theo bảng giá mua chuẩn, không theo trung bình Bin mọi kho (gốc lỗi L13: Bin.stock_value chưa đủ vì
    Repost Item Valuation đang chờ → giá tụt 31–40% khi bấm BOM Update Tool). Chạy lại được."""
    if not erp.danh_sach("Item Price", loc=[["price_list", "=", BANG_GIA_MUA], ["item_code", "=", "NVL-SUOTTREO"]], truong=["name"]):
        erp.tao("Item Price", {"doctype": "Item Price", "item_code": "NVL-SUOTTREO", "price_list": BANG_GIA_MUA, "buying": 1,
                               "price_list_rate": GIA_SUOT_TREO, "uom": "Cái", "currency": "VND", "valid_from": "2026-10-01"},
                khoa=None)
    for truong, gia_tri in (("rm_cost_as_per", "Price List"), ("buying_price_list", BANG_GIA_MUA)):
        ten = f"BOM-{truong}-default"
        erp.tao("Property Setter", {"doctype": "Property Setter", "name": ten, "doc_type": "BOM", "doctype_or_field": "DocField",
                                    "field_name": truong, "property": "default", "property_type": "Text", "value": gia_tri,
                                    "module": "CKKLT"}, khoa=ten)
    for b in erp.danh_sach("BOM", loc=[["docstatus", "=", 1]], truong=["name", "rm_cost_as_per", "buying_price_list"], gioi_han=500):
        if b["rm_cost_as_per"] != "Price List" or b["buying_price_list"] != BANG_GIA_MUA:
            erp.cap_nhat("BOM", b["name"], {"rm_cost_as_per": "Price List", "buying_price_list": BANG_GIA_MUA})


def quy_cach(erp):
    for ma, (kt, ht) in QUY_CACH.items():
        it = erp.lay("Item", ma)
        if it.get("ckklt_kich_thuoc") != kt or it.get("ckklt_hinh_thuc_sx") != ht or it.get("ckklt_do_day_thep") != 0.6:
            erp.cap_nhat("Item", ma, {"ckklt_kich_thuoc": kt, "ckklt_do_day_thep": 0.6, "ckklt_hinh_thuc_sx": ht})


def tong_phut(erp, bom, cache):
    """Phút công đoạn của MỘT tủ (hoặc một cụm) = Σ phút BOM ÷ cỡ lô + Σ số lượng × phút cụm con."""
    if bom in cache:
        return cache[bom]
    doc = erp.lay("BOM", bom)
    phut = sum(o["time_in_mins"] / (o.get("batch_size") or 1) for o in doc.get("operations", []))
    for it in doc["items"]:
        if it.get("bom_no"):
            phut += it["qty"] * tong_phut(erp, it["bom_no"], cache)
    cache[bom] = phut
    return phut


def phu_phi(erp):
    tong_sx = sum(sum(v["thang_tr"].values()) for v in d.chi_phi_gio_tram().values()) * 1e6 / d.SO_TU_THANG_NANG_LUC
    ngoai_sx_6n = sum(d.CHI_PHI_NGOAI_SX_TR.values()) * 1e6 / d.SO_TU_THANG_NANG_LUC
    cache = {}
    ket_qua = {}
    for ma in MAU_7:
        bom = erp.lay("Item", ma)["default_bom"]
        ket_qua[ma] = {"bom": bom, "phut": tong_phut(erp, bom, cache)}
    phut_6n = ket_qua[MA_6N]["phut"]
    for ma, r in ket_qua.items():
        no = erp.goi_ham("erpnext.manufacturing.doctype.bom.bom.get_bom_items",
                         {"bom": r["bom"], "company": TEN_CTY, "qty": 100, "fetch_exploded": 1})["message"]
        vat_tu = sum(x["qty"] * x["rate"] for x in no) / 100
        san_xuat = erp.lay("BOM", r["bom"])["total_cost"]
        h = r["phut"] / phut_6n
        r.update(h=h, vat_tu=vat_tu, san_xuat=san_xuat, chuyen_doi=san_xuat - vat_tu,
                 ngoai_sx=round(h * ngoai_sx_6n), cong_suat=round(h * tong_sx - (san_xuat - vat_tu)))
        erp.cap_nhat("Item", ma, {"ckklt_phu_phi_ngoai_sx": r["ngoai_sx"], "ckklt_phu_phi_cong_suat": r["cong_suat"]})
    erp.goi_ham("ckklt.gia_thanh.cap_nhat_tat_ca")
    print(f"\n{'Mẫu':10} {'phút':>7} {'h':>6} {'vật tư':>10} {'chuyển đổi':>11} {'SX':>10} {'ngoài SX':>9} {'công suất':>10} {'đầy đủ':>10}")
    for ma, r in ket_qua.items():
        day_du = erp.lay("Item", ma)["ckklt_gia_thanh_day_du"]
        r["day_du"] = day_du
        print(f"{ma:10} {r['phut']:7.1f} {r['h']:6.3f} {r['vat_tu']:10,.0f} {r['chuyen_doi']:11,.0f} {r['san_xuat']:10,.0f} "
              f"{r['ngoai_sx']:9,.0f} {r['cong_suat']:10,.0f} {day_du:10,.0f}")
    return ket_qua


def main():
    erp = ERPNext()
    print("\n=== BOM mẫu thứ 7: LOCKER-1K ===")
    bom_1k(erp)
    print("\n=== Quy cách 7 mẫu ===")
    quy_cach(erp)
    print("\n=== Phụ phí giá thành đầy đủ cho 7 mẫu ===")
    phu_phi(erp)
    print("\nXong K7 dữ liệu.")


if __name__ == "__main__":
    main()

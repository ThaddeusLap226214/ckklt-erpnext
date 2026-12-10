"""K9 — dữ liệu không vào fixtures: mã MISA (`Item.ckklt_ma_misa`) cho mọi mặt hàng có dòng trong phiếu kho, hóa đơn mua, hóa đơn bán.

Giả định G-K9-3 (mã hàng: MS-<mã vật tư>; mã khách KH-<tên không dấu>, mã NCC NCC-<tên không dấu>): kế toán chưa đưa danh mục mã MISA thật nên mã thử = "MS-" + mã vật tư của hệ thống. Khi có danh mục thật (K3.C1.2),
kế toán ghi đè từng mã ở form Item; báo cáo K9 đọc thẳng ô này, không đổi gì.
Chạy lại được (chỉ điền ô đang trống).
    python -X utf8 scripts/1_ERPNext/trien_khai/k9_du_lieu.py
"""

import re
import unicodedata

import _moi_truong

_moi_truong.nap_env()

from erp_client import ERPNext  # noqa: E402


def ma_doi_tuong(tien_to, ten):
    t = re.sub(r"\((mẫu|xóa được)[^)]*\)", "", ten, flags=re.I).replace("đ", "d").replace("Đ", "D")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return tien_to + "-" + re.sub(r"[^A-Z0-9]+", "-", t.upper()).strip("-")


def main():
    erp = ERPNext()
    ma = set()
    for dt in ("Stock Entry", "Purchase Invoice", "Sales Invoice"):
        for r in erp.danh_sach(dt, loc=[["docstatus", "=", 1]], truong=["name"], gioi_han=5000):
            ma.update(x["item_code"] for x in erp.lay(dt, r["name"])["items"])
    print(f"[K9] {len(ma)} mặt hàng có trong chứng từ đã xác nhận")
    moi = 0
    for ic in sorted(ma):
        it = erp.lay("Item", ic)
        if not it.get("ckklt_ma_misa"):
            erp.cap_nhat("Item", ic, {"ckklt_ma_misa": f"MS-{ic}"})
            moi += 1
    print(f"[K9] Điền mã MISA thử cho {moi} mặt hàng")
    for dt, tt, nhan in (("Customer", "KH", "customer_name"), ("Supplier", "NCC", "supplier_name")):
        n = 0
        for r in erp.danh_sach(dt, truong=["name", "ckklt_ma_misa"], gioi_han=5000):
            if not r.get("ckklt_ma_misa"):
                erp.cap_nhat(dt, r["name"], {"ckklt_ma_misa": ma_doi_tuong(tt, r["name"])})
                n += 1
        print(f"[K9] Điền mã MISA thử cho {n} {dt}")


if __name__ == "__main__":
    main()

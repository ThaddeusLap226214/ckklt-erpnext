"""Dọn chứng từ của lần chạy luồng MVP để chạy lại từ bước đơn bán (hủy rồi xóa, theo thứ tự ngược).

Giữ lại: báo giá đã duyệt và Project (chạy lại không phải duyệt lại). KHÔNG đụng dữ liệu nền, KHÔNG xóa site / volume.
Muốn bỏ cả báo giá: xóa tay trên giao diện (báo giá đã duyệt phải hủy theo Workflow).

    python -X utf8 scripts/1_ERPNext/don_dep_mvp.py
"""

import json
import urllib.parse as u
from pathlib import Path

from erp_client import ERPNext, LoiERP

TRANG_THAI = Path(__file__).with_name("_trang_thai_mvp.json")


def huy_va_xoa(erp, doctype, ten):
    duong = f"/api/resource/{u.quote(doctype)}/{u.quote(ten)}"
    try:
        doc = erp.lay(doctype, ten)
        if doc["docstatus"] == 1:
            erp._goi("PUT", duong, {"docstatus": 2})
        erp._goi("DELETE", duong)
        print(f"[API] Đã hủy + xóa {doctype} {ten}")
    except LoiERP as e:
        print(f"[!!] {doctype} {ten}: {str(e)[:300]}")


def main():
    erp = ERPNext()
    tt = json.loads(TRANG_THAI.read_text(encoding="utf-8")) if TRANG_THAI.exists() else {}
    for khoa, doctype in [("tang_ca", "Timesheet"), ("hoa_don_xe", "Purchase Invoice"), ("thu_tien", "Payment Entry"),
                          ("hoa_don", "Sales Invoice"), ("phieu_giao", "Delivery Note")]:
        if tt.get(khoa):
            huy_va_xoa(erp, doctype, tt[khoa])
    lenh = list((tt.get("lenh_sx") or {}).values())
    for w in lenh:
        for se in sorted(erp.danh_sach("Stock Entry", loc=[["work_order", "=", w]], truong=["name"]),
                         key=lambda x: x["name"], reverse=True):
            huy_va_xoa(erp, "Stock Entry", se["name"])
    for w in lenh:
        for jc in erp.danh_sach("Job Card", loc=[["work_order", "=", w]], truong=["name"]):
            huy_va_xoa(erp, "Job Card", jc["name"])
    for w in lenh:
        huy_va_xoa(erp, "Work Order", w)
    for ten in tt.get("phieu_nhap", []):
        huy_va_xoa(erp, "Purchase Receipt", ten)
    for ten in tt.get("don_mua", []):
        huy_va_xoa(erp, "Purchase Order", ten)
    for ten in tt.get("yeu_cau_mua", []):
        huy_va_xoa(erp, "Material Request", ten)
    if tt.get("ke_hoach"):
        huy_va_xoa(erp, "Production Plan", tt["ke_hoach"])
    if tt.get("don_ban"):
        if tt.get("du_an"):
            erp.cap_nhat("Project", tt["du_an"], {"sales_order": ""})
        huy_va_xoa(erp, "Sales Order", tt["don_ban"])
    for k in ("tang_ca", "hoa_don_xe", "thu_tien", "hoa_don", "phieu_giao", "lenh_sx", "phieu_nhap", "don_mua",
              "yeu_cau_mua", "ke_hoach", "don_ban"):
        tt.pop(k, None)
    TRANG_THAI.write_text(json.dumps(tt, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Còn giữ:", tt)


if __name__ == "__main__":
    main()

"""K7 — cấu hình đi vào fixtures (module CKKLT): Custom Field trên Item, Custom DocPerm (BOM, BOM Update Tool, BOM Update Log),
Notification định mức mới, hai Query Report (giá thành 7 mẫu, giá và lãi theo kênh).

Báo cáo "Lãi đơn" là Script Report nằm trong app (apps/ckklt/ckklt/ckklt/report/lãi_đơn), đồng bộ bằng reload-doc (xem trien-khai.md).
Chạy lại được (bỏ qua cái đã có). Dữ liệu không vào fixtures nằm ở k7_du_lieu.py.
    python -X utf8 scripts/1_ERPNext/trien_khai/k7_cau_hinh.py
"""

import _moi_truong

_moi_truong.nap_env()

from erp_client import ERPNext  # noqa: E402

MODULE = "CKKLT"
PM = "frappe.core.page.permission_manager.permission_manager"

TRUONG_ITEM = [
    {"fieldname": "ckklt_sec_quy_cach", "fieldtype": "Section Break", "label": "Quy cách mẫu tủ CKKLT (K7)",
     "insert_after": "ckklt_gia_thanh_day_du", "collapsible": 1},
    {"fieldname": "ckklt_kich_thuoc", "fieldtype": "Data", "label": "Kích thước bao R×S×C (mm)", "insert_after": "ckklt_sec_quy_cach"},
    {"fieldname": "ckklt_do_day_thep", "fieldtype": "Float", "label": "Độ dày thép (mm)", "insert_after": "ckklt_kich_thuoc", "precision": "1"},
    {"fieldname": "ckklt_hinh_thuc_sx", "fieldtype": "Select", "label": "Làm sẵn hay theo đơn", "options": "\nLàm sẵn\nTheo đơn",
     "insert_after": "ckklt_do_day_thep"},
]

VAI_TRO_BC_GIA = ["Accounts User", "Accounts Manager", "Sales Manager", "CKKLT Kế toán giá thành", "System Manager"]

SQL_GIA_THANH = """SELECT
  i.name AS `Mẫu tủ:Link/Item:120`,
  i.item_name AS `Tên:Data:210`,
  i.default_bom AS `Định mức:Link/BOM:160`,
  IFNULL(e.vat_tu, 0) AS `Vật tư:Currency:120`,
  i.ckklt_gia_thanh_san_xuat - IFNULL(e.vat_tu, 0) AS `Chuyển đổi tại xưởng:Currency:140`,
  i.ckklt_gia_thanh_san_xuat AS `Giá thành sản xuất (giá tồn kho):Currency:170`,
  i.ckklt_phu_phi_ngoai_sx AS `Phụ phí ngoài sản xuất:Currency:150`,
  i.ckklt_phu_phi_cong_suat AS `Phụ phí công suất chưa dùng:Currency:170`,
  i.ckklt_gia_thanh_day_du AS `Giá thành đầy đủ (báo giá, lãi):Currency:170`
FROM `tabItem` i
LEFT JOIN (SELECT parent, SUM(amount) AS vat_tu FROM `tabBOM Explosion Item` GROUP BY parent) e ON e.parent = i.default_bom
WHERE i.default_bom IS NOT NULL AND i.disabled = 0 AND i.item_group = 'Thành phẩm'
ORDER BY i.name"""

SQL_GIA_LAI_KENH = """SELECT
  t.ma AS `Mẫu tủ:Link/Item:120`,
  t.niem_yet AS `Niêm yết:Currency:120`,
  t.gia_thanh AS `Giá thành đầy đủ:Currency:140`,
  t.niem_yet AS `Giá lẻ dưới 5 tủ:Currency:130`,
  ROUND(t.niem_yet * (1 - t.g_le / 100)) AS `Giá lẻ từ 5 tủ:Currency:130`,
  ROUND(t.niem_yet * (1 - t.g_dl / 100)) AS `Giá đại lý:Currency:120`,
  ROUND(t.niem_yet * (1 - t.g_da / 100)) AS `Giá dự án:Currency:120`,
  t.niem_yet - t.gia_thanh AS `Lãi/tủ lẻ dưới 5 tủ:Currency:140`,
  ROUND(t.niem_yet * (1 - t.g_le / 100)) - t.gia_thanh AS `Lãi/tủ lẻ từ 5 tủ:Currency:140`,
  ROUND(t.niem_yet * (1 - t.g_dl / 100)) - t.gia_thanh AS `Lãi/tủ đại lý:Currency:130`,
  ROUND(t.niem_yet * (1 - t.g_da / 100)) - t.gia_thanh AS `Lãi/tủ dự án:Currency:130`
FROM (
  SELECT i.name AS ma,
    (SELECT ip.price_list_rate FROM `tabItem Price` ip WHERE ip.item_code = i.name AND ip.price_list = 'Niêm yết' AND ip.selling = 1
       ORDER BY ip.valid_from DESC LIMIT 1) AS niem_yet,
    i.ckklt_gia_thanh_day_du AS gia_thanh,
    (SELECT pr.discount_percentage FROM `tabPricing Rule` pr WHERE pr.customer_group = 'Khách lẻ' AND pr.selling = 1 AND pr.disable = 0 LIMIT 1) AS g_le,
    (SELECT pr.discount_percentage FROM `tabPricing Rule` pr WHERE pr.customer_group = 'Đại lý' AND pr.selling = 1 AND pr.disable = 0 LIMIT 1) AS g_dl,
    (SELECT pr.discount_percentage FROM `tabPricing Rule` pr WHERE pr.customer_group = 'Dự án' AND pr.selling = 1 AND pr.disable = 0 LIMIT 1) AS g_da
  FROM `tabItem` i
  WHERE i.default_bom IS NOT NULL AND i.disabled = 0 AND i.item_group = 'Thành phẩm'
) t
ORDER BY t.ma"""


def tao_truong(erp):
    for t in TRUONG_ITEM:
        erp.tao("Custom Field", {"doctype": "Custom Field", "dt": "Item", "module": MODULE, **t}, khoa=f"Item-{t['fieldname']}")


def quyen(erp, doctype, vai_tro, bat=(), tat=()):
    """Thêm quyền qua Custom DocPerm; lần đầu máy tự chép toàn bộ quyền chuẩn của DocType sang Custom DocPerm."""
    loc = [["parent", "=", doctype], ["role", "=", vai_tro], ["permlevel", "=", 0]]
    cot = ["name", *bat, *tat]
    co = erp.danh_sach("Custom DocPerm", loc=loc, truong=cot)
    if not co:
        erp.goi_ham(f"{PM}.add", {"parent": doctype, "role": vai_tro, "permlevel": 0})
        co = erp.danh_sach("Custom DocPerm", loc=loc, truong=cot)
    for pt in bat:
        if not co[0].get(pt):
            erp.goi_ham(f"{PM}.update", {"doctype": doctype, "role": vai_tro, "permlevel": 0, "ptype": pt, "value": 1})
            print(f"[API] Custom DocPerm {doctype} / {vai_tro}: bật {pt}")
    for pt in tat:
        if co[0].get(pt):
            erp.goi_ham(f"{PM}.update", {"doctype": doctype, "role": vai_tro, "permlevel": 0, "ptype": pt, "value": 0})
            print(f"[API] Custom DocPerm {doctype} / {vai_tro}: tắt {pt}")


def thong_bao(erp, ten, doctype, su_kien, vai_tro, noi_dung):
    if erp.co_ton_tai("Notification", ten):
        print(f"[API] Notification '{ten}' đã có, bỏ qua")
        return
    erp.tao("Notification", {"doctype": "Notification", "name": ten, "subject": ten, "document_type": doctype, "event": su_kien,
                             "channel": "System Notification", "enabled": 1, "module": MODULE, "message": noi_dung,
                             "message_type": "HTML", "recipients": [{"receiver_by_role": r} for r in vai_tro]}, khoa=ten)


def bao_cao_truy_van(erp, ten, ref, sql):
    d = {"doctype": "Report", "report_name": ten, "ref_doctype": ref, "report_type": "Query Report", "is_standard": "No",
         "module": MODULE, "query": sql, "roles": [{"role": r} for r in VAI_TRO_BC_GIA]}
    if erp.co_ton_tai("Report", ten):
        erp.cap_nhat("Report", ten, {"query": sql})
    else:
        erp.tao("Report", d, khoa=ten)


def main():
    erp = ERPNext()
    print("\n=== C1 #2 Custom Field trên Item (quy cách) ===")
    tao_truong(erp)
    print("\n=== C1 #6 Chỉ quản đốc chốt định mức: Manufacturing User không còn Gửi / Hủy BOM ===")
    quyen(erp, "BOM", "Manufacturing Manager")
    quyen(erp, "BOM", "Manufacturing User", tat=["submit", "cancel"])
    print("\n=== C2 #5 Kế toán giá thành chạy BOM Update Tool ===")
    quyen(erp, "BOM Update Tool", "CKKLT Kế toán giá thành", bat=["read", "write", "create"])
    quyen(erp, "BOM Update Log", "CKKLT Kế toán giá thành", bat=["read", "write", "create", "submit"])
    quyen(erp, "BOM", "CKKLT Kế toán giá thành", bat=["read"])
    print("\n=== C1 #7 Notification định mức mới ===")
    thong_bao(erp, "CKKLT Định mức mới có hiệu lực", "BOM", "Submit",
              ["Manufacturing Manager", "Stock User", "Sales User", "CKKLT Kế toán giá thành"],
              "<p>Định mức {{ doc.name }} của mẫu {{ doc.item }} đã được chốt (giá thành sản xuất {{ '{:,.0f}'.format(doc.total_cost) }} đ). "
              "Hiệu lực từ lệnh sản xuất sau; kế toán tính lại giá thành.</p>")
    print("\n=== C2 #6, C3 #3 Báo cáo giá thành 7 mẫu; giá và lãi theo kênh ===")
    bao_cao_truy_van(erp, "CKKLT Giá thành 7 mẫu", "BOM", SQL_GIA_THANH)
    bao_cao_truy_van(erp, "CKKLT Giá và lãi theo kênh", "Item", SQL_GIA_LAI_KENH)
    print("\nXong K7 cấu hình.")


if __name__ == "__main__":
    main()

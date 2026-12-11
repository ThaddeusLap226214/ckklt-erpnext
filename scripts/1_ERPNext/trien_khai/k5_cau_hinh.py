"""K5 — cấu hình đi vào fixtures (module CKKLT): Custom Field `ckklt_tram` trên Asset, Custom DocPerm (Workstation, Asset Repair ×2 vai trò, Asset),
2 Query Report ("CKKLT Sửa chữa theo máy", "CKKLT Bảo trì định kỳ theo máy"). Không tạo Role / Workflow (K5 thiết kế mục 3: dùng vai trò có sẵn).
Chạy lại được. Dữ liệu không vào fixtures nằm ở k5_du_lieu.py.
    python -X utf8 scripts/1_ERPNext/trien_khai/k5_cau_hinh.py
"""

import _moi_truong

_moi_truong.nap_env()

from erp_client import ERPNext  # noqa: E402
from k7_cau_hinh import quyen  # noqa: E402

MODULE = "CKKLT"
VAI_TRO_BC = ["Manufacturing Manager", "Manufacturing User", "Accounts User", "Accounts Manager", "System Manager"]

SQL_SUA_CHUA = """SELECT
  r.asset AS `Máy:Link/Asset:130`,
  a.ckklt_tram AS `Trạm:Link/Workstation:170`,
  r.name AS `Yêu cầu sửa:Link/Asset Repair:150`,
  r.failure_date AS `Lúc hỏng:Datetime:150`,
  r.completion_date AS `Lúc giao máy:Datetime:150`,
  r.downtime AS `Dừng liền:Data:100`,
  r.repair_cost AS `Tiền mua phụ tùng:Currency:140`,
  r.consumed_items_cost AS `Phụ tùng lấy kho:Currency:130`,
  r.total_repair_cost AS `Tổng chi phí sửa:Currency:140`,
  r.repair_status AS `Trạng thái:Data:100`
FROM `tabAsset Repair` r
LEFT JOIN `tabAsset` a ON a.name = r.asset
WHERE r.docstatus < 2
ORDER BY r.failure_date DESC"""

SQL_BAO_TRI = """SELECT
  l.asset_name AS `Tài sản:Link/Asset:140`,
  a.asset_name AS `Mã máy:Data:120`,
  a.ckklt_tram AS `Trạm:Link/Workstation:170`,
  SUM(CASE WHEN l.maintenance_status = 'Completed' AND l.docstatus = 1 THEN 1 ELSE 0 END) AS `Đã làm:Int:80`,
  SUM(CASE WHEN l.maintenance_status = 'Overdue' THEN 1 ELSE 0 END) AS `Quá hạn chưa làm:Int:130`,
  MAX(l.completion_date) AS `Lần làm gần nhất:Date:130`,
  MIN(CASE WHEN l.maintenance_status IN ('Planned', 'Overdue') THEN l.due_date END) AS `Hạn đang chờ:Date:120`
FROM `tabAsset Maintenance Log` l
LEFT JOIN `tabAsset` a ON a.name = l.asset_name
WHERE l.maintenance_status != 'Cancelled'
GROUP BY l.asset_name, a.asset_name, a.ckklt_tram
ORDER BY a.asset_name"""


def bao_cao(erp, ten, ref, sql):
    if erp.co_ton_tai("Report", ten):
        erp.cap_nhat("Report", ten, {"query": sql})
    else:
        erp.tao("Report", {"doctype": "Report", "report_name": ten, "ref_doctype": ref, "report_type": "Query Report", "is_standard": "No",
                           "module": MODULE, "query": sql, "roles": [{"role": r} for r in VAI_TRO_BC]}, khoa=ten)


def main():
    erp = ERPNext()
    print("\n=== C1 #3 Custom Field Asset.ckklt_tram (trạm của máy) ===")
    erp.tao("Custom Field", {"doctype": "Custom Field", "dt": "Asset", "module": MODULE, "fieldname": "ckklt_tram", "fieldtype": "Link",
                             "options": "Workstation", "label": "Trạm sản xuất (CKKLT)", "insert_after": "location",
                             "in_list_view": 1, "in_standard_filter": 1}, khoa="Asset-ckklt_tram")
    print("\n=== C2 #2, C4 #3 Quyền ===")
    quyen(erp, "Workstation", "Accounts Manager", bat=["read", "write"])
    quyen(erp, "Asset Repair", "Manufacturing User", bat=["read", "write", "create", "submit"])
    quyen(erp, "Asset Repair", "Accounts User", bat=["read", "write", "submit"])  # có hóa đơn thì mọi lần lưu cần quyền đọc Purchase Invoice
    quyen(erp, "Asset", "Manufacturing User", bat=["read"])
    print("\n=== C5 #6, C3 #5 Báo cáo sửa chữa theo máy; bảo trì định kỳ theo máy ===")
    bao_cao(erp, "CKKLT Sửa chữa theo máy", "Asset Repair", SQL_SUA_CHUA)
    bao_cao(erp, "CKKLT Bảo trì định kỳ theo máy", "Asset Maintenance Log", SQL_BAO_TRI)
    print("\nXong K5 cấu hình.")


if __name__ == "__main__":
    main()

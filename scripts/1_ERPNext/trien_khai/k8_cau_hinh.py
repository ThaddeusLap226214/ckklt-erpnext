"""K8 — cấu hình đi vào fixtures (module CKKLT): Custom Report (lưu sẵn bộ lọc cho báo cáo có sẵn của ERPNext), 1 Query Report (NCC giao trễ),
1 Report Builder (bảo hành), 10 Number Card, 2 Dashboard, 3 Workspace ("Họp tuần", "Họp tháng", "Tổng kết quý").
K8 chỉ đọc: không thêm trường, không ghi chứng từ. Báo cáo của K1–K7 gom vào Workspace, không dựng lại.
Workspace để trống module: Frappe chỉ cho người dùng thấy workspace của module mà họ có DocType đọc được, module CKKLT không có DocType nào.
Chạy lại được (cái đã có thì cập nhật). Dữ liệu không vào fixtures nằm ở k8_du_lieu.py.
    python -X utf8 scripts/1_ERPNext/trien_khai/k8_cau_hinh.py
"""

import json

import _moi_truong

_moi_truong.nap_env()

from erp_client import ERPNext  # noqa: E402
from k7_cau_hinh import quyen  # noqa: E402

MODULE = "CKKLT"
CTY = "Cơ khí Kim loại tấm"
TIEN = "Cash - CKKLT"
VT_TUAN = ["Accounts User", "Accounts Manager", "Sales Master Manager", "System Manager"]
VT_QUY = ["Accounts User", "Accounts Manager", "Sales Master Manager", "Sales Manager", "Manufacturing Manager", "Purchase Manager", "System Manager"]

TUOI_NO = {"company": CTY, "ageing_based_on": "Due Date", "age_as_on": "Report Date", "range": "30, 60, 90, 120"}

# (tên, báo cáo gốc, bộ lọc lưu sẵn)
CUSTOM = [
    ("CKKLT Công nợ khách theo tuổi nợ", "Accounts Receivable", TUOI_NO),
    ("CKKLT Công nợ khách tóm tắt", "Accounts Receivable Summary", TUOI_NO),
    ("CKKLT Công nợ NCC theo tuổi nợ", "Accounts Payable", TUOI_NO),
    ("CKKLT Công nợ NCC tóm tắt", "Accounts Payable Summary", TUOI_NO),
    ("CKKLT Số dư công nợ khách theo kỳ", "Trial Balance for Party", {"company": CTY, "fiscal_year": "2026", "party_type": "Customer"}),
    ("CKKLT Số dư công nợ NCC theo kỳ", "Trial Balance for Party", {"company": CTY, "fiscal_year": "2026", "party_type": "Supplier"}),
    ("CKKLT Tiền mặt thu chi theo kỳ", "General Ledger", {"company": CTY, "group_by": "Group by Voucher (Consolidated)", "account": [TIEN]}),
    ("CKKLT Doanh thu theo mẫu tủ", "Sales Analytics",
     {"company": CTY, "doc_type": "Sales Order", "tree_type": "Item", "value_quantity": "Value", "range": "Quarterly", "from_date": "2026-01-01", "to_date": "2026-12-31"}),
    ("CKKLT Doanh thu theo kênh", "Sales Analytics",
     {"company": CTY, "doc_type": "Sales Order", "tree_type": "Customer Group", "value_quantity": "Value", "range": "Quarterly", "from_date": "2026-01-01", "to_date": "2026-12-31"}),
    ("CKKLT Giao hàng trễ hẹn", "Delayed Order Report", {"company": CTY, "based_on": "Delivery Note"}),
]

SQL_NCC_TRE = """SELECT
  pr.supplier_name AS `Nhà cung cấp:Data:200`,
  pri.purchase_order AS `Đơn mua:Link/Purchase Order:150`,
  pr.name AS `Phiếu nhập:Link/Purchase Receipt:150`,
  poi.schedule_date AS `Ngày cần hàng:Date:110`,
  pr.posting_date AS `Ngày nhận:Date:100`,
  GREATEST(DATEDIFF(pr.posting_date, poi.schedule_date), 0) AS `Trễ (ngày):Int:90`,
  pri.item_code AS `Mã hàng:Link/Item:130`,
  pri.qty AS `SL nhận:Float:90`
FROM `tabPurchase Receipt` pr
JOIN `tabPurchase Receipt Item` pri ON pri.parent = pr.name
JOIN `tabPurchase Order Item` poi ON poi.name = pri.purchase_order_item
WHERE pr.docstatus = 1 AND pr.posting_date BETWEEN %(tu_ngay)s AND %(den_ngay)s
ORDER BY 6 DESC, pr.posting_date, pr.name"""

JSON_BAO_HANH = {
    "filters": [["Warranty Claim", "docstatus", "<", 2]],
    "fields": [["name", "Warranty Claim"], ["customer", "Warranty Claim"], ["item_code", "Warranty Claim"], ["complaint_date", "Warranty Claim"],
               ["status", "Warranty Claim"], ["resolution_date", "Warranty Claim"], ["ckklt_hoa_don", "Warranty Claim"]],
    "order_by": "`tabWarranty Claim`.`complaint_date` desc", "add_totals_row": 0, "page_length": 100, "column_widths": {}, "group_by": None,
}

TH = "this month"
QUY = "this quarter"
CARD = [
    ("CKKLT Khách còn nợ", "Sales Invoice", "Sum", "outstanding_amount", [["Sales Invoice", "docstatus", "=", "1"]]),
    ("CKKLT Nợ nhà cung cấp", "Purchase Invoice", "Sum", "outstanding_amount", [["Purchase Invoice", "docstatus", "=", "1"]]),
    ("CKKLT Tiền thu trong tháng", "Payment Entry", "Sum", "base_received_amount",
     [["Payment Entry", "docstatus", "=", "1"], ["Payment Entry", "payment_type", "=", "Receive"], ["Payment Entry", "posting_date", "Timespan", TH]]),
    ("CKKLT Tiền chi trong tháng", "Payment Entry", "Sum", "base_paid_amount",
     [["Payment Entry", "docstatus", "=", "1"], ["Payment Entry", "payment_type", "=", "Pay"], ["Payment Entry", "posting_date", "Timespan", TH]]),
    ("CKKLT Giá trị hàng tồn", "Bin", "Sum", "stock_value", []),
    ("CKKLT Doanh thu bán trong quý", "Sales Invoice", "Sum", "base_net_total",
     [["Sales Invoice", "docstatus", "=", "1"], ["Sales Invoice", "posting_date", "Timespan", QUY]]),
    ("CKKLT Số đơn bán trong quý", "Sales Order", "Count", None,
     [["Sales Order", "docstatus", "=", "1"], ["Sales Order", "transaction_date", "Timespan", QUY]]),
    ("CKKLT Lệnh sản xuất đang chạy", "Work Order", "Count", None,
     [["Work Order", "docstatus", "=", "1"], ["Work Order", "status", "in", ["Not Started", "In Process"]]]),
    ("CKKLT Yêu cầu bảo hành đang mở", "Warranty Claim", "Count", None,
     [["Warranty Claim", "docstatus", "<", "2"], ["Warranty Claim", "status", "in", ["Open", "Work In Progress"]]]),
    ("CKKLT Chi phí sửa máy trong quý", "Asset Repair", "Sum", "total_repair_cost",
     [["Asset Repair", "docstatus", "=", "1"], ["Asset Repair", "failure_date", "Timespan", QUY]]),
]
CARD_THANG = ["CKKLT Khách còn nợ", "CKKLT Nợ nhà cung cấp", "CKKLT Tiền thu trong tháng", "CKKLT Tiền chi trong tháng", "CKKLT Giá trị hàng tồn"]
CARD_QUY = ["CKKLT Doanh thu bán trong quý", "CKKLT Số đơn bán trong quý", "CKKLT Lệnh sản xuất đang chạy", "CKKLT Yêu cầu bảo hành đang mở",
            "CKKLT Chi phí sửa máy trong quý"]

# khối workspace: ("h", chữ) · ("c", tên thẻ số) · ("s", nhãn, tên báo cáo)
WS_TUAN = [
    ("h", "Công nợ theo tuổi nợ (họp tuần T2)"),
    ("s", "Khách nợ theo tuổi nợ", "CKKLT Công nợ khách theo tuổi nợ"), ("s", "Khách nợ tóm tắt (một dòng một khách)", "CKKLT Công nợ khách tóm tắt"),
    ("s", "Phải trả NCC theo tuổi nợ", "CKKLT Công nợ NCC theo tuổi nợ"), ("s", "Phải trả NCC tóm tắt", "CKKLT Công nợ NCC tóm tắt"),
    ("h", "Số dư đầu tuần, phát sinh, số dư cuối tuần (chọn Từ ngày – Đến ngày của tuần)"),
    ("s", "Số dư công nợ khách theo kỳ", "CKKLT Số dư công nợ khách theo kỳ"), ("s", "Số dư công nợ NCC theo kỳ", "CKKLT Số dư công nợ NCC theo kỳ"),
    ("s", "Sổ thanh toán", "Payment Ledger"),
]
WS_THANG = [
    ("h", "Số trong tháng (họp tháng T7 đầu tháng sau). Không có lãi/lỗ; chưa gồm chi nhỏ tiền mặt (ở MISA)"),
    *[("c", n) for n in CARD_THANG],
    ("h", "Báo cáo kèm"),
    ("s", "Tiền mặt thu chi theo kỳ", "CKKLT Tiền mặt thu chi theo kỳ"), ("s", "Khách nợ theo nhóm kênh", "CKKLT Công nợ khách tóm tắt"),
    ("s", "Nợ NCC", "CKKLT Công nợ NCC tóm tắt"), ("s", "Hàng tồn theo kho, nhóm", "Stock Balance"), ("s", "Tồn chậm luân chuyển", "Stock Ageing"),
]
WS_QUY = [
    ("h", "Số trong quý (họp quý, CN sau họp tháng cuối quý)"),
    *[("c", n) for n in CARD_QUY],
    ("h", "Đơn hàng và giao hàng"),
    ("s", "Doanh thu theo mẫu tủ", "CKKLT Doanh thu theo mẫu tủ"), ("s", "Doanh thu theo kênh", "CKKLT Doanh thu theo kênh"),
    ("s", "Chi tiết đơn bán", "Sales Order Analysis"), ("s", "Giao hàng trễ hẹn", "CKKLT Giao hàng trễ hẹn"),
    ("s", "Lãi đơn (K7)", "Lãi đơn"), ("s", "Giá thành 7 mẫu (K7)", "CKKLT Giá thành 7 mẫu"), ("s", "Giá và lãi theo kênh (K7)", "CKKLT Giá và lãi theo kênh"),
    ("h", "Sản xuất, bảo trì"),
    ("s", "Sản xuất theo kỳ", "Production Analytics"), ("s", "Phiếu công đoạn", "Job Card Summary"), ("s", "Hao hụt", "Process Loss Report"),
    ("s", "Phần năng lực còn trống (K2)", "CKKLT Năng lực còn trống theo tuần"), ("s", "Dừng máy", "Downtime Analysis"),
    ("s", "Bảo trì định kỳ (K5)", "CKKLT Bảo trì định kỳ theo máy"), ("s", "Sửa chữa theo máy (K5)", "CKKLT Sửa chữa theo máy"),
    ("h", "Mua hàng, bảo hành, xe"),
    ("s", "Mua hàng theo NCC", "Purchase Analytics"), ("s", "Đơn mua", "Purchase Order Analysis"), ("s", "NCC giao trễ", "CKKLT NCC giao trễ"),
    ("s", "Bảo hành", "CKKLT Bảo hành"), ("s", "Chuyến xe theo đơn (K3)", "CKKLT Chuyến xe theo đơn"),
    ("h", "Tài chính quý"),
    ("s", "Công nợ khách tóm tắt", "CKKLT Công nợ khách tóm tắt"), ("s", "Nợ NCC tóm tắt", "CKKLT Công nợ NCC tóm tắt"),
    ("s", "Tiền mặt thu chi theo kỳ", "CKKLT Tiền mặt thu chi theo kỳ"), ("s", "Tồn chậm luân chuyển", "Stock Ageing"), ("s", "Bảng cân đối", "Balance Sheet"),
]


def luu_hoac_tao(erp, doctype, ten, du_lieu):
    if erp.co_ton_tai(doctype, ten):
        erp.cap_nhat(doctype, ten, du_lieu)
    else:
        erp.tao(doctype, {"doctype": doctype, **du_lieu}, khoa=ten)


def custom_report(erp):
    for ten, goc, loc in CUSTOM:
        ref = erp.lay("Report", goc)["ref_doctype"]
        luu_hoac_tao(erp, "Report", ten, {"report_name": ten, "report_type": "Custom Report", "reference_report": goc, "ref_doctype": ref,
                                           "is_standard": "No", "module": MODULE, "json": json.dumps({"filters": loc, "columns": []}, ensure_ascii=False)})


def bao_cao_moi(erp):
    luu_hoac_tao(erp, "Report", "CKKLT NCC giao trễ", {
        "report_name": "CKKLT NCC giao trễ", "ref_doctype": "Purchase Receipt", "report_type": "Query Report", "is_standard": "No", "module": MODULE,
        "query": SQL_NCC_TRE, "roles": [{"role": r} for r in ("Purchase Manager", "Purchase User", "Accounts Manager", "System Manager")],
        "filters": [{"fieldname": "tu_ngay", "label": "Từ ngày", "fieldtype": "Date", "mandatory": 1},
                    {"fieldname": "den_ngay", "label": "Đến ngày", "fieldtype": "Date", "mandatory": 1}]})
    luu_hoac_tao(erp, "Report", "CKKLT Bảo hành", {
        "report_name": "CKKLT Bảo hành", "ref_doctype": "Warranty Claim", "report_type": "Report Builder", "is_standard": "No", "module": MODULE,
        "json": json.dumps(JSON_BAO_HANH), "roles": [{"role": r} for r in ("Sales Manager", "Sales Master Manager", "Sales User", "Accounts Manager", "System Manager")]})


def the_so(erp):
    for ten, dt, ham, truong, loc in CARD:
        d = {"label": ten, "type": "Document Type", "document_type": dt, "function": ham, "filters_json": json.dumps(loc), "is_public": 1,
             "module": MODULE, "show_percentage_stats": 0}
        if truong:
            d["aggregate_function_based_on"] = truong
        luu_hoac_tao(erp, "Number Card", ten, d)


BIEU_DO = [
    ("CKKLT Tiền thu theo tháng", "Payment Entry", "posting_date", "base_received_amount",
     [["Payment Entry", "docstatus", "=", "1"], ["Payment Entry", "payment_type", "=", "Receive"]]),
    ("CKKLT Doanh thu bán theo tháng", "Sales Invoice", "posting_date", "base_net_total", [["Sales Invoice", "docstatus", "=", "1"]]),
]


def bang_dieu_khien(erp):
    for ten, dt, ngay, truong, loc in BIEU_DO:
        luu_hoac_tao(erp, "Dashboard Chart", ten, {"chart_name": ten, "chart_type": "Sum", "document_type": dt, "based_on": ngay, "value_based_on": truong,
                                                   "timeseries": 1, "time_interval": "Monthly", "timespan": "Last Year", "type": "Bar", "is_public": 1,
                                                   "module": MODULE, "filters_json": json.dumps(loc)})
    for ten, the, bd in (("CKKLT Tháng", CARD_THANG, BIEU_DO[0][0]), ("CKKLT Tổng kết quý", CARD_QUY, BIEU_DO[1][0])):
        luu_hoac_tao(erp, "Dashboard", ten, {"dashboard_name": ten, "module": MODULE, "cards": [{"card": n} for n in the],
                                             "charts": [{"chart": bd, "width": "Full"}]})


def workspace(erp, ten, khoi, vai_tro, bieu_tuong):
    noi_dung, the, tat = [], [], []
    for i, k in enumerate(khoi):
        id_ = f"k8{ten[-3:].strip()}{i:03d}".replace(" ", "")[:10]
        if k[0] == "h":
            noi_dung.append({"id": id_, "type": "header", "data": {"text": f'<span class="h4"><b>{k[1]}</b></span>', "col": 12}})
        elif k[0] == "c":
            nhan = k[1].replace("CKKLT ", "")
            # Frappe dò khối thẻ số theo nhãn (label), không theo tên thẻ
            noi_dung.append({"id": id_, "type": "number_card", "data": {"number_card_name": nhan, "col": 4}})
            the.append({"number_card_name": k[1], "label": nhan})
        else:
            r = erp.lay("Report", k[2])
            noi_dung.append({"id": id_, "type": "shortcut", "data": {"shortcut_name": k[1], "col": 3}})
            tat.append({"label": k[1], "type": "Report", "link_to": k[2], "report_ref_doctype": r["ref_doctype"], "doc_view": ""})
    luu_hoac_tao(erp, "Workspace", ten, {"label": ten, "title": ten, "module": "", "public": 1, "is_hidden": 0, "icon": bieu_tuong,
                                          "content": json.dumps(noi_dung, ensure_ascii=False), "number_cards": the, "shortcuts": tat,
                                          "roles": [{"role": r} for r in vai_tro]})


def main():
    erp = ERPNext()
    print("\n=== Custom Report: lưu sẵn bộ lọc cho báo cáo có sẵn (C1 #5, C2, C3 #1, C4) ===")
    custom_report(erp)
    print("\n=== Query Report NCC giao trễ (C3 #6, M3) · Report Builder bảo hành (C3 #7) ===")
    bao_cao_moi(erp)
    print("\n=== Quyền đọc Yêu cầu bảo hành cho trưởng kinh doanh, giám đốc (thẻ số, báo cáo bảo hành) ===")
    quyen(erp, "Warranty Claim", "Sales Manager", bat=["read", "report", "export"])
    print("\n=== Number Card (C2 #5, C3 #10) ===")
    the_so(erp)
    print("\n=== Dashboard Tháng, Tổng kết quý ===")
    bang_dieu_khien(erp)
    print("\n=== Workspace Họp tuần, Họp tháng, Tổng kết quý (C1 #5, C2 #5, C3 #10) ===")
    workspace(erp, "CKKLT Họp tuần", WS_TUAN, VT_TUAN, "accounting")
    workspace(erp, "CKKLT Họp tháng", WS_THANG, VT_TUAN + ["Stock Manager"], "accounting")
    workspace(erp, "CKKLT Tổng kết quý", WS_QUY, VT_QUY, "dashboard")
    print("\nXong K8 cấu hình.")


if __name__ == "__main__":
    main()

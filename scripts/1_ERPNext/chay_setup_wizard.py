"""Hoàn tất Trình thiết lập ban đầu (Setup Wizard) của ERPNext qua API.

Thay cho việc bấm qua 5 màn hình trên giao diện. Nó tạo: công ty, năm tài chính,
hệ thống tài khoản kế toán (chart of accounts), bảng giá mặc định, đơn vị tính chuẩn…

    python scripts/chay_setup_wizard.py
"""

from du_lieu_xuong import CONG_TY
from erp_client import ERPNext

THAM_SO = {
    "language": "English",
    "country": CONG_TY["quoc_gia"],
    "timezone": "Asia/Ho_Chi_Minh",
    "currency": CONG_TY["tien_te"],
    "company_name": CONG_TY["ten"],
    "company_abbr": CONG_TY["viet_tat"],
    "chart_of_accounts": "Standard",
    "domain": "Manufacturing",
    "fy_start_date": "2026-01-01",
    "fy_end_date": "2026-12-31",
    "setup_demo": 0,
    "module_accounting": 1,
    "module_stock": 1,
    "module_manufacturing": 1,
}


def main():
    erp = ERPNext()
    if erp.co_ton_tai("Company", CONG_TY["ten"]):
        print(f"[API] Công ty '{CONG_TY['ten']}' đã có — Setup Wizard đã chạy rồi.")
        return
    print("[API] Gọi frappe.desk.page.setup_wizard.setup_wizard.setup_complete …")
    kq = erp.goi_ham(
        "frappe.desk.page.setup_wizard.setup_wizard.setup_complete", {"args": THAM_SO}
    )
    print("[API] Kết quả:", kq.get("message"))
    if erp.co_ton_tai("Company", CONG_TY["ten"]):
        cty = erp.lay("Company", CONG_TY["ten"])
        print(f"[API] Đã tạo công ty {cty['name']} (viết tắt {cty['abbr']}, tiền tệ {cty['default_currency']})")
    else:
        print("!! Chưa thấy công ty — xem lại thông báo phía trên")


if __name__ == "__main__":
    main()

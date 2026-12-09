frappe.query_reports["CKKLT Tủ thiếu cho đơn"] = {
	filters: [
		{ fieldname: "sales_order", label: __("Đơn bán"), fieldtype: "Link", options: "Sales Order", reqd: 1 },
		{ fieldname: "kho", label: __("Kho thành phẩm"), fieldtype: "Link", options: "Warehouse", default: "Kho thành phẩm - CKKLT" },
		{ fieldname: "den_ngay", label: __("Tới ngày (mặc định: hạn giao của đơn)"), fieldtype: "Date" },
		{
			fieldname: "ban_thuong",
			label: __("Bán thường tới hạn giao (tủ mỗi mẫu)"),
			fieldtype: "Float",
			default: 0,
			description: __("Quản đốc nhập; gợi ý: số bán tuần trước"),
		},
	],
};

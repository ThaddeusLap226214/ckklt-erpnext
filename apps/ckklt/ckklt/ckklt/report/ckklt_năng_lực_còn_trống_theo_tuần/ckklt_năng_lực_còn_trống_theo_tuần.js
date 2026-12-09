frappe.query_reports["CKKLT Năng lực còn trống theo tuần"] = {
	filters: [
		{ fieldname: "tu_tuan", label: __("Từ tuần (chọn ngày bất kỳ trong tuần)"), fieldtype: "Date", reqd: 1, default: frappe.datetime.week_start() },
		{ fieldname: "den_tuan", label: __("Đến tuần"), fieldtype: "Date", reqd: 1, default: frappe.datetime.week_end() },
		{ fieldname: "tram", label: __("Trạm"), fieldtype: "Link", options: "Workstation" },
		{
			fieldname: "mau",
			label: __("Mẫu tủ (để quy ra tủ)"),
			fieldtype: "Link",
			options: "Item",
			get_query: () => ({ filters: { item_group: "Thành phẩm" } }),
		},
		{ fieldname: "phut_co_dinh", label: __("Phút cố định mỗi ngày mỗi trạm"), fieldtype: "Float", default: 0 },
		{ fieldname: "so_tu_thieu", label: __("Số tủ thiếu (tính giờ tăng ca)"), fieldtype: "Float" },
	],
};

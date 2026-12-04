// Báo giá CKKLT: hiện nhắc hòa vốn / lãi dự kiến ngay trên đầu form (số do máy chủ tính khi Lưu).
frappe.ui.form.on("Quotation", {
	refresh(frm) {
		frm.trigger("ckklt_nhac");
	},
	ckklt_nhac(frm) {
		frm.set_intro("");
		if (!frm.doc.ckklt_don_gap || frm.is_new()) return;
		const hv = flt(frm.doc.ckklt_hoa_von_pct);
		const pp = flt(frm.doc.ckklt_phu_phi_pct);
		const dau = format_currency(frm.doc.ckklt_lai_du_kien);
		if (pp < hv) {
			frm.set_intro(
				`Đơn gấp: phụ phí ${pp}% thấp hơn mức hòa vốn ${hv}%. Lãi dự kiến ${dau}.`,
				"red"
			);
		} else {
			frm.set_intro(`Đơn gấp: hòa vốn ${hv}%, phụ phí ${pp}%, lãi dự kiến ${dau}.`, "green");
		}
	},
	ckklt_don_gap(frm) {
		frm.trigger("ckklt_nhac");
	},
});

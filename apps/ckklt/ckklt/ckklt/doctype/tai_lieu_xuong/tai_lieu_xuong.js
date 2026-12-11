frappe.ui.form.on("Tai Lieu Xuong", {
	refresh(frm) {
		if (frm.is_new()) return;
		const mau = { "Xong": "green", "Đang nạp": "orange", "Lỗi": "red", "Chưa nạp": "gray" }[frm.doc.trang_thai_nap];
		if (mau) {
			frm.dashboard.add_indicator(__("Nạp: {0} ({1} đoạn)", [frm.doc.trang_thai_nap, frm.doc.so_doan || 0]), mau);
		}
		frm.add_custom_button(__("Nạp lại"), () => {
			frappe.call({
				method: "ckklt.rag_nap.nap_lai",
				args: { tai_lieu: frm.doc.name },
				freeze: true,
				callback: () => frm.reload_doc(),
			});
		});
		frappe.realtime.off("k10_nap");
		frappe.realtime.on("k10_nap", (d) => {
			if (d.tai_lieu === frm.doc.name) frm.reload_doc();
		});
	},
});

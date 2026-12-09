import frappe
from frappe import _
from frappe.utils import flt, getdate, nowdate

GROSS_PROFIT = "erpnext.accounts.report.gross_profit.gross_profit.execute"


def execute(filters=None):
	filters = frappe._dict(filters or {})
	filters.company = filters.company or frappe.defaults.get_user_default("Company")
	filters.from_date = filters.from_date or getdate(nowdate()).replace(month=1, day=1)
	filters.to_date = filters.to_date or nowdate()

	gp = _gross_profit_theo_du_an(filters)
	du_an = frappe.db.sql(
		"""select p.name, p.sales_order, p.customer from `tabProject` p
		where ifnull(p.sales_order, '') != '' and p.company = %(company)s
			and (%(project)s is null or p.name = %(project)s)
		order by p.sales_order""",
		{"company": filters.company, "project": filters.project or None},
		as_dict=True,
	)

	data = []
	for p in du_an:
		doanh_thu, gia_von = gp.get(p.name, (0.0, 0.0))
		if not doanh_thu and not gia_von and not _co_chi_phi(p.name):
			continue
		xe = _tong(
			"""select sum(pii.base_net_amount) from `tabPurchase Invoice Item` pii
			join `tabPurchase Invoice` pi on pi.name = pii.parent
			where pi.docstatus = 1 and pii.project = %s""",
			p.name,
		)
		tang_ca = _tong(
			"""select sum(td.costing_amount) from `tabTimesheet Detail` td
			join `tabTimesheet` ts on ts.name = td.parent
			where ts.docstatus = 1 and td.project = %s""",
			p.name,
		)
		lam_lai = _tong(
			"""select sum(total_outgoing_value) from `tabStock Entry`
			where docstatus = 1 and purpose = 'Material Issue' and project = %s""",
			p.name,
		)
		ngoai_sx, cong_suat = _phu_phi_chuan(p.name)
		lai_thuc = doanh_thu - gia_von - xe - tang_ca - lam_lai - ngoai_sx - cong_suat
		lai_du_kien = _lai_du_kien(p.sales_order)
		data.append(
			{
				"don_ban": p.sales_order,
				"du_an": p.name,
				"khach": p.customer,
				"doanh_thu": doanh_thu,
				"gia_von": gia_von,
				"xe_thue": xe,
				"tang_ca": tang_ca,
				"lam_lai": lam_lai,
				"ngoai_sx": ngoai_sx,
				"cong_suat": cong_suat,
				"lai_thuc": lai_thuc,
				"lai_thuc_pct": lai_thuc * 100 / doanh_thu if doanh_thu else 0,
				"lai_du_kien": lai_du_kien,
				"chenh": lai_thuc - lai_du_kien if lai_du_kien is not None else None,
			}
		)
	return _cot(), data


def _gross_profit_theo_du_an(filters):
	"""Doanh thu và giá vốn xuất kho theo dự án, lấy từ báo cáo có sẵn Gross Profit nhóm theo Project."""
	execute_gp = frappe.get_attr(GROSS_PROFIT)
	_, rows = execute_gp(
		frappe._dict(
			company=filters.company, from_date=filters.from_date, to_date=filters.to_date, group_by="Project", project=None
		)
	)
	# nhóm theo Project: mỗi dòng là danh sách [dự án, doanh thu, giá vốn, lãi gộp, % lãi gộp]
	return {r[0]: (flt(r[1]), flt(r[2])) for r in rows if r and r[0] and r[0] != "Total"}


def _tong(sql, du_an):
	return flt(frappe.db.sql(sql, du_an)[0][0])


def _co_chi_phi(du_an):
	return bool(
		frappe.db.exists("Purchase Invoice Item", {"project": du_an, "docstatus": 1})
		or frappe.db.exists("Timesheet Detail", {"project": du_an})
		or frappe.db.exists("Stock Entry", {"project": du_an, "docstatus": 1, "purpose": "Material Issue"})
	)


def _phu_phi_chuan(du_an):
	r = frappe.db.sql(
		"""select sum(sii.qty * ifnull(i.ckklt_phu_phi_ngoai_sx, 0)), sum(sii.qty * ifnull(i.ckklt_phu_phi_cong_suat, 0))
		from `tabSales Invoice Item` sii
		join `tabSales Invoice` si on si.name = sii.parent
		join `tabItem` i on i.name = sii.item_code
		where si.docstatus = 1 and coalesce(nullif(sii.project, ''), si.project) = %s""",
		du_an,
	)[0]
	return flt(r[0]), flt(r[1])


def _lai_du_kien(don_ban):
	bao_gia = frappe.db.sql(
		"""select prevdoc_docname from `tabSales Order Item`
		where parent = %s and ifnull(prevdoc_docname, '') != '' limit 1""",
		don_ban,
	)
	if not bao_gia:
		return None
	return flt(frappe.db.get_value("Quotation", bao_gia[0][0], "ckklt_lai_du_kien"))


def _cot():
	def c(fieldname, label, fieldtype="Currency", width=130, options=None):
		return {"fieldname": fieldname, "label": _(label), "fieldtype": fieldtype, "width": width, "options": options}

	return [
		c("don_ban", "Đơn bán", "Link", 150, "Sales Order"),
		c("du_an", "Dự án", "Link", 100, "Project"),
		c("khach", "Khách hàng", "Link", 180, "Customer"),
		c("doanh_thu", "Doanh thu (chưa thuế)", width=140),
		c("gia_von", "Giá vốn xuất kho", width=130),
		c("xe_thue", "Xe thuê, cước (hóa đơn mua)", width=150),
		c("tang_ca", "Tăng ca (chấm giờ)", width=130),
		c("lam_lai", "Làm lại, bảo hành (phiếu kho)", width=160),
		c("ngoai_sx", "Phụ phí ngoài SX (chuẩn)", width=150),
		c("cong_suat", "Phụ phí công suất (chuẩn)", width=150),
		c("lai_thuc", "Lãi thực", width=130),
		c("lai_thuc_pct", "Lãi thực (%)", "Percent", 100),
		c("lai_du_kien", "Lãi dự kiến (báo giá)", width=140),
		c("chenh", "Chênh (thực - dự kiến)", width=150),
	]

from datetime import timedelta

import frappe
from frappe import _
from frappe.utils import flt, getdate

HE_SO_TANG_CA = 0.85


def execute(filters=None):
	f = frappe._dict(filters or {})
	dau, cuoi = getdate(f.tu_tuan), getdate(f.den_tuan)
	dau -= timedelta(days=dau.weekday())
	tuan = []
	while dau <= cuoi:
		tuan.append((dau, dau + timedelta(days=6)))
		dau += timedelta(days=7)
	if not tuan or len(tuan) > 26:
		frappe.throw(_("Chọn từ 1 đến 26 tuần"))
	tu_ngay, den_ngay = tuan[0][0], tuan[-1][1]

	loc = {"disabled": 0}
	if f.tram:
		loc["name"] = f.tram
	tram_ds = frappe.get_all(
		"Workstation", filters=loc, fields=["name", "production_capacity", "total_working_hours", "holiday_list"], order_by="name"
	)

	the = frappe.get_all(
		"Job Card",
		filters={"docstatus": ["<", 2], "status": ["not in", ["Completed", "Cancelled"]], "expected_start_date": ["between", [tu_ngay, f"{den_ngay} 23:59:59"]]},
		fields=["workstation", "expected_start_date", "time_required", "work_order", "for_quantity", "total_completed_qty"],
	)
	lenh_dung = {w.name for w in frappe.get_all("Work Order", filters={"status": ["in", ["Stopped", "Cancelled", "Completed"]]}, fields=["name"])}
	the = [t for t in the if t.work_order not in lenh_dung]

	dong_kh = frappe.db.sql(
		"""select ppi.item_code, ppi.planned_start_date, greatest(ppi.planned_qty - ifnull(ppi.ordered_qty, 0), 0) as con
		from `tabProduction Plan Item` ppi join `tabProduction Plan` pp on pp.name = ppi.parent
		where pp.docstatus < 2 and pp.status not in ('Completed', 'Closed', 'Cancelled')
			and date(ppi.planned_start_date) between %s and %s""",
		(tu_ngay, den_ngay),
		as_dict=True,
	)
	dung = frappe.get_all(
		"Downtime Entry", filters={"from_time": ["between", [tu_ngay, f"{den_ngay} 23:59:59"]]}, fields=["workstation", "from_time", "downtime"]
	)

	cache = {}
	data = []
	for tram in tram_ds:
		nghi = set(
			frappe.get_all("Holiday", filters={"parent": tram.holiday_list, "holiday_date": ["between", [tu_ngay, den_ngay]]}, pluck="holiday_date")
		) if tram.holiday_list else set()
		phut_mau = phut_moi_tu(f.mau, tram.name, cache) if f.mau else 0
		for d1, d2 in tuan:
			so_ngay = sum(1 for i in range(7) if (d1 + timedelta(days=i)) not in nghi)
			kha_dung = so_ngay * (round(flt(tram.total_working_hours) * 60) * flt(tram.production_capacity) - flt(f.phut_co_dinh))
			da_xep = sum(con_lai(t) for t in the if t.workstation == tram.name and d1 <= getdate(t.expected_start_date) <= d2)
			chua = sum(
				flt(r.con) * phut_moi_tu(r.item_code, tram.name, cache)
				for r in dong_kh
				if d1 <= getdate(r.planned_start_date) <= d2
			)
			dung_may = sum(flt(x.downtime) for x in dung if x.workstation == tram.name and d1 <= getdate(x.from_time) <= d2)
			trong = kha_dung - da_xep - chua - dung_may
			data.append(
				{
					"tram": tram.name,
					"tuan": f"Tuần {d1.isocalendar()[1]} ({d1:%d/%m}–{d2:%d/%m})",
					"so_ngay": so_ngay,
					"kha_dung": kha_dung,
					"da_xep": da_xep,
					"chua_lenh": chua,
					"dung_may": dung_may,
					"trong": trong,
					"tai": (kha_dung - trong) / kha_dung * 100 if kha_dung else 0,
					"phut_tu": phut_mau,
					"trong_tu": trong / phut_mau if phut_mau else None,
					"gio_tang_ca": flt(f.so_tu_thieu) * phut_mau / (flt(tram.production_capacity) * 60 * HE_SO_TANG_CA)
					if f.so_tu_thieu and phut_mau
					else None,
				}
			)
	return columns(), data


def con_lai(the):
	"""Phút còn phải làm của một Job Card (lô): phút của lô nhân tỷ lệ số tủ chưa xong."""
	if not flt(the.for_quantity):
		return flt(the.time_required)
	return flt(the.time_required) * max(flt(the.for_quantity) - flt(the.total_completed_qty), 0) / flt(the.for_quantity)


def phut_moi_tu(item, tram, cache):
	"""Phút trạm cần cho một cái `item`, cộng qua các cấp BOM: tủ -> thân, cánh."""
	khoa = (item, tram)
	if khoa in cache:
		return cache[khoa]
	cache[khoa] = 0  # chặn vòng lặp nếu BOM tham chiếu vòng
	bom = frappe.db.get_value("BOM", {"item": item, "is_default": 1, "is_active": 1, "docstatus": 1}, ["name", "quantity"], as_dict=True)
	tong = 0.0
	if bom:
		for o in frappe.get_all("BOM Operation", filters={"parent": bom.name, "workstation": tram}, fields=["operation", "time_in_mins", "batch_size"]):
			theo_lo = frappe.db.get_value("Operation", o.operation, "create_job_card_based_on_batch_size")
			tong += flt(o.time_in_mins) / (flt(o.batch_size) if theo_lo and o.batch_size else flt(bom.quantity) or 1)
		for i in frappe.get_all("BOM Item", filters={"parent": bom.name}, fields=["item_code", "qty"]):
			tong += flt(i.qty) / (flt(bom.quantity) or 1) * phut_moi_tu(i.item_code, tram, cache)
	cache[khoa] = tong
	return tong


def columns():
	def c(fieldname, label, fieldtype="Float", width=110, options=None):
		return {"fieldname": fieldname, "label": _(label), "fieldtype": fieldtype, "width": width, "options": options}

	return [
		c("tram", "Trạm", "Link", 190, "Workstation"),
		c("tuan", "Tuần", "Data", 150),
		c("so_ngay", "Số ngày làm", "Int", 80),
		c("kha_dung", "Khả dụng (phút)"),
		c("da_xep", "Đã xếp lệnh (phút)"),
		c("chua_lenh", "Chưa có lệnh (phút)"),
		c("dung_may", "Dừng máy (phút)"),
		c("trong", "Trống (phút)"),
		c("tai", "Tải (%)", "Percent", 80),
		c("phut_tu", "Phút/tủ mẫu đã chọn"),
		c("trong_tu", "Trống quy ra tủ"),
		c("gio_tang_ca", "Giờ tăng ca cần"),
	]

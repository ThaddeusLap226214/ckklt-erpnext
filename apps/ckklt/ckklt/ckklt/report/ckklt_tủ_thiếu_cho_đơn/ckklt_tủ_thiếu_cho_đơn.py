import frappe
from frappe import _
from frappe.utils import flt, getdate

KHO_MAC_DINH = "Kho thành phẩm - CKKLT"
TRANG_THAI_DON_XONG = ("Closed", "Completed", "Cancelled")


def execute(filters=None):
	filters = frappe._dict(filters or {})
	don = frappe.get_doc("Sales Order", filters.sales_order)
	kho = filters.kho or KHO_MAC_DINH
	den_ngay = getdate(filters.den_ngay or don.delivery_date)
	ban_thuong = flt(filters.ban_thuong)

	so_don, cho_don_nay = {}, {}
	for d in don.items:
		so_don[d.item_code] = so_don.get(d.item_code, 0) + flt(d.qty)
		if d.warehouse == kho and don.docstatus == 1 and don.status not in TRANG_THAI_DON_XONG:
			cho_don_nay[d.item_code] = cho_don_nay.get(d.item_code, 0) + flt(d.qty) - flt(d.delivered_qty)

	data = []
	for ma, sl in so_don.items():
		bin_ = frappe.db.get_value("Bin", {"item_code": ma, "warehouse": kho}, ["actual_qty", "reserved_qty"], as_dict=True) or {}
		ton = flt(bin_.get("actual_qty"))
		cho = flt(bin_.get("reserved_qty")) - cho_don_nay.get(ma, 0)
		lam_san = flt(
			frappe.db.sql(
				"""select sum(greatest(ppi.planned_qty - ifnull(ppi.produced_qty, 0), 0))
				from `tabProduction Plan Item` ppi join `tabProduction Plan` pp on pp.name = ppi.parent
				where pp.docstatus < 2 and pp.status not in ('Completed', 'Closed', 'Cancelled')
					and ifnull(ppi.sales_order, '') = '' and ppi.warehouse = %s and ppi.item_code = %s
					and date(ppi.planned_start_date) <= %s""",
				(kho, ma, den_ngay),
			)[0][0]
		)
		kha_dung = ton - cho + lam_san - ban_thuong
		data.append(
			{
				"item_code": ma,
				"so_don": sl,
				"ton": ton,
				"cho": cho,
				"lam_san": lam_san,
				"ban_thuong": ban_thuong,
				"kha_dung": kha_dung,
				"thieu": max(sl - kha_dung, 0),
			}
		)
	return columns(), data


def columns():
	def c(fieldname, label, fieldtype="Float", width=120, options=None):
		return {"fieldname": fieldname, "label": _(label), "fieldtype": fieldtype, "width": width, "options": options}

	return [
		c("item_code", "Mẫu tủ", "Link", 130, "Item"),
		c("so_don", "Số lượng đơn"),
		c("ton", "Tồn kho thực"),
		c("cho", "Khách khác đang chờ (đã hứa chưa giao)"),
		c("lam_san", "Làm sẵn còn phải làm tới hạn giao"),
		c("ban_thuong", "Bán thường tới hạn giao"),
		c("kha_dung", "Khả dụng tới hạn giao"),
		c("thieu", "Tủ thiếu"),
	]

"""Lệnh sản xuất chia lô theo ngày (K2 C3.2): thời gian xếp lịch của mỗi Job Card là thời gian của lô, không phải cả lệnh."""

from frappe.utils import flt


class LenhSanXuatMixin:
	def prepare_data_for_job_card(self, row, idx, plan_days, enable_capacity_planning):
		# ERPNext xếp lịch mỗi Job Card theo `row.time_in_mins` (phút của CẢ lệnh) dù Job Card chỉ làm một lô
		# (work_order.py create_job_card / job_card.py schedule_time_logs) → lô nào cũng chiếm giờ của cả lệnh, lịch kéo dài gấp số lô.
		tong = row.time_in_mins
		if not row.get("fixed_time") and flt(self.qty) and flt(row.get("job_card_qty")):
			row.time_in_mins = flt(tong) * flt(row.job_card_qty) / flt(self.qty)
		try:
			super().prepare_data_for_job_card(row, idx, plan_days, enable_capacity_planning)
		finally:
			row.time_in_mins = tong
			row.db_update()

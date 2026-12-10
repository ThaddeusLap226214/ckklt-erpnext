import frappe
from frappe import _
from frappe.model.document import Document


class TaiLieuXuong(Document):
    def validate(self):
        self.vai_tro_duoc_xem = ";".join(
            v.strip() for v in (self.vai_tro_duoc_xem or "Tat ca").split(";") if v.strip()
        ) or "Tat ca"
        for vai_tro in self.vai_tro_duoc_xem.split(";"):
            if vai_tro.lower() != "tat ca" and not frappe.db.exists("Role", vai_tro):
                frappe.throw(_("Vai trò '{0}' không có trên site. Dùng đúng tên vai trò hoặc 'Tat ca'.").format(vai_tro))

import frappe
from frappe import _
from frappe.model.document import Document

from ckklt import rag_nap


class TaiLieuXuong(Document):
    def validate(self):
        self.vai_tro_duoc_xem = ";".join(
            v.strip() for v in (self.vai_tro_duoc_xem or "Tat ca").split(";") if v.strip()
        ) or "Tat ca"
        for vai_tro in self.vai_tro_duoc_xem.split(";"):
            if vai_tro.lower() != "tat ca" and not frappe.db.exists("Role", vai_tro):
                frappe.throw(_("Vai trò '{0}' không có trên site. Dùng đúng tên vai trò hoặc 'Tat ca'.").format(vai_tro))

    def on_update(self):
        if self.flags.in_insert or any(self.has_value_changed(f) for f in rag_nap.TRUONG_DAU_VAO):
            rag_nap.yeu_cau_nap(self.name)
            self.trang_thai_nap = "Đang nạp"

    def on_trash(self):
        rag_nap.xoa_doan_cua(self.name)

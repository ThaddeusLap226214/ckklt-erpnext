from frappe.model.document import Document

from ckklt.rag_api import xoa_cache_kho


class DoanTaiLieu(Document):
    def on_update(self):
        xoa_cache_kho()

    def on_trash(self):
        xoa_cache_kho()

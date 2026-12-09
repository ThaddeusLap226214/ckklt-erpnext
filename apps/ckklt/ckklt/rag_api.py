"""API kết nối phân hệ RAG (K10) với ERPNext."""

import sys
from pathlib import Path
import frappe


def _them_duong_dan_rag() -> None:
    """Đảm bảo thư mục rag/ nằm trong sys.path để import rag_core."""
    # Đường dẫn mặc định trong repo hoặc site_config
    rag_path = frappe.conf.get("ckklt_rag_path")
    if not rag_path:
        # Thử tìm tương đối từ apps/ckklt -> ../../rag
        rag_path = str(Path(__file__).resolve().parents[3] / "rag")
    if rag_path not in sys.path:
        sys.path.insert(0, rag_path)


@frappe.whitelist()
def hoi_tai_lieu(cau_hoi: str, k: int = 5) -> dict:
    """Nhận câu hỏi từ người dùng đang đăng nhập, lọc theo vai trò và trả về câu trả lời."""
    if not cau_hoi or not cau_hoi.strip():
        frappe.throw("Vui lòng nhập câu hỏi.")

    _them_duong_dan_rag()
    from rag_core.hoi import tra_loi

    vai_tro = frappe.get_roles(frappe.session.user)
    # System Manager / Administrator được xem tất cả
    if "System Manager" in vai_tro or "Administrator" in vai_tro:
        vai_tro = list(vai_tro) + ["Tat ca", "Ky thuat", "Quan doc", "Tho Dot", "Tho Chan"]

    return tra_loi(cau_hoi=cau_hoi.strip(), vai_tro=vai_tro, k=int(k))

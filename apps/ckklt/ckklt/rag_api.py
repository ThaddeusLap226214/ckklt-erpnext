"""API kết nối phân hệ RAG (K10) với ERPNext.

Quyền: DocType `Tai Lieu Xuong` và `Doan Tai Lieu` không mở cho vai trò All. Người dùng chỉ đi qua hai hàm ở
đây; hàm lọc đoạn theo vai trò của người đang đăng nhập TRƯỚC khi truy hồi và trước khi đưa đoạn cho mô hình.
"""

import json
import sys
from pathlib import Path

import frappe
from frappe import _

THU_MUC_RAG_TRONG_CONTAINER = "/home/frappe/rag"  # dev/docker-compose.yml gắn rag/ vào đây (chỉ đọc)


def _them_duong_dan_rag() -> None:
    """Đưa thư mục rag/ vào sys.path để import rag_core.

    Thứ tự: site_config.json `ckklt_rag_path` → /home/frappe/rag (container dev) → ../../rag cạnh app (chạy ngoài container).
    """
    rag_path = frappe.conf.get("ckklt_rag_path")
    if not rag_path and Path(THU_MUC_RAG_TRONG_CONTAINER).is_dir():
        rag_path = THU_MUC_RAG_TRONG_CONTAINER
    if not rag_path:
        rag_path = str(Path(__file__).resolve().parents[3] / "rag")
    if not Path(rag_path, "rag_core").is_dir():
        frappe.throw(_("Không thấy mã RAG tại {0}. Đặt ckklt_rag_path trong site_config.json.").format(rag_path))
    if rag_path not in sys.path:
        sys.path.insert(0, rag_path)


def _khoa_gemini() -> str:
    """Khóa chỉ nằm trong site_config.json (bench set-config gemini_api_key ...), không bao giờ vào repo."""
    khoa = frappe.conf.get("gemini_api_key")
    if not khoa:
        frappe.throw(_("Chưa cấu hình khóa Gemini cho site (site_config.json: gemini_api_key). Báo quản trị."))
    return khoa


def _vai_tro_nguoi_dung() -> list[str]:
    if frappe.session.user == "Guest":
        frappe.throw(_("Cần đăng nhập để tra cứu tài liệu xưởng."), frappe.PermissionError)
    vai_tro = list(frappe.get_roles(frappe.session.user))
    if "System Manager" in vai_tro or frappe.session.user == "Administrator":
        return ["*"]
    return vai_tro


def _duoc_xem(vai_tro: list[str], vai_tro_duoc_xem: str) -> bool:
    cho_phep = {v.strip().lower() for v in (vai_tro_duoc_xem or "").split(";") if v.strip()}
    if "tat ca" in cho_phep or "*" in vai_tro:
        return True
    return bool({v.lower() for v in vai_tro} & cho_phep)


KHOA_CACHE_KHO = "ckklt_rag_kho"


def xoa_cache_kho() -> None:
    frappe.cache.delete_value(KHOA_CACHE_KHO)


def _dau_moc() -> list:
    """Dấu hiệu kho đã đổi (số đoạn / số tài liệu + lần sửa gần nhất): rẻ, không đọc vector."""
    return [
        frappe.db.sql("select count(*), max(modified) from `tabDoan Tai Lieu`")[0],
        frappe.db.sql("select count(*), max(modified) from `tabTai Lieu Xuong`")[0],
    ]


def _dung_kho(dau_moc: list) -> dict:
    """Đọc toàn bộ đoạn từ DocType một lần, gom vector thành một ma trận numpy."""
    import numpy as np

    tai_lieu = {t.name: t for t in frappe.get_all("Tai Lieu Xuong", fields=["name", "ten_file", "vai_tro_duoc_xem"], limit_page_length=0)}
    doan, vector = [], []
    for d in frappe.get_all(
        "Doan Tai Lieu", fields=["name", "tai_lieu", "trang", "khau", "vai_tro_duoc_xem", "van_ban", "vector_json"], limit_page_length=0
    ):
        if not d.vector_json or d.tai_lieu not in tai_lieu:
            continue
        tl = tai_lieu[d.tai_lieu]
        doan.append(
            {
                "id": d.name, "tai_lieu": tl.ten_file or tl.name, "trang": d.trang, "khau": d.khau, "van_ban": d.van_ban,
                "vai_tro_tai_lieu": tl.vai_tro_duoc_xem, "vai_tro_doan": d.vai_tro_duoc_xem,
            }
        )
        vector.append(json.loads(d.vector_json))
    kho = {"dau_moc": dau_moc, "doan": doan, "vector": np.array(vector, dtype=np.float32)}
    return kho


def _doc_kho_doan(vai_tro: list[str]) -> list[dict]:
    """Kho đoạn nằm trong cache Redis của Frappe; chỉ dựng lại khi dấu mốc đổi. Lọc vai trò trước khi truy hồi."""
    dau_moc = _dau_moc()
    kho = frappe.cache.get_value(KHOA_CACHE_KHO)
    if not kho or kho["dau_moc"] != dau_moc:
        kho = _dung_kho(dau_moc)
        frappe.cache.set_value(KHOA_CACHE_KHO, kho)
    return [
        {
            "id": d["id"], "tai_lieu": d["tai_lieu"], "trang": d["trang"], "khau": d["khau"], "van_ban": d["van_ban"],
            "vai_tro_duoc_xem": [v.strip() for v in (d["vai_tro_doan"] or "").split(";") if v.strip()],
            "vector": kho["vector"][i],
        }
        for i, d in enumerate(kho["doan"])
        if _duoc_xem(vai_tro, d["vai_tro_tai_lieu"]) and _duoc_xem(vai_tro, d["vai_tro_doan"])
    ]


@frappe.whitelist()
def hoi_tai_lieu(cau_hoi: str, k: int | None = None) -> dict:
    """Nhận câu hỏi từ người dùng đang đăng nhập, lọc theo vai trò và trả về câu trả lời kèm nguồn."""
    if not cau_hoi or not cau_hoi.strip():
        frappe.throw(_("Vui lòng nhập câu hỏi."))

    _them_duong_dan_rag()
    from rag_core.gemini import LoiGemini
    from rag_core.hoi import tra_loi

    vai_tro = _vai_tro_nguoi_dung()
    kho = _doc_kho_doan(vai_tro)
    try:
        ket_qua = tra_loi(
            cau_hoi=cau_hoi.strip(), vai_tro=vai_tro, k=int(k) if k else None, kho_doan=kho, khoa=_khoa_gemini()
        )
    except LoiGemini as e:
        frappe.log_error(title="K10 RAG: lỗi gọi Gemini", message=str(e))
        frappe.throw(_("Dịch vụ AI đang bận hoặc hết hạn mức. Thử lại sau ít phút."))
    ket_qua.pop("da_truy_hoi", None)
    return ket_qua


@frappe.whitelist()
def tai_tep(tai_lieu: str) -> None:
    """Mở tệp nguồn của một tài liệu (theo tên file hoặc tiêu đề) nếu vai trò người dùng được xem."""
    vai_tro = _vai_tro_nguoi_dung()
    ten = frappe.db.get_value("Tai Lieu Xuong", {"ten_file": tai_lieu}, "name") or (
        tai_lieu if frappe.db.exists("Tai Lieu Xuong", tai_lieu) else None
    )
    if not ten:
        frappe.throw(_("Không có tài liệu này."), frappe.DoesNotExistError)
    thong_tin = frappe.db.get_value("Tai Lieu Xuong", ten, ["vai_tro_duoc_xem", "tep_tai_lieu", "ten_file"], as_dict=True)
    if not _duoc_xem(vai_tro, thong_tin.vai_tro_duoc_xem):
        frappe.throw(_("Bạn không có quyền xem tài liệu này."), frappe.PermissionError)
    tep = frappe.get_doc("File", {"file_url": thong_tin.tep_tai_lieu})
    frappe.local.response.filename = thong_tin.ten_file or tep.file_name
    frappe.local.response.filecontent = tep.get_content()
    frappe.local.response.type = "download"
    frappe.local.response.display_content_as = "inline"

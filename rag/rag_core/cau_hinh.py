"""Tham số chung của phân hệ RAG (K10). Đổi bằng biến môi trường RAG_* mà không sửa mã."""

import os
from pathlib import Path

THU_MUC_RAG = Path(__file__).resolve().parents[1]
GOC_DU_AN = THU_MUC_RAG.parent


def _so(ten: str, mac_dinh: int) -> int:
    return int(os.getenv(ten, mac_dinh))


# Chia đoạn (số từ). Chốt sau phân tích 6 câu "lệch nguồn": xem rag/THAY-DOI-2026-12-10.md mục 4
SO_TU_TOI_DA = _so("RAG_SO_TU_TOI_DA", 200)
SO_TU_CHONG_LAN = _so("RAG_SO_TU_CHONG_LAN", 40)
SO_TU_TOI_THIEU_MUC = _so("RAG_SO_TU_TOI_THIEU_MUC", 80)

K_MAC_DINH = _so("RAG_K", 6)

# Xếp hạng lại (reranking): truy hồi K_UNG_VIEN đoạn theo cosine, nhờ LLM chấm lại, giữ K_MAC_DINH đoạn,
# mỗi tài liệu tối đa TOI_DA_MOI_TAI_LIEU đoạn, mỗi trang tối đa TOI_DA_MOI_TRANG đoạn (đoạn chồng lấn cùng trang
# không được chiếm hết chỗ của trang khác, câu 115). RAG_RERANK=0 để tắt (đo "trước").
K_UNG_VIEN = _so("RAG_K_UNG_VIEN", 20)
TOI_DA_MOI_TAI_LIEU = _so("RAG_TOI_DA_MOI_TAI_LIEU", 4)
TOI_DA_MOI_TRANG = _so("RAG_TOI_DA_MOI_TRANG", 2)
DUNG_RERANK = os.getenv("RAG_RERANK", "1") != "0"

MODEL_EMBEDDING = os.getenv("RAG_MODEL_EMBEDDING", "gemini-embedding-001")
SO_CHIEU_VECTOR = _so("RAG_SO_CHIEU_VECTOR", 768)
MODEL_LLM = os.getenv("RAG_MODEL_LLM", "gemini-3.5-flash-lite")

# Gói miễn phí Gemini giới hạn số yêu cầu mỗi phút: nạp theo lô nhỏ, nghỉ giữa các lô
KICH_THUOC_LO_EMBEDDING = _so("RAG_LO_EMBEDDING", 20)
NGHI_GIUA_LO_GIAY = float(os.getenv("RAG_NGHI_GIUA_LO", "4"))

# Bộ đệm vector câu hỏi: chỉ bật khi chấm hàng loạt (danh_gia/cham.py), để chấm lại không tốn lượt embedding
FILE_CACHE_CAU_HOI = THU_MUC_RAG / "du_lieu" / "cache_vector_cau_hoi.json"
DUNG_CACHE_CAU_HOI = False

FILE_DANH_MUC = THU_MUC_RAG / "danh_muc_tai_lieu.csv"
FILE_KHO_DOAN = THU_MUC_RAG / "du_lieu" / "kho_doan.json"


def thu_muc_tai_lieu() -> list[Path]:
    """Các thư mục chứa tài liệu: trong repo trước, rồi thư mục ngoài repo (manual có bản quyền).

    Thư mục ngoài repo đặt bằng RAG_TAI_LIEU_NGOAI_REPO; mặc định
    <thư mục chứa repo>/_luu-tru/tai-lieu-rag-ngoai-repo. Không tồn tại thì bỏ qua, không lỗi.
    """
    ds = [GOC_DU_AN / "TaiLieu_MRP_Locker"]
    ngoai = os.getenv("RAG_TAI_LIEU_NGOAI_REPO")
    ngoai_path = Path(ngoai) if ngoai else GOC_DU_AN.parent / "_luu-tru" / "tai-lieu-rag-ngoai-repo"
    if ngoai_path.is_dir():
        ds.append(ngoai_path)
    return ds


def tim_file(ten_file: str) -> Path | None:
    for thu_muc in thu_muc_tai_lieu():
        for path in thu_muc.rglob(ten_file):
            if path.is_file():
                return path
    return None

"""Bước 7: Truy hồi theo cosine sau khi lọc phân quyền, rồi xếp hạng lại (reranking) bằng LLM."""

import hashlib
import json
import logging
from typing import Dict, List

import numpy as np

from rag_core import cau_hinh, gemini

FILE_KHO_DOAN = cau_hinh.FILE_KHO_DOAN
TAT_CA_VAI_TRO = "*"  # ERPNext truyền vào cho System Manager / Administrator: xem mọi tài liệu


def tai_kho_doan() -> List[Dict]:
    """Đọc kho đoạn từ file JSON."""
    if not FILE_KHO_DOAN.exists():
        raise FileNotFoundError(
            f"Chưa có kho đoạn tại {FILE_KHO_DOAN}. Hãy chạy: python -m rag_core.nap"
        )
    with open(FILE_KHO_DOAN, mode="r", encoding="utf-8") as f:
        return json.load(f)


def loc_theo_vai_tro(kho_doan: List[Dict], vai_tro: List[str]) -> List[Dict]:
    """Lọc các đoạn mà vai trò người hỏi được phép xem (trước khi truy hồi)."""
    vai_tro_set = {v.strip().lower() for v in vai_tro if v.strip()}
    if TAT_CA_VAI_TRO in vai_tro_set:
        return list(kho_doan)
    ket_qua = []
    for doan in kho_doan:
        quyen_doan = {q.strip().lower() for q in doan.get("vai_tro_duoc_xem", [])}
        if "tat ca" in quyen_doan or bool(vai_tro_set & quyen_doan):
            ket_qua.append(doan)
    return ket_qua


def tinh_cosine(vec_a: np.ndarray, mat_b: np.ndarray) -> np.ndarray:
    """Tính độ tương đồng cosine giữa 1 vector và ma trận các vector."""
    norm_a = np.linalg.norm(vec_a)
    norm_b = np.linalg.norm(mat_b, axis=1)
    mau_so = norm_a * norm_b
    mau_so = np.where(mau_so == 0, 1e-10, mau_so)
    return np.dot(mat_b, vec_a) / mau_so


SYSTEM_PROMPT_RERANK = """Bạn chấm mức liên quan giữa một câu hỏi và các đoạn tài liệu kỹ thuật.
Với MỖI đoạn, cho điểm nguyên từ 0 đến 10: 10 = đoạn trực tiếp chứa câu trả lời; 5 = có liên quan một phần;
0 = không liên quan. Chỉ dựa vào nội dung đoạn, không dùng kiến thức ngoài.
Trả về JSON đúng dạng {"diem": [{"i": 0, "d": 7}, {"i": 1, "d": 2}, ...]}: "i" là số thứ tự đoạn trong ngoặc vuông, "d" là điểm; mỗi đoạn một mục."""

_log = logging.getLogger(__name__)


def _khoa_cau_hoi(cau_hoi: str) -> str:
    return hashlib.sha1(f"{cau_hinh.MODEL_EMBEDDING}|{cau_hinh.SO_CHIEU_VECTOR}|{cau_hoi}".encode("utf-8")).hexdigest()


def vector_cau_hoi(cau_hoi: str, khoa: str | None) -> List[float]:
    """Embedding câu hỏi. Bộ đệm file chỉ bật khi chấm hàng loạt (cau_hinh.DUNG_CACHE_CAU_HOI); đường chạy thật không ghi file."""
    if not cau_hinh.DUNG_CACHE_CAU_HOI:
        return gemini.tao_embedding([cau_hoi], khoa=khoa, loai="RETRIEVAL_QUERY")[0]
    tep = cau_hinh.FILE_CACHE_CAU_HOI
    bo_dem = json.loads(tep.read_text(encoding="utf-8")) if tep.exists() else {}
    ma = _khoa_cau_hoi(cau_hoi)
    if ma not in bo_dem:
        bo_dem[ma] = gemini.tao_embedding([cau_hoi], khoa=khoa, loai="RETRIEVAL_QUERY")[0]
        tep.write_text(json.dumps(bo_dem), encoding="utf-8")
    return bo_dem[ma]


def lam_nong_cache_cau_hoi(cac_cau_hoi: List[str], khoa: str | None = None) -> int:
    """Tạo trước vector các câu hỏi chưa có trong bộ đệm file (theo lô); trả số câu phải gọi Gemini."""
    tep = cau_hinh.FILE_CACHE_CAU_HOI
    bo_dem = json.loads(tep.read_text(encoding="utf-8")) if tep.exists() else {}
    thieu = [c for c in dict.fromkeys(cac_cau_hoi) if _khoa_cau_hoi(c) not in bo_dem]

    def luu(vi_tri: int, vectors: List[List[float]]) -> None:
        for c, v in zip(thieu[vi_tri : vi_tri + len(vectors)], vectors):
            bo_dem[_khoa_cau_hoi(c)] = v
        tep.write_text(json.dumps(bo_dem), encoding="utf-8")

    if thieu:
        gemini.tao_embedding(thieu, khoa=khoa, loai="RETRIEVAL_QUERY", khi_xong_lo=luu)
    return len(thieu)


def xep_hang_lai(cau_hoi: str, ung_vien: List[Dict], khoa: str | None) -> List[float] | None:
    """Một lượt gọi LLM chấm điểm 0-10 cho mọi đoạn ứng viên. Lỗi / hết hạn mức / JSON sai thì trả None (người gọi lùi về cosine)."""
    ds = "\n\n".join(f"[{i}] ({d['tai_lieu']}, trang {d['trang']})\n{d['van_ban']}" for i, d in enumerate(ung_vien))
    try:
        tho = gemini.sinh_van_ban(SYSTEM_PROMPT_RERANK, f"Câu hỏi: {cau_hoi}\n\nCác đoạn:\n{ds}", khoa=khoa, dang_json=True, so_lan_thu=2)
        muc = json.loads(tho)["diem"]
        diem = [0.0] * len(ung_vien)  # đoạn model bỏ sót coi như không liên quan
        co = 0
        for m in muc:
            i = int(m["i"])
            if 0 <= i < len(ung_vien):
                diem[i] = float(m["d"])
                co += 1
        if co < 0.8 * len(ung_vien):
            raise ValueError(f"chỉ nhận {co} điểm hợp lệ cho {len(ung_vien)} đoạn")
        return diem
    except (gemini.LoiGemini, ValueError, KeyError, TypeError) as e:
        _log.warning("Reranking lỗi, lùi về thứ tự cosine: %s", str(e)[:200])
        return None


def chon_sau_xep_hang(ung_vien: List[Dict], diem_rerank: List[float], k: int, toi_da_moi_tai_lieu: int, toi_da_moi_trang: int | None = None) -> List[Dict]:
    """Sắp theo điểm rerank (hòa thì theo cosine), giới hạn số đoạn mỗi tài liệu và mỗi trang, lấy k đoạn."""
    thu_tu = sorted(range(len(ung_vien)), key=lambda i: (-diem_rerank[i], -ung_vien[i]["diem_cosine"]))
    dem: Dict[str, int] = {}
    dem_trang: Dict[tuple, int] = {}
    chon: List[Dict] = []
    for i in thu_tu:
        d = ung_vien[i]
        if dem.get(d["tai_lieu"], 0) >= toi_da_moi_tai_lieu:
            continue
        trang = (d["tai_lieu"], d["trang"])
        if toi_da_moi_trang and dem_trang.get(trang, 0) >= toi_da_moi_trang:
            continue
        dem_trang[trang] = dem_trang.get(trang, 0) + 1
        dem[d["tai_lieu"]] = dem.get(d["tai_lieu"], 0) + 1
        d["diem_rerank"] = diem_rerank[i]
        chon.append(d)
        if len(chon) == k:
            break
    return chon


def truy_hoi(
    cau_hoi: str,
    vai_tro: List[str],
    k: int | None = None,
    khoa: str | None = None,
    kho_doan: List[Dict] | None = None,
    rerank: bool | None = None,
) -> List[Dict]:
    """Trả về k đoạn liên quan nhất mà vai_tro được phép xem.

    Thứ tự: lọc vai trò (trước mọi thứ) → cosine lấy K_UNG_VIEN đoạn → rerank bằng LLM + giới hạn đoạn mỗi tài liệu → k đoạn.
    Rerank lỗi thì trả k đoạn đầu theo cosine (như trước khi có rerank); mỗi đoạn có `rerank` True / False để biết.

    kho_doan: danh sách đoạn (có khóa `vector`). Không truyền thì đọc rag/du_lieu/kho_doan.json;
    ERPNext truyền vào các đoạn đọc từ DocType Doan Tai Lieu (đã lọc vai trò ở phía ERPNext, ở đây lọc lại).
    """
    k = k or cau_hinh.K_MAC_DINH
    dung_rerank = cau_hinh.DUNG_RERANK if rerank is None else rerank
    if kho_doan is None:
        kho_doan = tai_kho_doan()
    doan_hop_le = loc_theo_vai_tro(kho_doan, vai_tro)
    if not doan_hop_le:
        return []

    vec_cau_hoi = np.array(vector_cau_hoi(cau_hoi, khoa), dtype=np.float32)
    mat_doan = np.array([d["vector"] for d in doan_hop_le], dtype=np.float32)

    diem = tinh_cosine(vec_cau_hoi, mat_doan)
    so_ung_vien = max(k, cau_hinh.K_UNG_VIEN) if dung_rerank else k
    top_idx = np.argsort(diem)[::-1][:so_ung_vien]

    ung_vien = []
    for idx in top_idx:
        doan = dict(doan_hop_le[int(idx)])
        doan["diem_cosine"] = float(diem[int(idx)])
        doan.pop("vector", None)
        ung_vien.append(doan)

    ket_qua = None
    if dung_rerank and len(ung_vien) > 1:
        diem_rerank = xep_hang_lai(cau_hoi, ung_vien, khoa)
        if diem_rerank is not None:
            ket_qua = chon_sau_xep_hang(ung_vien, diem_rerank, k, cau_hinh.TOI_DA_MOI_TAI_LIEU, cau_hinh.TOI_DA_MOI_TRANG)
    da_rerank = ket_qua is not None
    if ket_qua is None:
        ket_qua = ung_vien[:k]
    for d in ket_qua:
        d["rerank"] = da_rerank
    return ket_qua

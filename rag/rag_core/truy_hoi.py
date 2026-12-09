"""Bước 7: Truy hồi k đoạn gần nhất theo độ tương đồng cosine sau khi lọc phân quyền."""

import json
import os
from pathlib import Path
from typing import Dict, List
import numpy as np
from dotenv import load_dotenv
from google import genai

THU_MUC_RAG = Path(__file__).resolve().parents[1]
FILE_KHO_DOAN = THU_MUC_RAG / "du_lieu" / "kho_doan.json"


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


def truy_hoi(
    cau_hoi: str,
    vai_tro: List[str],
    k: int = 5,
    client: genai.Client | None = None,
) -> List[Dict]:
    """Trả về k đoạn liên quan nhất mà vai_tro được phép xem."""
    kho_doan = tai_kho_doan()
    doan_hop_le = loc_theo_vai_tro(kho_doan, vai_tro)
    if not doan_hop_le:
        return []

    if client is None:
        load_dotenv(THU_MUC_RAG / ".env")
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("Chưa cấu hình GEMINI_API_KEY trong rag/.env")
        client = genai.Client(api_key=api_key)

    resp = client.models.embed_content(
        model="gemini-embedding-001",
        contents=cau_hoi,
    )
    vec_cau_hoi = np.array(resp.embeddings[0].values, dtype=np.float32)
    mat_doan = np.array([d["vector"] for d in doan_hop_le], dtype=np.float32)

    diem = tinh_cosine(vec_cau_hoi, mat_doan)
    top_idx = np.argsort(diem)[::-1][:k]

    ket_qua = []
    for idx in top_idx:
        doan = dict(doan_hop_le[int(idx)])
        doan["diem_cosine"] = float(diem[int(idx)])
        doan.pop("vector", None)
        ket_qua.append(doan)

    return ket_qua

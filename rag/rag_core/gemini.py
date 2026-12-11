"""Gọi Gemini bằng HTTP (requests), không dùng SDK.

Lý do: mã này chạy cả trong Python của ERPNext (bench), nơi cài thêm SDK google-genai làm lệch phiên bản
google-auth mà Frappe ghim. requests có sẵn trong Frappe. Khóa gửi bằng header, không nằm trong URL.
"""

import os
import re
import time
from pathlib import Path
from typing import List

import requests

from rag_core import cau_hinh

GOC_API = "https://generativelanguage.googleapis.com/v1beta"
SO_LAN_THU_LAI = 6
TRAN_CHO_GIAY = 300
so_lan_429 = 0  # đếm để ghi vào KET-QUA.md


class LoiGemini(Exception):
    pass


def lay_khoa(khoa: str | None = None) -> str:
    """Khóa theo thứ tự: tham số (ERPNext lấy từ site_config.json) → biến môi trường → rag/.env."""
    if khoa:
        return khoa
    env: dict = {}
    file_env = cau_hinh.THU_MUC_RAG / ".env"
    if file_env.exists():
        for dong in file_env.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\s*([A-Z0-9_]+)\s*=\s*(.*)", dong)
            if m:
                env[m.group(1)] = m.group(2).strip().strip("\"'")
    # GEMINI_KHOA_DUNG=2 → dùng GEMINI_API_KEY2; mặc định 1 → GEMINI_API_KEY
    so = (os.getenv("GEMINI_KHOA_DUNG") or env.get("GEMINI_KHOA_DUNG") or "1").strip()
    ten = "GEMINI_API_KEY" if so == "1" else f"GEMINI_API_KEY{so}"
    khoa = os.getenv(ten) or env.get(ten)
    if not khoa:
        raise ValueError("Chưa cấu hình GEMINI_API_KEY (rag/.env hoặc site_config.json: gemini_api_key)")
    return khoa


def _cho_theo_loi(phan_hoi: requests.Response, lan: int) -> float:
    m = re.search(r'"retryDelay"\s*:\s*"(\d+(?:\.\d+)?)s"', phan_hoi.text)
    if m:
        return float(m.group(1)) + 1
    return min(15 * (2**lan), 90)


def _goi(duong: str, noi_dung: dict, khoa: str, so_lan_thu: int | None = None) -> dict:
    global so_lan_429
    so_lan_thu = so_lan_thu or SO_LAN_THU_LAI
    for lan in range(so_lan_thu):
        try:
            r = requests.post(
                f"{GOC_API}/{duong}",
                json=noi_dung,
                headers={"x-goog-api-key": khoa, "Content-Type": "application/json"},
                timeout=120,
            )
        except requests.RequestException as e:
            if lan < so_lan_thu - 1:
                time.sleep(5 * (lan + 1))
                continue
            raise LoiGemini(f"Lỗi mạng khi gọi Gemini: {type(e).__name__}") from None
        if r.status_code == 200:
            return r.json()
        if r.status_code in (429, 500, 503) and lan < so_lan_thu - 1:
            if r.status_code == 429:
                so_lan_429 += 1
            cho = _cho_theo_loi(r, lan)
            if cho > TRAN_CHO_GIAY:
                # retryDelay dài hàng giờ = hết hạn mức ngày: báo ngay, không treo job
                raise LoiGemini(f"Gemini trả {r.status_code}, bảo chờ {cho:.0f}s (hết hạn mức): {r.text[:300]}")
            time.sleep(cho)
            continue
        try:
            thong_bao = r.json()["error"]["message"]
        except Exception:
            thong_bao = r.text[:200]
        raise LoiGemini(f"Gemini trả {r.status_code}: {thong_bao}")
    raise LoiGemini("Gemini không phản hồi sau nhiều lần thử")


def tao_embedding(
    cac_van_ban: List[str], khoa: str | None = None, loai: str = "RETRIEVAL_DOCUMENT", tien_do=None, khi_xong_lo=None
) -> List[List[float]]:
    """Embedding cho nhiều văn bản. loai: RETRIEVAL_DOCUMENT khi nạp, RETRIEVAL_QUERY khi hỏi.

    khi_xong_lo(vi_tri_dau, cac_vector): gọi ngay sau mỗi lô thành công, để người gọi lưu phần đã có
    trước khi lô sau có thể lỗi (429 / mạng).
    """
    khoa = lay_khoa(khoa)
    model = cau_hinh.MODEL_EMBEDDING
    ket_qua: List[List[float]] = []
    lo = cau_hinh.KICH_THUOC_LO_EMBEDDING
    for i in range(0, len(cac_van_ban), lo):
        phan = cac_van_ban[i : i + lo]
        body = {
            "requests": [
                {
                    "model": f"models/{model}",
                    "content": {"parts": [{"text": t}]},
                    "taskType": loai,
                    "outputDimensionality": cau_hinh.SO_CHIEU_VECTOR,
                }
                for t in phan
            ]
        }
        du_lieu = _goi(f"models/{model}:batchEmbedContents", body, khoa)
        vector_lo = [e["values"] for e in du_lieu["embeddings"]]
        ket_qua.extend(vector_lo)
        if khi_xong_lo:
            khi_xong_lo(i, vector_lo)
        if tien_do:
            tien_do(len(ket_qua), len(cac_van_ban))
        if i + lo < len(cac_van_ban):
            time.sleep(cau_hinh.NGHI_GIUA_LO_GIAY)
    return ket_qua


def sinh_van_ban(chi_dan_he_thong: str, noi_dung: str, khoa: str | None = None, dang_json: bool = False,
                so_lan_thu: int | None = None) -> str:
    khoa = lay_khoa(khoa)
    cau_hinh_sinh = {"temperature": 0.1}
    if dang_json:
        cau_hinh_sinh["responseMimeType"] = "application/json"
    body = {
        "systemInstruction": {"parts": [{"text": chi_dan_he_thong}]},
        "contents": [{"role": "user", "parts": [{"text": noi_dung}]}],
        "generationConfig": cau_hinh_sinh,
    }
    du_lieu = _goi(f"models/{cau_hinh.MODEL_LLM}:generateContent", body, khoa, so_lan_thu)
    ung_vien = (du_lieu.get("candidates") or [{}])[0]
    cac_phan = (ung_vien.get("content") or {}).get("parts") or []
    return "".join(p.get("text", "") for p in cac_phan).strip()

"""Bước 6: Nạp tài liệu từ danh mục, tạo embedding và lưu kho đoạn ra JSON."""

import csv
import json
import os
from pathlib import Path
from typing import Dict, List
from dotenv import load_dotenv
from google import genai

from rag_core.trich import trich_tai_lieu
from rag_core.chia_doan import chia_doan_van_ban

THU_MUC_RAG = Path(__file__).resolve().parents[1]
GOC_DU_AN = THU_MUC_RAG.parent
FILE_DANH_MUC = THU_MUC_RAG / "danh_muc_tai_lieu.csv"
FILE_KHO_DOAN = THU_MUC_RAG / "du_lieu" / "kho_doan.json"


def tim_file_trong_kho(ten_file: str) -> Path | None:
    """Tìm file tài liệu theo tên trong TaiLieu_MRP_Locker."""
    thu_muc_tai_lieu = GOC_DU_AN / "TaiLieu_MRP_Locker"
    for path in thu_muc_tai_lieu.rglob(ten_file):
        if path.is_file():
            return path
    return None


def tao_embedding_batch(client: genai.Client, cac_van_ban: List[str]) -> List[List[float]]:
    """Tạo embedding cho danh sách đoạn văn bản bằng Gemini API."""
    ket_qua: List[List[float]] = []
    # Gọi từng batch nhỏ (tối đa 50 đoạn/lần) để tránh giới hạn kích thước request
    kich_thuoc_batch = 50
    for i in range(0, len(cac_van_ban), kich_thuoc_batch):
        batch = cac_van_ban[i : i + kich_thuoc_batch]
        resp = client.models.embed_content(
            model="gemini-embedding-001",
            contents=batch,
        )
        for emb in resp.embeddings:
            ket_qua.append(list(emb.values))
    return ket_qua


def nap_tat_ca() -> None:
    """Đọc danh mục, trích văn bản, chia đoạn, tạo embedding và lưu kho_doan.json."""
    load_dotenv(THU_MUC_RAG / ".env")
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Chưa cấu hình GEMINI_API_KEY trong rag/.env")

    client = genai.Client(api_key=api_key)

    if not FILE_DANH_MUC.exists():
        raise FileNotFoundError(f"Không tìm thấy {FILE_DANH_MUC}")

    tat_ca_doan: List[Dict] = []
    with open(FILE_DANH_MUC, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            ten_file = row["ten_file"].strip()
            khau = row["khau"].strip()
            vai_tro = [v.strip() for v in row["vai_tro_duoc_xem"].split(";") if v.strip()]

            duong_dan = tim_file_trong_kho(ten_file)
            if not duong_dan:
                print(f"[BỎ QUA] Không tìm thấy file: {ten_file}")
                continue

            cac_trang, trang_rong = trich_tai_lieu(duong_dan)
            if trang_rong:
                print(f"[CẢNH BÁO] {ten_file} có trang rỗng: {trang_rong}")

            doan_file = chia_doan_van_ban(
                cac_trang=cac_trang,
                ten_file=ten_file,
                khau=khau,
                vai_tro_duoc_xem=vai_tro,
            )
            tat_ca_doan.extend(doan_file)
            print(f"[ĐÃ ĐỌC] {ten_file}: {len(doan_file)} đoạn")

    if not tat_ca_doan:
        print("Không có đoạn văn bản nào để nạp.")
        return

    print(f"Đang tạo embedding cho {len(tat_ca_doan)} đoạn...")
    cac_van_ban = [d["van_ban"] for d in tat_ca_doan]
    vectors = tao_embedding_batch(client, cac_van_ban)

    for doan, vec in zip(tat_ca_doan, vectors):
        doan["vector"] = vec

    FILE_KHO_DOAN.parent.mkdir(parents=True, exist_ok=True)
    with open(FILE_KHO_DOAN, mode="w", encoding="utf-8") as f:
        json.dump(tat_ca_doan, f, ensure_ascii=False)

    print(f"Hoàn tất! Đã lưu {len(tat_ca_doan)} đoạn vào {FILE_KHO_DOAN}")


if __name__ == "__main__":
    nap_tat_ca()

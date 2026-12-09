"""Bước 8: Sinh câu trả lời có trích dẫn nguồn, chống hallucination."""

import argparse
import json
import os
import time
from pathlib import Path
from typing import Dict, List
from dotenv import load_dotenv
from google import genai
from google.genai import types

from rag_core.truy_hoi import truy_hoi

THU_MUC_RAG = Path(__file__).resolve().parents[1]

SYSTEM_PROMPT = """Bạn là trợ lý tra cứu tài liệu kỹ thuật và an toàn lao động cho xưởng cơ khí CKKLT.
Quy tắc bắt buộc:
1. CHỈ sử dụng thông tin có trong các đoạn tài liệu được cung cấp dưới đây để trả lời.
2. KHÔNG tự suy diễn, KHÔNG dùng kiến thức bên ngoài tài liệu.
3. Nếu các đoạn tài liệu không chứa thông tin để trả lời câu hỏi, hãy bắt đầu câu trả lời bằng cụm từ "KHÔNG TÌM THẤY:" và giải thích ngắn gọn là tài liệu được phép xem không có thông tin này.
4. Trả lời ngắn gọn, rõ ràng bằng tiếng Việt, kèm trích dẫn nguồn theo dạng [Tên file, trang X] ngay sau thông tin tương ứng."""


def tra_loi(cau_hoi: str, vai_tro: List[str], k: int = 5) -> Dict:
    """Hàm chuẩn (điểm nối với ERPNext): truy hồi và sinh câu trả lời kèm nguồn."""
    load_dotenv(THU_MUC_RAG / ".env")
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Chưa cấu hình GEMINI_API_KEY trong rag/.env")

    client = genai.Client(api_key=api_key)
    cac_doan = truy_hoi(cau_hoi=cau_hoi, vai_tro=vai_tro, k=k, client=client)

    if not cac_doan:
        return {
            "tra_loi": "Không tìm thấy tài liệu phù hợp trong phạm vi quyền truy cập của bạn.",
            "khong_tim_thay": True,
            "nguon": [],
        }

    ngu_canh = "\n\n".join(
        f"--- Nguồn: {d['tai_lieu']} | Trang {d['trang']} ---\n{d['van_ban']}"
        for d in cac_doan
    )
    prompt = f"Các đoạn tài liệu tham khảo:\n{ngu_canh}\n\nCâu hỏi của người dùng: {cau_hoi}"

    resp = None
    for lan in range(4):
        try:
            resp = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    temperature=0.1,
                ),
            )
            break
        except Exception as e:
            if lan < 3 and ("503" in str(e) or "429" in str(e) or "UNAVAILABLE" in str(e)):
                time.sleep(5 * (lan + 1))
                continue
            raise

    noi_dung_tra_loi = (resp.text or "").strip()
    khong_tim_thay = noi_dung_tra_loi.upper().startswith("KHÔNG TÌM THẤY")

    nguon = []
    if not khong_tim_thay:
        for d in cac_doan:
            nguon.append(
                {
                    "tai_lieu": d["tai_lieu"],
                    "trang": d["trang"],
                    "trich": d["van_ban"][:200] + ("..." if len(d["van_ban"]) > 200 else ""),
                }
            )

    return {
        "tra_loi": noi_dung_tra_loi,
        "khong_tim_thay": khong_tim_thay,
        "nguon": nguon,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Hỏi đáp tài liệu xưởng CKKLT (RAG)")
    parser.add_argument("cau_hoi", type=str, help="Câu hỏi bằng tiếng Việt")
    parser.add_argument(
        "--vai-tro",
        type=str,
        default="Tat ca",
        help="Danh sách vai trò cách nhau bởi dấu phẩy (vd: 'Tho Han,Tat ca')",
    )
    parser.add_argument("--k", type=int, default=5, help="Số đoạn truy hồi")
    args = parser.parse_args()

    ds_vai_tro = [v.strip() for v in args.vai_tro.split(",") if v.strip()]
    ket_qua = tra_loi(cau_hoi=args.cau_hoi, vai_tro=ds_vai_tro, k=args.k)
    print(json.dumps(ket_qua, ensure_ascii=False, indent=2))

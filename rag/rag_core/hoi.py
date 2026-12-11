"""Bước 8: Sinh câu trả lời có trích dẫn nguồn, chống hallucination."""

import argparse
import json
import re
from typing import Dict, List

from rag_core import cau_hinh, gemini
from rag_core.truy_hoi import truy_hoi

THU_MUC_RAG = cau_hinh.THU_MUC_RAG

SYSTEM_PROMPT = """Bạn là trợ lý tra cứu tài liệu kỹ thuật và an toàn lao động cho xưởng cơ khí CKKLT.
Quy tắc bắt buộc:
1. CHỈ sử dụng thông tin có trong các đoạn tài liệu được cung cấp dưới đây để trả lời.
2. KHÔNG tự suy diễn, KHÔNG dùng kiến thức bên ngoài tài liệu. Số liệu, đơn vị phải giữ đúng như trong đoạn.
3. Đọc hết mọi đoạn trước khi kết luận. Cùng một ý có thể được diễn đạt khác nhau (ví dụ "thay đĩa mài" và "thay thế phụ kiện"); có thể ghép thông tin từ nhiều đoạn. Đoạn có trả lời trực tiếp thì phải trả lời.
4. Chỉ khi KHÔNG đoạn nào chứa thông tin trả lời câu hỏi, hãy bắt đầu câu trả lời bằng cụm từ "KHÔNG TÌM THẤY:" rồi giải thích ngắn gọn là tài liệu được phép xem không có thông tin này. Không đoán thay.
5. Trả lời ngắn gọn, rõ ràng bằng tiếng Việt (tài liệu tiếng Anh hoặc tiếng Pháp thì dịch ý sang tiếng Việt), kèm trích dẫn nguồn theo đúng dạng [Tên file, trang X] ngay sau thông tin tương ứng."""

# Một tên file có thể kèm nhiều trang: "[a.pdf, trang 9]", "[a.pdf tr.9, tr.27, tr.28]"
MAU_TRICH_DAN = re.compile(r"([\w.\-]+\.(?:pdf|docx))((?:\s*[,;]?\s*(?:và\s*)?(?:trang|tr\.?)\s*\d+)+)", re.IGNORECASE)
MAU_SO_TRANG = re.compile(r"(?:trang|tr\.?)\s*(\d+)", re.IGNORECASE)


def tach_trich_dan(noi_dung: str) -> set:
    """Các cặp (tên file viết thường, số trang) mà câu trả lời đã trích dẫn."""
    return {(f.lower(), int(n)) for f, phan in MAU_TRICH_DAN.findall(noi_dung) for n in MAU_SO_TRANG.findall(phan)}


def _la_khong_tim_thay(noi_dung: str) -> bool:
    return noi_dung.lstrip("*_# \t\n").upper().startswith("KHÔNG TÌM THẤY")


def tra_loi(
    cau_hoi: str,
    vai_tro: List[str],
    k: int | None = None,
    kho_doan: List[Dict] | None = None,
    khoa: str | None = None,
) -> Dict:
    """Hàm chuẩn (điểm nối với ERPNext): truy hồi và sinh câu trả lời kèm nguồn.

    khoa: khóa Gemini do ERPNext truyền (đọc từ site_config.json); bỏ trống thì đọc biến môi trường / rag/.env.
    """
    khoa = gemini.lay_khoa(khoa)
    cac_doan = truy_hoi(cau_hoi=cau_hoi, vai_tro=vai_tro, k=k, khoa=khoa, kho_doan=kho_doan)

    if not cac_doan:
        return {
            "tra_loi": "Không tìm thấy tài liệu phù hợp trong phạm vi quyền truy cập của bạn.",
            "khong_tim_thay": True,
            "nguon": [],
            "da_truy_hoi": [],
            "rerank": False,
        }

    ngu_canh = "\n\n".join(
        f"--- Nguồn: {d['tai_lieu']} | Trang {d['trang']} ---\n{d['van_ban']}" for d in cac_doan
    )
    prompt = f"Các đoạn tài liệu tham khảo:\n{ngu_canh}\n\nCâu hỏi của người dùng: {cau_hoi}"
    noi_dung_tra_loi = gemini.sinh_van_ban(SYSTEM_PROMPT, prompt, khoa=khoa)
    khong_tim_thay = _la_khong_tim_thay(noi_dung_tra_loi)

    nguon = []
    if not khong_tim_thay:
        da_trich = tach_trich_dan(noi_dung_tra_loi)
        chon = [d for d in cac_doan if (d["tai_lieu"].lower(), int(d["trang"])) in da_trich] or cac_doan
        thay = set()
        for d in chon:
            khoa_doan = (d["tai_lieu"], d["trang"])
            if khoa_doan in thay:
                continue
            thay.add(khoa_doan)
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
        "da_truy_hoi": [
            {"tai_lieu": d["tai_lieu"], "trang": d["trang"], "diem": d["diem_cosine"], "diem_rerank": d.get("diem_rerank")}
            for d in cac_doan
        ],
        "rerank": all(d.get("rerank") for d in cac_doan),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Hỏi đáp tài liệu xưởng CKKLT (RAG)")
    parser.add_argument("cau_hoi", type=str, help="Câu hỏi bằng tiếng Việt")
    parser.add_argument(
        "--vai-tro",
        type=str,
        default="Tat ca",
        help="Danh sách vai trò cách nhau bởi dấu phẩy (vd: 'CKKLT Tổ trưởng,Manufacturing User'); '*' = xem tất cả",
    )
    parser.add_argument("--k", type=int, default=None, help="Số đoạn truy hồi (mặc định theo cau_hinh.py)")
    args = parser.parse_args()

    ds_vai_tro = [v.strip() for v in args.vai_tro.split(",") if v.strip()]
    ket_qua = tra_loi(cau_hoi=args.cau_hoi, vai_tro=ds_vai_tro, k=args.k)
    print(json.dumps(ket_qua, ensure_ascii=False, indent=2))

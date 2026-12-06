"""Bước 4: Trích xuất văn bản theo từng trang từ PDF và DOCX."""

from pathlib import Path
from typing import List, Tuple
from pypdf import PdfReader
from docx import Document


def trich_pdf(duong_dan: Path) -> Tuple[List[Tuple[int, str]], List[int]]:
    """Đọc file PDF, trả về (danh sách (số_trang, văn_bản), danh sách trang rỗng)."""
    reader = PdfReader(str(duong_dan))
    ket_qua: List[Tuple[int, str]] = []
    trang_rong: List[int] = []

    for idx, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        if not text:
            trang_rong.append(idx)
        else:
            ket_qua.append((idx, text))

    return ket_qua, trang_rong


def trich_docx(duong_dan: Path) -> Tuple[List[Tuple[int, str]], List[int]]:
    """Đọc file DOCX (coi toàn bộ là trang 1, kèm các bảng nếu có)."""
    doc = Document(str(duong_dan))
    phan_doan: List[str] = []

    for para in doc.paragraphs:
        t = para.text.strip()
        if t:
            phan_doan.append(t)

    for table in doc.tables:
        for row in table.rows:
            cells = [c.text.strip() for c in row.cells if c.text.strip()]
            if cells:
                phan_doan.append(" | ".join(cells))

    toan_bo = "\n".join(phan_doan).strip()
    if not toan_bo:
        return [], [1]
    return [(1, toan_bo)], []


def trich_tai_lieu(duong_dan: Path) -> Tuple[List[Tuple[int, str]], List[int]]:
    """Trích văn bản từ PDF hoặc DOCX dựa theo phần mở rộng."""
    ext = duong_dan.suffix.lower()
    if ext == ".pdf":
        return trich_pdf(duong_dan)
    if ext == ".docx":
        return trich_docx(duong_dan)
    raise ValueError(f"Định dạng chưa hỗ trợ: {duong_dan.name}")


if __name__ == "__main__":
    goc_du_an = Path(__file__).resolve().parents[2]
    thu_muc_tai_lieu = goc_du_an / "TaiLieu_MRP_Locker"

    cac_file = sorted(
        list(thu_muc_tai_lieu.rglob("*.pdf")) + list(thu_muc_tai_lieu.rglob("*.docx"))
    )

    if not cac_file:
        print("Không tìm thấy file PDF/DOCX nào trong TaiLieu_MRP_Locker.")
    else:
        for f in cac_file:
            trang_co_chu, trang_rong = trich_tai_lieu(f)
            tong_ky_tu = sum(len(t) for _, t in trang_co_chu)
            tong_trang = len(trang_co_chu) + len(trang_rong)
            print(f"- {f.name}: {tong_trang} trang | {tong_ky_tu:,} ký tự | trang rỗng: {trang_rong}")

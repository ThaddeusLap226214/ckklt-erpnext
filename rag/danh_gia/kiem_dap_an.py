"""Kiểm bộ câu hỏi KHÔNG cần khóa API: mỗi câu có thông tin phải có đoạn trích nguyên văn nằm đúng
trang của tài liệu nguồn, và vai trò hỏi phải được xem tài liệu đó; câu ngoài quyền phải thật sự bị chặn.

    python -X utf8 -m danh_gia.kiem_dap_an      (chạy từ thư mục rag/)
"""

import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rag_core import cau_hinh  # noqa: E402
from rag_core.nap import doc_danh_muc, tach_vai_tro  # noqa: E402
from rag_core.trich import trich_tai_lieu  # noqa: E402

FILE_CAU_HOI = Path(__file__).resolve().parent / "bo_cau_hoi.csv"


def chuan(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()


def main() -> int:
    vai_tro_tai_lieu = {r["ten_file"]: tach_vai_tro(r["vai_tro_duoc_xem"]) for r in doc_danh_muc()}
    cache: dict[str, dict[int, str]] = {}
    loi = 0
    with open(FILE_CAU_HOI, encoding="utf-8", newline="") as f:
        cau_hoi = list(csv.DictReader(f))
    for c in cau_hoi:
        loai = c["loai_kiem_tra"]
        vai_tro = {v.lower() for v in tach_vai_tro(c["vai_tro_hoi"])}
        if loai == "co_thong_tin":
            ten = c["tai_lieu_nguon"]
            duong_dan = cau_hinh.tim_file(ten)
            if not duong_dan:
                print(f"[LỖI] câu {c['id']}: không thấy file {ten}")
                loi += 1
                continue
            if ten not in cache:
                trang, _ = trich_tai_lieu(duong_dan)
                cache[ten] = {n: chuan(t) for n, t in trang}
            vb = cache[ten].get(int(c["trang_nguon"]), "")
            if chuan(c["trich_nguyen_van"]) not in vb:
                print(f"[LỖI] câu {c['id']}: trích nguyên văn không nằm ở {ten} trang {c['trang_nguon']}")
                loi += 1
            quyen = {q.lower() for q in vai_tro_tai_lieu.get(ten, [])}
            if "tat ca" not in quyen and not (vai_tro & quyen):
                print(f"[LỖI] câu {c['id']}: vai trò hỏi {sorted(vai_tro)} không được xem {ten}")
                loi += 1
        elif loai == "ngoai_quyen":
            # phải có ít nhất một tài liệu hạn chế mà vai trò này không xem được, và không có tài liệu nào
            # mở cho vai trò này mà trả lời được: kiểm phần sau bằng cham.py (cần khóa)
            han_che = [t for t, q in vai_tro_tai_lieu.items()
                       if "tat ca" not in {x.lower() for x in q} and not (vai_tro & {x.lower() for x in q})]
            if not han_che:
                print(f"[LỖI] câu {c['id']}: không có tài liệu nào bị chặn với vai trò {sorted(vai_tro)}")
                loi += 1
    dem = {}
    for c in cau_hoi:
        dem[c["loai_kiem_tra"]] = dem.get(c["loai_kiem_tra"], 0) + 1
    print(f"Đã kiểm {len(cau_hoi)} câu {dem}: {loi} lỗi")
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())

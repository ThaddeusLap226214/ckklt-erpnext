"""Dò khung hình trống trên ảnh slide NotebookLM: hình chữ nhật viền tối lớn nhất, bên trong sáng.

    python -X utf8 do_khung.py notebooklm-ra/xem-luot-1 01 02 ...   (in ra JSON tọa độ theo tỉ lệ 0..1)
"""

import json
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image


NGUONG = int(os.environ.get("NGUONG", "175"))


def runs(line, min_len):
    out, start = [], None
    for i, v in enumerate(line):
        if v and start is None:
            start = i
        elif not v and start is not None:
            if i - start >= min_len:
                out.append((start, i - 1))
            start = None
    if start is not None and len(line) - start >= min_len:
        out.append((start, len(line) - 1))
    return out


def do(path):
    g = np.asarray(Image.open(path).convert("L"), dtype=np.int16)
    h, w = g.shape
    m = g < NGUONG
    hseg = []
    for y in range(h):
        for a, b in runs(m[y], int(w * 0.12)):
            hseg.append((y, a, b))
    best = None
    for i, (y1, a1, b1) in enumerate(hseg):
        for y2, a2, b2 in hseg[i + 1:]:
            if y2 - y1 < h * 0.12 or abs(a1 - a2) > 8 or abs(b1 - b2) > 8:
                continue
            x0, x1 = min(a1, a2), max(b1, b2)
            # góc bo tròn: viền dọc có thể lệch ra ngoài đầu đoạn ngang tới ~14 px
            vung = m[y1 + 15:y2 - 15]
            cot_trai = [x for x in range(max(0, x0 - 16), x0 + 4) if vung[:, x].mean() > 0.85]
            cot_phai = [x for x in range(x1 - 3, min(w, x1 + 17)) if vung[:, x].mean() > 0.85]
            if not cot_trai or not cot_phai:
                continue
            x0, x1 = min(cot_trai), max(cot_phai)
            inner = g[y1 + 8:y2 - 8, x0 + 8:x1 - 8]
            if inner.size == 0 or (inner > 200).mean() < 0.93:
                continue
            area = (y2 - y1) * (x1 - x0)
            if best is None or area > best[0]:
                best = (area, x0, y1, x1, y2)
    if best is None:
        return None
    _, x0, y0, x1, y1 = best
    return {"x": round(x0 / w, 4), "y": round(y0 / h, 4), "w": round((x1 - x0) / w, 4), "h": round((y1 - y0) / h, 4),
            "ti_le": round((x1 - x0) / (y1 - y0), 3)}


if __name__ == "__main__":
    thu_muc = Path(sys.argv[1])
    kq = {s: do(thu_muc / f"{s}.png") for s in sys.argv[2:]}
    print(json.dumps(kq, ensure_ascii=False, indent=1))

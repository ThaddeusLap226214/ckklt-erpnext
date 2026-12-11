"""Bộ đệm vector theo khóa (băm văn bản + model + số chiều), ghi nối tiếp từng lô vào file JSON Lines.

Không phụ thuộc Frappe: dùng cho job nạp trong ERPNext (rag_nap.py) và kiểm thử. Mỗi dòng: {"k": khoa_cache, "v": [vector]}.
Ghi nối tiếp nên job chết giữa chừng chỉ có thể làm hỏng dòng cuối; dòng hỏng bị bỏ qua khi đọc.
"""

import json
import os
from pathlib import Path
from typing import Dict, List


class BoDemVector:
    def __init__(self, duong_dan: str | Path):
        self.duong_dan = Path(duong_dan)

    def doc(self) -> Dict[str, List[float]]:
        ket_qua: Dict[str, List[float]] = {}
        if not self.duong_dan.exists():
            return ket_qua
        with open(self.duong_dan, encoding="utf-8") as f:
            for dong in f:
                try:
                    muc = json.loads(dong)
                    ket_qua[muc["k"]] = muc["v"]
                except (ValueError, KeyError, TypeError):
                    continue
        return ket_qua

    def ghi(self, vectors: Dict[str, List[float]]) -> None:
        if not vectors:
            return
        self.duong_dan.parent.mkdir(parents=True, exist_ok=True)
        with open(self.duong_dan, mode="a", encoding="utf-8") as f:
            for khoa, vec in vectors.items():
                f.write(json.dumps({"k": khoa, "v": vec}) + "\n")
            f.flush()
            os.fsync(f.fileno())

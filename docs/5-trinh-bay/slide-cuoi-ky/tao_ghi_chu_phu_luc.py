"""Tạo ghi chú (notes) cho 40 trang phụ lục: trích nguyên mục tương ứng trong báo cáo cuối kỳ, đổi bảng thành dòng chữ.

    python -X utf8 tao_ghi_chu_phu_luc.py
Ra: GhiChu_PhuLuc.md (để đọc) và notebooklm-ra/ghi_chu_phu_luc.json (ghep_slide.py dùng).
"""

import json
import re
from pathlib import Path

GOC = Path(__file__).resolve().parent
BC = GOC.parent / "bao-cao-cuoi-ky"
P56 = (BC / "phan-5-6.md").read_text(encoding="utf-8")
P78 = (BC / "phan-7-8.md").read_text(encoding="utf-8", errors="replace")


def muc(van, dau, cap=None):
    """Lấy từ dòng tiêu đề bắt đầu bằng `dau` tới tiêu đề kế tiếp cùng cấp hoặc cao hơn."""
    m = re.search(r"^(#+) " + re.escape(dau) + r".*$", van, re.M)
    if not m:
        raise SystemExit(f"Không thấy mục: {dau}")
    n = cap or len(m.group(1))
    sau = re.search(r"^#{1,%d} " % n, van[m.end():], re.M)
    return van[m.start(): m.end() + (sau.start() if sau else len(van))]


def lam_sach(t):
    ra, tieu_de_bang = [], None
    for d in t.splitlines():
        s = d.strip()
        if not s or s.startswith("![") or s.startswith("[Slide") or s.startswith("**[Slide") or s == "---":
            continue
        if re.match(r"^\|[\s:|-]+\|$", s):
            continue
        if s.startswith("|"):
            o = [x.strip() for x in s.strip("|").split("|")]
            if tieu_de_bang is None:
                tieu_de_bang = o
                ra.append("[Bảng] " + " | ".join(o))
            else:
                ra.append("- " + " — ".join(x for x in o if x))
            continue
        tieu_de_bang = None
        s = re.sub(r"^#+\s*", "", s)
        ra.append(s)
    t = "\n".join(ra)
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
    t = re.sub(r"`([^`]*)`", r"\1", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    return t.strip()


def viec_con(khoi):
    m = re.search(r"^- \*\*" + re.escape(khoi) + r" .*$", P56, re.M)
    return lam_sach(m.group(0))


GHI = {}
for i, k in enumerate(["K3", "K4", "K5", "K6", "K8", "K9", "K10"], 1):
    GHI[f"PL-{i:02d}"] = "Phân rã khối (báo cáo mục 5.1):\n" + viec_con(k)

for so, m6 in zip(range(8, 16), ["6.2", "6.5", "6.6", "6.8", "6.9", "6.10", "6.11", "6.12"]):
    GHI[f"PL-{so:02d}"] = lam_sach(muc(P56, m6))

h3 = muc(P78, "H3.", 3)
GHI["PL-16"] = GHI["PL-17"] = lam_sach(h3)
for so, m8 in [(18, "8.1 "), (19, "8.3"), (21, "8.5"), (22, "8.4 "), (23, "8.7"), (24, "8.6"), (28, "8.8"), (29, "8.9"), (30, "8.10")]:
    t = muc(P78, m8)  # 8.1 đã gồm 8.1b, 8.4 đã gồm 8.4b (tiêu đề cấp dưới)
    GHI[f"PL-{so:02d}"] = lam_sach(t)
GHI["PL-20"] = "K4 mua hàng (báo cáo mục 6.4):\n" + lam_sach(muc(P56, "6.4"))
GHI["PL-25"] = lam_sach(muc(P78, "7.3"))
GHI["PL-26"] = lam_sach(muc(P78, "7.5"))
GHI["PL-27"] = GHI["PL-26"]

ANH = [("PL-31", "Báo giá đơn demo SAL-QTN-2026-00011 đã duyệt (việc 1, tài khoản kinhdoanh@)."),
       ("PL-32", "Đề nghị mua MAT-MR-2026-00005: 12 dòng, tự tính từ định mức × 100 trừ tồn; không có thép vì tồn 13.027 kg ≥ cần 2.257 kg (việc 4, kho@)."),
       ("PL-33", "Phiếu nhập MAT-PRE-2026-00015, lập từ đơn mua DH-26-1210-01 (việc 4, kho@)."),
       ("PL-34", "Hóa đơn mua ACC-PINV-2026-00011, nối đơn mua và phiếu nhập; thiếu một trong hai thì máy chặn (việc 4, ketoan@)."),
       ("PL-35", "Phiếu kho MAT-STE-2026-00061: nhập kho 100 tủ thành phẩm, giá 1 tủ 1.487.544,50 = giá thành định mức (việc 3, kho@). Ảnh chụp lúc đang mở hộp thoại nên nền tối."),
       ("PL-36", "Phiếu giao đợt 1 MAT-DN-2026-00014 (60 tủ), đã qua kinh doanh gửi → kế toán xác nhận → thủ kho ghi xuất (việc 5, kho@)."),
       ("PL-37", "Phiếu thu ACC-PAY-2026-00008: thu nốt 173.083.680 sau khi trừ cọc; hóa đơn về Paid (việc 2, 6, ketoan@)."),
       ("PL-38", "Hồ sơ lãi đơn PROJ-0016: gom chi phí của đơn Bệnh viện D (việc 6, ketoan@)."),
       ("PL-39", "Yêu cầu sửa máy ACC-ASR-2026-00001: giờ dừng 20,83 giờ, phụ tùng 3.200.000 không vốn hóa (việc 8, quandoc@)."),
       ("PL-40", "Chạy lại báo cáo Xuất Excel cho MISA sau khi chép số hóa đơn MISA về: 0 dòng, không xuất trùng (việc 11, ketoan@).")]
for ma, t in ANH:
    GHI[ma] = "Ảnh dự phòng khi demo trục trặc. " + t

(GOC / "notebooklm-ra").mkdir(exist_ok=True)
(GOC / "notebooklm-ra" / "ghi_chu_phu_luc.json").write_text(json.dumps(GHI, ensure_ascii=False, indent=1), encoding="utf-8")
md = ["# Ghi chú các trang phụ lục (trích báo cáo cuối kỳ)\n",
      "Tự sinh bằng `tao_ghi_chu_phu_luc.py`; nội dung đã nằm trong phần ghi chú (notes) của từng trang phụ lục.\n"]
for ma in sorted(GHI):
    md.append(f"\n## {ma}\n\n{GHI[ma]}\n")
(GOC / "GhiChu_PhuLuc.md").write_text("".join(md), encoding="utf-8")
print(len(GHI), "trang;", "ngắn nhất", min(len(v) for v in GHI.values()), "ký tự;", "dài nhất", max(len(v) for v in GHI.values()))

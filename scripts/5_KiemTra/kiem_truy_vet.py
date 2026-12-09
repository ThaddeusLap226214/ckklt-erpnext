"""Kiểm truy vết thiết kế module và sinh docs/3-module/TRUY-VET.md.

Chạy từ thư mục Project:  python -X utf8 scripts/5_KiemTra/kiem_truy_vet.py [--ma-nguon <thư mục chứa erpnext, frappe, hrms>]
Quy ước bảng mà script đọc: docs/3-module/README.md mục 3.
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
DOCS = PROJECT / "docs"
MODULE = DOCS / "3-module"
MA_GIAY = re.compile(r"\b(BH|SX|KHO|MUA|KT|NS|QL|ND)(\d+)\b")
DAI_GIAY = re.compile(r"\b(BH|SX|KHO|MUA|KT|NS|QL|ND)(\d+)\s*[–-]\s*(?:\1)?(\d+)\b")
MA_YC = re.compile(r"(?<![\d.])(\d+\.\d+)(?![\d.])")
BACKTICK = re.compile(r"`([^`]+)`")


def doc_bang(text):
    """Trả về danh sách bảng: mỗi bảng = (tiêu đề, [dòng]), dòng = dict cột → ô."""
    bang, cur = [], None
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            cur = None
            continue
        o = [c.strip() for c in s.strip("|").split("|")]
        if cur is None:
            cur = (o, [])
            bang.append(cur)
        elif all(re.fullmatch(r":?-{2,}:?", c) for c in o if c):
            continue
        else:
            cur[1].append(dict(zip(cur[0], o)))
    return bang


def tach_giay(cell):
    ma = set()
    for m in DAI_GIAY.finditer(cell):
        for n in range(int(m.group(2)), int(m.group(3)) + 1):
            ma.add(f"{m.group(1)}{n}")
    ma |= {a + b for a, b in MA_GIAY.findall(cell)}
    return ma


def danh_sach_giay():
    text = (DOCS / "1-ho-so-doanh-nghiep" / "MucLuc_TaiLieu_ChungTu.md").read_text(encoding="utf-8")
    return {a + b for a, b in re.findall(r"^\|\s*\**(BH|SX|KHO|MUA|KT|NS|QL|ND)(\d+)", text, re.M)}


def danh_sach_yc():
    text = (DOCS / "1-ho-so-doanh-nghiep" / "NhuCau.md").read_text(encoding="utf-8")
    return set(re.findall(r"^\|\s*\**([1-5]\.[1-4])", text, re.M))


def danh_sach_doctype(ma_nguon):
    ten = set()
    goc = [PROJECT / "apps"]
    if ma_nguon and ma_nguon.exists():
        goc.append(ma_nguon)
    for g in goc:
        for p in g.glob("**/doctype/*/*.json"):
            if p.stem != p.parent.name:
                continue
            try:
                d = json.loads(p.read_text(encoding="utf-8"))
            except (ValueError, UnicodeDecodeError):
                continue
            if isinstance(d, dict) and d.get("doctype") == "DocType" and d.get("name"):
                ten.add(d["name"])
    return ten


def danh_sach_ten_ma(ma_nguon):
    """Tên trường của mọi DocType + tên báo cáo, thư mục DocType, hàm Python — để kiểm tên trường/tên kỹ thuật agent ghi có thật."""
    ten = set()
    goc = [PROJECT / "apps"] + ([ma_nguon] if ma_nguon and ma_nguon.exists() else [])
    for g in goc:
        for p in g.glob("**/doctype/*/*.json"):
            ten.add(p.parent.name)
            try:
                d = json.loads(p.read_text(encoding="utf-8"))
            except (ValueError, UnicodeDecodeError):
                continue
            if isinstance(d, dict):
                ten |= {f.get("fieldname") for f in d.get("fields", []) if f.get("fieldname")}
        for p in g.glob("**/report/*/"):
            ten.add(p.name)
        for p in g.glob("**/*.py"):
            try:
                ten |= set(re.findall(r"^\s*def (\w+)", p.read_text(encoding="utf-8", errors="ignore"), re.M))
            except OSError:
                pass
    return ten


MUC_XAY = {"Có sẵn", "Thêm trường", "Cấu hình", "Code"}
MA_KY_THUAT = re.compile(r"^[a-z][a-z0-9_]*$")


def muc(text, so):
    """Cắt đoạn từ tiêu đề '## <so>.' tới tiêu đề '## ' kế tiếp."""
    m = re.search(rf"^## {so}\..*?$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ma-nguon", type=Path, default=PROJECT.parent / "ma-nguon-doc")
    args = ap.parse_args()

    giay, yc = danh_sach_giay(), danh_sach_yc()
    doctypes = danh_sach_doctype(args.ma_nguon)
    ten_ma = danh_sach_ten_ma(args.ma_nguon)
    noi = defaultdict(set)  # (khối, chiều) -> các khối đối tác
    loi, canh_bao = [], []
    if not args.ma_nguon.exists():
        canh_bao.append(f"Không thấy mã nguồn ERPNext ở {args.ma_nguon} — chỉ kiểm DocType của app ckklt.")

    ngoai = {}
    for tieu_de, dong in doc_bang(muc((MODULE / "README.md").read_text(encoding="utf-8"), 5)):
        for d in dong:
            for g in tach_giay(d.get("Giấy", "")):
                ngoai[g] = d.get("Vì sao", "")

    giay_viec = defaultdict(list)
    yc_viec = defaultdict(list)
    dt_viec = defaultdict(set)
    dt_moi = defaultdict(set)
    khoi_da_phan_ra, khoi_chua = [], []

    for f in sorted(MODULE.glob("K*/thiet-ke.md"), key=lambda p: int(re.match(r"K(\d+)", p.parent.name).group(1))):
        khoi = re.match(r"(K\d+)", f.parent.name).group(1)
        text = f.read_text(encoding="utf-8")
        bang1 = [b for b in doc_bang(muc(text, 1)) if {"Mã", "Giấy tờ", "Yêu cầu con", "Ai làm"} <= set(b[0])]
        if not bang1:
            khoi_chua.append(khoi)
            continue
        khoi_da_phan_ra.append(khoi)
        for d in bang1[0][1]:
            ma = d["Mã"].strip("* ")
            if not re.fullmatch(r"C\d+", ma):
                continue
            viec = f"{khoi}.{ma}"
            for g in tach_giay(d["Giấy tờ"]):
                if g not in giay:
                    loi.append(f"{viec}: mã giấy tờ {g} không có trong mục lục 73 giấy")
                giay_viec[g].append(viec)
            for y in MA_YC.findall(d["Yêu cầu con"]):
                if y not in yc:
                    loi.append(f"{viec}: yêu cầu con {y} không có trong NhuCau.md")
                yc_viec[y].append(viec)
            ai = d["Ai làm"]
            if re.search(r"·|;|\bvà\b|,", ai):
                canh_bao.append(f"{viec}: cột 'Ai làm' có vẻ nhiều vai trò ({ai}) — nguyên tắc 'một việc, một vai trò'")
        for tieu_de, dong in doc_bang(muc(text, 0)):
            if "Chiều" not in tieu_de or "Khối" not in tieu_de:
                continue
            for d in dong:
                chieu = d["Chiều"].strip("* ")
                ma_khoi = set(re.findall(r"K(\d+)", d["Khối"]))
                for a, b in re.findall(r"K(\d+)\s*[–-]\s*K(\d+)", d["Khối"]):
                    ma_khoi |= {str(n) for n in range(int(a), int(b) + 1)}
                if chieu in ("Nhận", "Giao"):
                    noi[(khoi, chieu)] |= {f"K{n}" for n in ma_khoi} - {khoi}
        m2 = muc(text, 2)
        if m2.strip() and "(chưa làm)" not in m2 and not m2.strip().startswith("Không có"):
            for m in re.finditer(r"^### (C\d+).*?$(.*?)(?=^### |\Z)", m2, re.M | re.S):
                doan = m.group(2)
                if "Neo:" not in doan or not re.search(r"Demo|Trình bày", doan):
                    loi.append(f"{khoi}.{m.group(1)}: mục ② thiếu dòng 'Neo:' ngày kịch bản hoặc nhãn Demo / Trình bày")
        for tieu_de, dong in doc_bang(muc(text, 3)):
            if "DocType" not in tieu_de:
                continue
            cot_truong = next((c for c in tieu_de if c.startswith("Trường")), None)
            for d in dong:
                vc = d.get("Việc con", "").strip("* ")
                if "Mức" in d and d["Mức"].strip("* ") and d["Mức"].strip("* ") not in MUC_XAY:
                    loi.append(f"{khoi}.{vc}: cột Mức = '{d['Mức']}' — phải là một trong {sorted(MUC_XAY)}")
                if cot_truong:
                    for tk in BACKTICK.findall(d.get(cot_truong, "")):
                        tk = tk.strip()
                        if MA_KY_THUAT.fullmatch(tk) and not tk.startswith("ckklt") and tk not in ten_ma:
                            loi.append(f"{khoi}.{vc}: tên trường / tên kỹ thuật `{tk}` không thấy trong mã nguồn (không phải Custom Field `ckklt_…`)")
                viec_cell = next((d[k] for k in ("Việc con", "Mã") if k in d), "")
                viec = f"{khoi}.{viec_cell.strip('* ')}" if re.fullmatch(r"\**C\d+\**", viec_cell) else khoi
                for t in BACKTICK.findall(d["DocType"]):
                    if t.startswith("+"):
                        dt_moi[t[1:].strip()].add(viec)
                    elif t not in doctypes:
                        loi.append(f"{viec}: DocType `{t}` không có trong mã nguồn")
                    else:
                        dt_viec[t].add(viec)

    for (a, chieu), doi_tac in sorted(noi.items()):
        nguoc = "Nhận" if chieu == "Giao" else "Giao"
        for b in sorted(doi_tac):
            if (b, nguoc) in noi or (b, "Giao") in noi or (b, "Nhận") in noi:
                if a not in noi.get((b, nguoc), set()):
                    canh_bao.append(f"Chỗ nối: {a} ghi '{chieu}' với {b}, nhưng {b} không ghi '{nguoc}' với {a} (mục 0)")
    if khoi_da_phan_ra:
        for g in sorted(giay - set(giay_viec) - set(ngoai), key=lambda x: (re.match(r"\D+", x).group(), int(re.search(r"\d+", x).group()))):
            loi.append(f"Giấy tờ {g} chưa thuộc việc con nào và không ghi ngoài phạm vi")
        for y in sorted(yc - set(yc_viec)):
            loi.append(f"Yêu cầu con {y} chưa có việc con nào phục vụ")

    def khoa_giay(x):
        return (re.match(r"\D+", x).group(), int(re.search(r"\d+", x).group()))

    out = ["# Truy vết — sinh tự động bởi `scripts/5_KiemTra/kiem_truy_vet.py` (không sửa tay)", "",
           f"Khối đã phân rã: {', '.join(khoi_da_phan_ra) or '—'} · chưa: {', '.join(khoi_chua) or '—'} · "
           f"giấy tờ {len(giay)} · yêu cầu con {len(yc)} · DocType trong mã nguồn {len(doctypes)}", "",
           f"**Kết quả: {len(loi)} lỗi, {len(canh_bao)} cảnh báo.**", ""]
    if loi:
        out += ["## Lỗi", ""] + [f"- {x}" for x in loi] + [""]
    if canh_bao:
        out += ["## Cảnh báo", ""] + [f"- {x}" for x in canh_bao] + [""]
    out += ["## 1. Giấy tờ → việc con", "", "| Giấy | Việc con |", "|---|---|"]
    for g in sorted(giay, key=khoa_giay):
        v = ", ".join(giay_viec[g]) if g in giay_viec else (f"ngoài phạm vi — {ngoai[g]}" if g in ngoai else "**chưa có**")
        out.append(f"| {g} | {v} |")
    out += ["", "## 2. Yêu cầu con → việc con", "", "| Yêu cầu con | Việc con |", "|---|---|"]
    for y in sorted(yc):
        out.append(f"| {y} | {', '.join(yc_viec[y]) or '**chưa có**'} |")
    out += ["", "## 3. DocType → việc con (từ mục ③ tin học hóa)", "", "| DocType | Việc con |", "|---|---|"]
    for t in sorted(dt_viec):
        out.append(f"| `{t}` | {', '.join(sorted(dt_viec[t]))} |")
    for t in sorted(dt_moi):
        out.append(f"| `{t}` (mới, tự tạo) | {', '.join(sorted(dt_moi[t]))} |")
    (MODULE / "TRUY-VET.md").write_text("\n".join(out) + "\n", encoding="utf-8")

    print(f"Khối đã phân rã: {khoi_da_phan_ra} · chưa: {khoi_chua}")
    print(f"{len(loi)} lỗi, {len(canh_bao)} cảnh báo → docs/3-module/TRUY-VET.md")
    for x in loi + canh_bao:
        print(" -", x)
    sys.exit(1 if loi else 0)


if __name__ == "__main__":
    main()

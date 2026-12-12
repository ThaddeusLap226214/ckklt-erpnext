"""Vẽ các hình H01–H28 cho slide cuối kỳ: HTML → PNG bằng Chrome headless, tỉ lệ đúng khung đã đo.

    python -X utf8 ve_hinh.py            (vẽ tất cả)
    python -X utf8 ve_hinh.py H09 H10    (vẽ vài hình)
Kết quả: hinh/Hxx.png. Tỉ lệ khung lấy từ notebooklm-ra/khung-luot-*.json (do_khung.py).
"""

import html
import math
import subprocess
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent
RA = GOC / "hinh"
TAM = RA / "_html"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
W = 1600

MAU = {
    "san": ("#2b5797", "#dce8f7"),     # có sẵn ERPNext / Frappe HR
    "xay": ("#c8641a", "#fde3cf"),     # nhóm tự xây
    "ngoai": ("#2f8f55", "#dff1e4"),   # bên ngoài
    "nguoi": ("#5b6472", "#eceff3"),   # người dùng, vai trò
    "ha": ("#a07c00", "#fff1b8"),      # hạ tầng
    "loi": ("#c0392b", "#fde2e2"),     # vấn đề, bị chặn
    "trang": ("#5b6472", "#ffffff"),
    "dam": ("#ffffff", "#2b5797"),     # nhấn đậm
}

# (tỉ lệ rộng/cao của khung, phần chiều rộng slide khung chiếm)
KHUNG = {
    "H01": (2.44, 0.888), "H02": (1.553, 0.562), "H03": (1.405, 0.508), "H04": (1.405, 0.508),
    "H05": (1.405, 0.508), "H06": (1.405, 0.508), "H07": (1.553, 0.562), "H08": (3.964, 0.900),
    "H09": (1.696, 0.560), "H10": (1.696, 0.560), "H11": (1.696, 0.560), "H12": (1.696, 0.560),
    "H13": (1.696, 0.560), "H14": (1.696, 0.560),
    "H15": (1.63, 0.591), "H16": (1.472, 0.589), "H17": (1.472, 0.589), "H18": (1.472, 0.589),
    "H19": (2.438, 0.916), "H20": (1.469, 0.589), "H21": (1.469, 0.589), "H22": (2.284, 0.916),
    "H23": (2.284, 0.916), "H24": (2.284, 0.916), "H25": (2.284, 0.916), "H26": (3.189, 0.916),
    "H27": (1.108, 0.443), "H28": (1.108, 0.442),
}


def e(s):
    return html.escape(str(s))


def chu(t):
    """Dòng đầu đậm, các dòng sau thường; '|' để xuống dòng."""
    dong = str(t).split("|")
    out = f"<b>{e(dong[0])}</b>"
    for d in dong[1:]:
        out += f"<br><span class='p'>{e(d)}</span>"
    return out


def trang(ten, than, cao, f):
    css = f"""
    *{{box-sizing:border-box;margin:0;padding:0}}
    body{{width:{W}px;height:{cao}px;background:#fff;font-family:'Segoe UI',Arial,sans-serif;color:#1f2937;
         font-size:{f}px;line-height:1.25;overflow:hidden;position:relative}}
    .o{{position:absolute;border:3px solid;border-radius:14px;display:flex;align-items:center;justify-content:center;
        text-align:center;padding:6px 10px}}
    .p{{font-weight:400;font-size:0.86em;opacity:.92}}
    .lane{{position:absolute;left:0;border-top:2px dashed #cfd6df}}
    .lane-n{{position:absolute;left:0;display:flex;align-items:center;justify-content:center;text-align:center;
            background:#eceff3;color:#3b4250;font-weight:700;border-right:3px solid #5b6472}}
    svg{{position:absolute;left:0;top:0}}
    """
    doc = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{than}</body></html>"
    TAM.mkdir(parents=True, exist_ok=True)
    p = TAM / f"{ten}.html"
    p.write_text(doc, encoding="utf-8")
    out = RA / f"{ten}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={W},{cao}", f"--screenshot={out}", p.as_uri()],
                   check=True, capture_output=True)
    print("đã vẽ", out.name, f"{W}x{cao}")


def co_chu(ten):
    ti_le, rong = KHUNG[ten]
    cao = round(W / ti_le)
    s = W / (rong * 1920)
    return cao, s


def hop(x, y, w, h, t, k="san", f=None, extra=""):
    vien, nen = MAU[k]
    mau_chu = "#ffffff" if k == "dam" else "#1f2937"
    fs = f"font-size:{f}px;" if f else ""
    return (f"<div class='o' style='left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;"
            f"border-color:{vien};background:{nen};color:{mau_chu};{fs}{extra}'><div>{chu(t)}</div></div>")


def cat(cx, cy, w, h, dx, dy, pad=6):
    tx = (w / 2 + pad) / abs(dx) if dx else math.inf
    ty = (h / 2 + pad) / abs(dy) if dy else math.inf
    t = min(tx, ty)
    return cx + dx * t, cy + dy * t


def mui_ten(boxes, canh, f):
    s = []
    for c in canh:
        a, b = c[0], c[1]
        nhan = c[2] if len(c) > 2 else ""
        kieu = c[3] if len(c) > 3 else ""
        ax, ay, aw, ah = boxes[a]
        bx, by, bw, bh = boxes[b]
        acx, acy, bcx, bcy = ax + aw / 2, ay + ah / 2, bx + bw / 2, by + bh / 2
        dx, dy = bcx - acx, bcy - acy
        x1, y1 = cat(acx, acy, aw, ah, dx, dy)
        x2, y2 = cat(bcx, bcy, bw, bh, -dx, -dy)
        mau = "#c0392b" if kieu == "do" else "#3b4250"
        net = "stroke-dasharray='10 8'" if kieu in ("dut", "do") else ""
        mk = "md" if kieu == "do" else "m"
        s.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='{mau}' stroke-width='3.5' "
                 f"{net} marker-end='url(#{mk})'/>")
        if nhan:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            s.append(f"<text x='{mx:.0f}' y='{my - 8:.0f}' text-anchor='middle' font-size='{f * 0.78:.0f}' "
                     f"font-style='italic' fill='{mau}' stroke='#fff' stroke-width='7' paint-order='stroke'>{e(nhan)}</text>")
    return s


def svg(cao, phan):
    defs = ("<defs><marker id='m' markerWidth='12' markerHeight='12' refX='10' refY='6' orient='auto'>"
            "<path d='M0,0 L12,6 L0,12 z' fill='#3b4250'/></marker>"
            "<marker id='md' markerWidth='12' markerHeight='12' refX='10' refY='6' orient='auto'>"
            "<path d='M0,0 L12,6 L0,12 z' fill='#c0392b'/></marker></defs>")
    return f"<svg width='{W}' height='{cao}'>{defs}{''.join(phan)}</svg>"


def luoi(ten, cot, hang, nut, canh, lanes=None, nhan_lane=0.13, dem=0.10, f_he=17, chu_lane=None):
    """Sơ đồ trên lưới: nut = [(id, c, r, cw, rh, text, kieu)], lanes = tên làn theo hàng."""
    cao, s = co_chu(ten)
    f = round(f_he * s)
    trai = W * nhan_lane if lanes else 0
    cw = (W - trai) / cot
    rh = cao / hang
    than, boxes = [], {}
    if lanes:
        for i, ln in enumerate(lanes):
            than.append(f"<div class='lane' style='top:{i * rh:.0f}px;width:{W}px;height:{rh:.0f}px'></div>")
            than.append(f"<div class='lane-n' style='top:{i * rh + 4:.0f}px;width:{trai - 12:.0f}px;height:{rh - 8:.0f}px;"
                        f"font-size:{(chu_lane or f):.0f}px'>{e(ln)}</div>")
    for (i, c, r, w_, h_, t, k) in nut:
        x = trai + c * cw + cw * dem / 2
        y = r * rh + rh * dem / 2
        w = w_ * cw - cw * dem
        h = h_ * rh - rh * dem
        boxes[i] = (x, y, w, h)
        than.append(hop(x, y, w, h, t, k))
    than.append(svg(cao, mui_ten(boxes, canh, f)))
    trang(ten, "".join(than), cao, f)


def cay(ten, goc, con, dam=(), vai_tro=""):
    cao, s = co_chu(ten)
    f = round(21 * s)
    n = len(con)
    gx, gw = W * 0.03, W * 0.30
    cx, cw2 = W * 0.42, W * 0.55
    khoang = cao * 0.92 / n
    ch = min(khoang * 0.82, f * 3.2)
    y0 = (cao - khoang * n) / 2
    than = [hop(gx, cao / 2 - cao * 0.17, gw, cao * 0.34, goc + (f"|{vai_tro}" if vai_tro else ""), "dam", f=round(f * 1.05))]
    duong = []
    xg = gx + gw
    xm = (xg + cx) / 2
    for i, t in enumerate(con):
        y = y0 + i * khoang + (khoang - ch) / 2
        k = "san" if i in dam else "trang"
        extra = "justify-content:flex-start;text-align:left;" + ("font-weight:700;" if i in dam else "")
        than.append(hop(cx, y, cw2, ch, t, k, extra=extra))
        duong.append(f"<path d='M{xg:.0f},{cao / 2:.0f} H{xm:.0f} V{y + ch / 2:.0f} H{cx - 4:.0f}' fill='none' "
                     f"stroke='#8a94a3' stroke-width='3'/>")
    than.append(svg(cao, duong))
    trang(ten, "".join(than), cao, f)


def tang(ten, cac_tang, f_he=16):
    """Tháp tầng xây: cac_tang từ dưới lên = [(nhãn, [(chip, kieu), ...])]."""
    cao, s = co_chu(ten)
    f = round(f_he * s)
    n = len(cac_tang)
    rh = cao / n
    than = []
    for i, (nhan, chips) in enumerate(cac_tang):
        y = cao - (i + 1) * rh
        than.append(hop(W * 0.005, y + rh * 0.07, W * 0.19, rh * 0.86, nhan, "dam", f=round(f * 0.95)))
        o = "".join(f"<span style='display:inline-block;border:2.5px solid {MAU[k][0]};background:{MAU[k][1]};"
                    f"border-radius:10px;padding:3px 10px;margin:3px 5px;'>{e(c)}</span>" for c, k in chips)
        than.append(f"<div style='position:absolute;left:{W * 0.205:.0f}px;top:{y + rh * 0.04:.0f}px;width:{W * 0.79:.0f}px;"
                    f"height:{rh * 0.92:.0f}px;display:flex;align-items:center;flex-wrap:wrap;align-content:center;"
                    f"background:{'#f7f9fc' if i % 2 else '#ffffff'};border-radius:10px;font-size:{f}px'>{o}</div>")
    trang(ten, "".join(than), cao, f)


# ------------------------------------------------------------------ các hình

def H01():
    b = [("Phân rã khối", "bảng việc con"), ("Fit-gap thô", "module dùng / bỏ"), ("Tiêu chí chấp nhận", "kịch bản có số tính tay"),
         ("Quy trình nghiệp vụ", "bước từng việc con"), ("Tin học hóa", "DocType + mức xây"), ("Luồng chứng từ", "chỗ nối khối khác"),
         ("Dựng", "cấu hình trên ERPNext"), ("Nghiệm thu", "số máy = số tính tay"), ("Học, ôn, slide", "nói lại được")]
    nut, canh = [], []
    for i, (t, p) in enumerate(b):
        if i < 5:
            c, r = i, 0
        else:
            c, r = 4 - (i - 5), 1
        k = "xay" if i in (6,) else ("ngoai" if i == 7 else "san")
        nut.append((i, c, r, 1, 1, f"{i + 1}. {t}|{p}", k))
        if i:
            canh.append((i - 1, i))
    luoi("H01", 5, 2, nut, canh, dem=0.14, f_he=30)


def H02():
    du = [("K1", 11), ("K2", 7), ("K3", 10), ("K4", 6), ("K5", 5), ("K6", 10), ("K7", 5), ("K8", 4), ("K9", 5), ("K10", 4)]
    cao, s = co_chu("H02")
    f = round(17 * s)
    day, dinh = cao * 0.84, cao * 0.10
    cw = W / len(du)
    phan = []
    for i, (k, n) in enumerate(du):
        h = (day - dinh) * n / 11
        x = i * cw + cw * 0.18
        phan.append(f"<rect x='{x:.0f}' y='{day - h:.0f}' width='{cw * 0.64:.0f}' height='{h:.0f}' rx='8' fill='#2b5797'/>")
        phan.append(f"<text x='{x + cw * 0.32:.0f}' y='{day - h - 12:.0f}' text-anchor='middle' font-size='{f * 1.3:.0f}' "
                    f"font-weight='700' fill='#1f2937'>{n}</text>")
        phan.append(f"<text x='{x + cw * 0.32:.0f}' y='{day + f * 1.4:.0f}' text-anchor='middle' font-size='{f * 1.1:.0f}' "
                    f"fill='#3b4250'>{k}</text>")
    phan.append(f"<line x1='0' y1='{day}' x2='{W}' y2='{day}' stroke='#8a94a3' stroke-width='3'/>")
    trang("H02", svg(cao, phan), cao, f)


def H03():
    cay("H03", "K1 Bán hàng & công nợ khách|11 việc con",
        ["C1 Giữ danh mục khách hàng", "C2 Ghi yêu cầu của khách", "C3 Lập báo giá, hứa ngày giao lần 1",
         "C4 Duyệt báo giá đơn gấp", "C5 Chốt đơn, giữ hàng (hứa lần 2)", "C6 Yêu cầu xuất hàng",
         "C7 Xác nhận điều kiện thanh toán trước khi xuất", "C8 Lập hóa đơn bán", "C9 Ghi tiền khách trả",
         "C10 Đối chiếu công nợ khách, đại lý", "C11 Tiếp nhận bảo hành"], dam=(2, 3, 4, 6))


def H04():
    cay("H04", "K2 Kế hoạch & sản xuất|7 việc con",
        ["C1 Lập kế hoạch sản xuất tuần", "C2 Ra lệnh sản xuất tuần", "C3 Giao việc ngày theo trạm",
         "C4 Ghi sản lượng từng công đoạn", "C5 Ghi sổ giao ca", "C6 Đề nghị lĩnh vật tư theo lệnh",
         "C7 Báo hỏng, làm lại"], dam=(0, 1, 2, 3))


def H05():
    cay("H05", "K7 Sản phẩm, giá thành & lãi đơn|5 việc con",
        ["C1 Giữ định mức 7 mẫu tủ", "C2 Tính giá thành chuẩn", "C3 Đặt giá bán theo kênh",
         "C4 Tính lãi dự kiến, phụ phí đơn gấp", "C5 Tính lãi thực từng đơn"], dam=(3, 4))


def H06():
    du = [("K1", "Bán hàng & công nợ khách", 11, "Lập"), ("K2", "Kế hoạch & sản xuất", 7, "Lập"),
          ("K3", "Kho & giao hàng", 10, "Lập"), ("K4", "Mua hàng & công nợ NCC", 6, "Lập"),
          ("K5", "Máy & bảo trì", 5, "Tuấn Anh"), ("K6", "Nhân sự – chấm công – lương", 10, "Tuấn Anh"),
          ("K7", "Sản phẩm, giá thành & lãi đơn", 5, "Lập"), ("K8", "Báo cáo", 4, "Kim"),
          ("K9", "Đồng bộ kế toán MISA", 5, "Kim"), ("K10", "Tài liệu & tra cứu (RAG)", 4, "Kim")]
    mau = {"Lập": "san", "Tuấn Anh": "xay", "Kim": "ngoai"}
    nut = [(i, i % 2, i // 2, 1, 1, f"{k} · {n} việc con|{t} · {ng}", mau[ng]) for i, (k, t, n, ng) in enumerate(du)]
    luoi("H06", 2, 5, nut, [], dem=0.07, f_he=17)


def H07():
    dung = [("Selling", "Bán hàng"), ("Stock", "Kho"), ("Manufacturing", "Sản xuất"), ("Assets", "Tài sản"), ("Setup", "Thiết lập")]
    mot_phan = [("Buying", "Mua hàng"), ("Accounts", "Kế toán"), ("Projects", "Dự án"), ("Support", "Bảo hành")]
    bo = [("CRM", ""), ("Quality Mgmt", ""), ("Maintenance", "bảo trì cho khách"), ("Subcontracting", ""), ("Utilities", ""),
          ("Portal", ""), ("Communication", ""), ("Telephony", ""), ("Bulk Transaction", ""), ("EDI", ""),
          ("ERPNext Integrations", ""), ("Regional", "thuế Nam Phi, UAE")]
    o = [(t, p, "san", "") for t, p in dung] + [(t, p + " (một phần)", "san", "border-style:dashed;") for t, p in mot_phan] + \
        [(t, p, "nguoi", "opacity:.7;") for t, p in bo]
    cao, s = co_chu("H07")
    f = round(17 * s)
    cot, hang = 5, 5
    cw, rh = W * 0.80 / cot, cao / hang
    than = []
    for i, (t, p, k, ex) in enumerate(o):
        c, r = i % cot, i // cot
        than.append(hop(c * cw + 6, r * rh + 6, cw - 12, rh - 12, t + (f"|{p}" if p else ""), k, extra=ex))
    than.append(hop(W * 0.81, cao * 0.06, W * 0.18, cao * 0.40, "Frappe HR|app riêng · dùng cho K6", "xay"))
    than.append(hop(W * 0.81, cao * 0.52, W * 0.18, cao * 0.42, "9 dùng · 12 bỏ|xanh = dùng · nét đứt = một phần · xám = bỏ", "trang"))
    trang("H07", "".join(than), cao, f)


def H08():
    cao, s = co_chu("H08")
    f = round(30 * s)
    bac = [("1. Có sẵn", "Tạo đơn bán từ báo giá", "san"), ("2. Thêm trường", "Ô \"Đơn lớn/gấp\" trên báo giá", "xay"),
           ("3. Cấu hình", "Luồng duyệt báo giá đơn gấp", "xay"), ("4. Code", "Hàm tính lãi dự kiến khi lưu báo giá", "xay")]
    cw = W / 4
    than = []
    for i, (t, p, k) in enumerate(bac):
        h = cao * (0.40 + 0.18 * i)
        than.append(hop(i * cw + 8, cao - h, cw - 16, h - 6, f"{t}|{p}", k))
    than.append(f"<div style='position:absolute;left:12px;top:8px;font-size:{f}px;color:#3b4250'>"
                f"<b>ít đụng mã</b> → <b>nhiều mã</b> · dùng mức thấp trước</div>")
    trang("H08", "".join(than), cao, f)


def H09():
    lanes = ["Khách", "Kinh doanh", "Quản đốc", "Giám đốc"]
    nut = [("a", 0, 0, 1, 1, "Gọi đặt 80 tủ|08:40, giao trước 02/12", "nguoi"),
           ("b", 1, 1, 1, 1, "Hỏi quản đốc có kịp không|09:10", "trang"),
           ("c", 2, 2, 1, 1, "Trả lời: thiếu 58 tủ|dồn 40, tăng ca 18 · 11:30", "trang"),
           ("d", 3, 1, 1, 1, "Cộng chi phí phát sinh tay|tăng ca, xe thuê, cước thép", "loi"),
           ("e", 4, 3, 1, 1, "Chọn phụ phí ~12%|\"theo kinh nghiệm\"", "loi"),
           ("f", 5, 1, 1, 1, "Gửi báo giá qua Zalo", "trang"),
           ("g", 5, 0, 1, 1, "Đồng ý 17:30", "nguoi")]
    canh = [("a", "b"), ("b", "c"), ("c", "d"), ("d", "e"), ("e", "f"), ("f", "g")]
    luoi("H09", 6, 4, nut, canh, lanes=lanes, f_he=19)


def H10():
    lanes = ["Kinh doanh", "Máy (ERPNext)", "Giám đốc"]
    nut = [("a", 0, 0, 1, 1, "Mở báo giá, tick Đơn lớn/gấp|nhập tăng ca, xe, cước thép", "san"),
           ("b", 1, 1, 1, 1, "Khi lưu: tính lãi|hòa vốn 1,14%", "xay"),
           ("c", 2, 0, 1, 1, "Bấm \"Gửi giám đốc duyệt\"|chỉ hiện với đơn gấp", "xay"),
           ("d", 3, 2, 1, 1, "Nhập phụ phí 12%|bấm \"Giám đốc duyệt\"", "san"),
           ("e", 4, 1, 1, 1, "Dưới hòa vốn, không lý do|→ chặn", "loi"),
           ("f", 4, 2, 1, 1, "Đủ điều kiện → thêm dòng phụ phí|lãi dự kiến 21.790.950,50", "xay"),
           ("g", 5, 0, 1, 1, "Tạo → Đơn bán", "san")]
    canh = [("a", "b"), ("b", "c"), ("c", "d"), ("d", "e", "", "do"), ("d", "f"), ("f", "g")]
    luoi("H10", 6, 3, nut, canh, lanes=lanes, f_he=19)


def H11():
    lanes = ["Kinh doanh", "Quản đốc", "Thủ kho", "Kế toán", "Giám đốc"]
    nut = [("a", 0, 1, 1, 1, "Kế hoạch tuần Excel|gửi Zalo thứ Bảy", "loi"),
           ("b", 1, 0, 1, 1, "Hỏi đơn gấp|chờ 2 giờ 20 phút", "loi"),
           ("c", 2, 1, 1, 1, "Phát lệnh tuần|viết bảng trắng", "trang"),
           ("d", 2, 2, 1, 1, "Cộng thép đã xuất tuần trước|lập đề nghị mua", "trang"),
           ("e", 3, 3, 1, 1, "Hỏi giá NCC qua Zalo|lập đơn mua", "trang"),
           ("f", 4, 4, 1, 1, "\"Ok\" qua Zalo", "loi"),
           ("g", 5, 3, 1, 1, "Gửi NCC|khớp hóa đơn bằng mắt", "loi")]
    canh = [("a", "b"), ("b", "c"), ("c", "d"), ("d", "e"), ("e", "f"), ("f", "g")]
    luoi("H11", 6, 5, nut, canh, lanes=lanes, f_he=18)


def H12():
    lanes = ["Quản đốc", "Tổ trưởng", "Thủ kho", "Kế toán", "Giám đốc"]
    nut = [("a", 0, 0, 1, 1, "Kế hoạch SX theo đơn|Production Plan", "san"),
           ("b", 1, 0, 1, 1, "3 lệnh SX|tự sinh 78 phiếu công đoạn", "san"),
           ("c", 2, 1, 1, 1, "Ghi số lượng|cuối ca", "san"),
           ("d", 1, 2, 1, 1, "Đề nghị mua 12 dòng|tự tính từ định mức", "san"),
           ("e", 2, 3, 1, 1, "Đơn mua 34.533.088|gửi giám đốc duyệt", "xay"),
           ("f", 3, 4, 1, 1, "Duyệt bằng nút", "xay"),
           ("g", 4, 2, 1, 1, "Phiếu nhập", "san"),
           ("h", 5, 3, 1, 1, "Hóa đơn mua|thiếu đơn / phiếu nhập → chặn", "xay")]
    canh = [("a", "b"), ("b", "c"), ("a", "d"), ("d", "e"), ("e", "f"), ("f", "g"), ("g", "h")]
    luoi("H12", 6, 5, nut, canh, lanes=lanes, f_he=18)


def H13():
    lanes = ["Quản đốc", "Người lao động", "Giám đốc", "Hành chính", "Kế toán"]
    nut = [("a", 0, 0, 1, 1, "Thiếu 18 tủ → phiếu tăng ca|4 giờ × 10 người", "trang"),
           ("b", 1, 1, 1, 1, "Ký đồng ý", "trang"),
           ("c", 2, 2, 1, 1, "Duyệt 11:30", "trang"),
           ("d", 3, 3, 1, 1, "Gộp file chấm công|kiểm trần 14:00", "loi"),
           ("e", 4, 3, 1, 1, "Sau tăng ca|ghi giờ thực vào sổ", "trang"),
           ("f", 5, 4, 1, 1, "40 × 76.000|= 3.040.000 vào đơn", "trang")]
    canh = [("a", "b"), ("b", "c"), ("c", "d", "duyệt trước, kiểm sau", "do"), ("d", "e"), ("e", "f")]
    luoi("H13", 6, 5, nut, canh, lanes=lanes, f_he=18)


def H14():
    lanes = ["Hành chính", "Máy (ERPNext)", "Giám đốc", "Máy chấm công"]
    nut = [("a", 0, 0, 1, 1, "Phân ca tăng ca|mỗi người một dòng, ô đơn", "san"),
           ("b", 1, 1, 1, 1, "Khi lưu: kiểm|4 / 40 / 200 giờ", "xay"),
           ("x", 1, 0, 1, 1, "Vượt trần → chặn|báo còn bao nhiêu giờ", "loi"),
           ("c", 2, 2, 1, 1, "Duyệt tăng ca", "xay"),
           ("d", 3, 3, 1, 1, "Quét vào / ra|giờ thực 4,0", "ngoai"),
           ("e", 4, 1, 1, 1, "Tạo bảng chấm giờ|gắn hồ sơ đơn", "xay"),
           ("f", 5, 1, 1, 1, "Hồ sơ lãi đơn|3.040.000", "san")]
    canh = [("a", "b"), ("b", "x", "", "do"), ("b", "c"), ("c", "d"), ("d", "e"), ("e", "f")]
    luoi("H14", 6, 4, nut, canh, lanes=lanes, f_he=18)


def H15():
    cao, s = co_chu("H15")
    f = round(17 * s)
    def khung(x, y, w, h, nhan, k, noi=""):
        v, n = MAU[k]
        return (f"<div style='position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;"
                f"border:3px solid {v};background:{n};border-radius:16px'><div style='padding:6px 14px;font-weight:700'>"
                f"{e(nhan)}</div>{noi}</div>")
    than = [khung(10, 10, W - 20, cao - 20, "Bench (bộ cài Frappe, chạy trong Docker, cổng 8100)", "ha")]
    than.append(khung(40, cao * 0.12, W - 80, cao * 0.84, "Site ckklt.localhost = 1 CSDL MariaDB · 1 công ty CKKLT", "ha"))
    app = [("frappe", "khung"), ("erpnext v16.35.0", "21 module, ví dụ Stock, Selling"), ("hrms v16.49.0", "nhân sự, chấm công, lương"),
           ("ckklt (nhóm tự viết)", "1 module CKKLT")]
    aw = (W - 140) / 4
    for i, (t, p) in enumerate(app):
        k = "xay" if i == 3 else "san"
        x = 70 + i * aw
        than.append(hop(x, cao * 0.26, aw - 20, cao * 0.30, f"App {t}|{p}", k))
    than.append(hop(70, cao * 0.62, W - 140, cao * 0.13, "Module → nhiều DocType", "trang"))
    than.append(hop(70, cao * 0.79, W - 140, cao * 0.13, "DocType: Sales Order, Item, BOM… · Tai Lieu Xuong (nhóm tạo)", "trang"))
    trang("H15", "".join(than), cao, f)


def H16():
    cao, s = co_chu("H16")
    f = round(20 * s)
    lop = [("1. Tạo bảng", "CREATE TABLE tai_lieu_xuong (…)"), ("2. Lớp dữ liệu", "class TaiLieu { tieuDe, loai, … }"),
           ("3. DAO", "insert · findById · update · delete = 4 câu SQL"), ("4. Lớp nghiệp vụ", "kiểm vai trò trước khi lưu"),
           ("5. Giao diện + quyền", "form nhập · if (role == …)")]
    rh = cao / 5
    than = [hop(10, i * rh + 8, W * 0.70, rh - 16, f"{t}|{p}", "trang", extra="justify-content:flex-start;text-align:left;")
            for i, (t, p) in enumerate(lop)]
    than.append(hop(W * 0.74, cao * 0.25, W * 0.25, cao * 0.50, "Thêm một ô|→ sửa cả 5 chỗ", "loi"))
    trang("H16", "".join(than), cao, f)


def H17():
    nut = [("k", 0, 0, 1, 4, "Khai báo DocType|Tai Lieu Xuong (.json)|tieu_de · loai · tep_tai_lieu|mau_tu → Item|"
                         "tram_lam_viec → Workstation|cong_doan → Operation|quyền theo vai trò", "xay"),
           ("a", 2, 0, 1, 1, "Bảng tabTai Lieu Xuong|trong MariaDB", "ha"),
           ("b", 2, 1, 1, 1, "Biểu mẫu + danh sách|/app/tai-lieu-xuong", "san"),
           ("c", 2, 2, 1, 1, "REST API|/api/resource/Tai Lieu Xuong", "san"),
           ("d", 2, 3, 1, 1, "Quyền|quản đốc: thêm, sửa, không xóa", "san")]
    canh = [("k", "a", "bench migrate"), ("k", "b"), ("k", "c"), ("k", "d")]
    luoi("H17", 3, 4, nut, canh, dem=0.12, f_he=18)


def bang(cot, dong, w):
    th = "".join(f"<th>{e(c)}</th>" for c in cot)
    tr = "".join("<tr>" + "".join(f"<td>{e(x)}</td>" for x in d) + "</tr>" for d in dong)
    return (f"<table style='width:{w:.0f}px;border-collapse:collapse'><tr>{th}</tr>{tr}</table>")


def H18():
    cao, s = co_chu("H18")
    f = round(17 * s)
    css = ("<style>table td,table th{border:2px solid #8a94a3;padding:4px 8px;text-align:left}"
           "table th{background:#dce8f7}.tb{position:absolute;background:#fff}.tn{font-weight:700;color:#2b5797;margin-bottom:4px}</style>")
    def t(x, y, ten, cot, dong, w):
        return f"<div class='tb' style='left:{x:.0f}px;top:{y:.0f}px'><div class='tn'>{e(ten)}</div>{bang(cot, dong, w)}</div>"
    than = [css,
            t(20, cao * 0.03, "tabCustomer (khách hàng)", ["name (khóa)"], [["Bệnh viện D"]], W * 0.30),
            t(W * 0.44, cao * 0.03, "tabItem (vật tư)", ["name (khóa)", "tên"], [["LOCKER-6N", "Tủ locker 6 ngăn"]], W * 0.54),
            t(20, cao * 0.33, "tabSales Order (đơn bán, bảng cha)", ["name (khóa)", "customer"], [["SAL-ORD-2026-00027", "Bệnh viện D"]], W * 0.62),
            t(20, cao * 0.63, "tabSales Order Item (dòng hàng, bảng con)", ["parent", "item_code", "qty"],
              [["SAL-ORD-2026-00027", "LOCKER-6N", "100"], ["SAL-ORD-2026-00027", "PHU-PHI-DON-GAP", "1"]], W * 0.78)]
    s_ = [f"<text x='{W * 0.68:.0f}' y='{cao * 0.40:.0f}' font-size='{f}' fill='#c8641a' font-weight='700'>Link: customer → khách</text>",
          f"<line x1='{W * 0.40:.0f}' y1='{cao * 0.36:.0f}' x2='{W * 0.25:.0f}' y2='{cao * 0.17:.0f}' stroke='#c8641a' stroke-width='4' marker-end='url(#m)'/>",
          f"<line x1='{W * 0.30:.0f}' y1='{cao * 0.66:.0f}' x2='{W * 0.30:.0f}' y2='{cao * 0.53:.0f}' stroke='#2b5797' stroke-width='4' marker-end='url(#m)'/>",
          f"<text x='{W * 0.32:.0f}' y='{cao * 0.61:.0f}' font-size='{f}' fill='#2b5797' font-weight='700'>Table: parent → đơn</text>",
          f"<line x1='{W * 0.82:.0f}' y1='{cao * 0.66:.0f}' x2='{W * 0.82:.0f}' y2='{cao * 0.21:.0f}' stroke='#c8641a' stroke-width='4' marker-end='url(#m)'/>",
          f"<text x='{W * 0.83:.0f}' y='{cao * 0.55:.0f}' font-size='{f}' fill='#c8641a' font-weight='700'>Link: item_code</text>"]
    than.append(svg(cao, s_))
    trang("H18", "".join(than), cao, f)


def H19():
    nut = [("qtn", 0, 2, 1, 1, "Báo giá|SAL-QTN-2026-00011", "san"),
           ("so", 1, 2, 1, 1, "Đơn bán|SAL-ORD-2026-00027", "san"),
           ("pay1", 2, 0, 1, 1, "Phiếu thu cọc 30%", "san"),
           ("pp", 2, 1, 1, 1, "Kế hoạch SX|MFG-PP-2026-00047", "san"),
           ("dn", 2, 3, 1, 1, "Phiếu giao ×2", "san"),
           ("sinv", 2, 4, 1, 1, "Hóa đơn bán", "san"),
           ("wo", 3, 0, 1, 1, "Lệnh SX ×3", "san"),
           ("mr", 3, 1, 1, 1, "Đề nghị mua", "san"),
           ("pay2", 3, 4, 1, 1, "Phiếu thu 70%", "san"),
           ("jc", 4, 0, 1, 1, "Phiếu công đoạn ×78", "san"),
           ("po", 4, 1, 1, 1, "Đơn mua", "san"),
           ("se", 5, 2, 1, 1, "Phiếu kho|lĩnh vật tư, nhập kho", "san"),
           ("pr", 5, 1, 1, 1, "Phiếu nhập", "san"),
           ("pinv", 6, 1, 1, 1, "Hóa đơn mua", "san"),
           ("ts", 5, 3, 1, 1, "Bảng chấm giờ tăng ca ×10", "san"),
           ("xe", 6, 3, 1, 1, "Hóa đơn xe thuê", "san"),
           ("proj", 3, 3, 2, 1, "Hồ sơ lãi đơn|PROJ-0016", "xay"),
           ("lai", 0, 4, 2, 1, "Báo cáo Lãi đơn|lãi thực so dự kiến", "xay")]
    canh = [("qtn", "so"), ("so", "pay1"), ("so", "pp"), ("so", "dn"), ("so", "sinv"), ("pp", "wo"), ("pp", "mr"),
            ("wo", "jc"), ("mr", "po"), ("po", "pr"), ("pr", "pinv"), ("wo", "se"), ("sinv", "pay2"),
            ("so", "proj", "tự mở"), ("ts", "proj", "", "dut"), ("xe", "proj", "", "dut"), ("se", "proj", "", "dut"),
            ("proj", "lai"), ("sinv", "lai")]
    luoi("H19", 7, 5, nut, canh, dem=0.10, f_he=23)


def H20():
    nut = [("a1", 0, 0, 1, 1, "Dữ liệu nền|vật tư, 7 mẫu tủ, BOM, trạm, giá, khách, NCC", "trang"),
           ("a2", 1, 0, 1, 1, "Script gọi REST|nap_du_lieu.py, chạy lại được", "xay"),
           ("b1", 0, 1, 1, 1, "Cấu hình|trường thêm, Workflow, thông báo, quyền, báo cáo", "trang"),
           ("b2", 1, 1, 1, 1, "fixtures (JSON)|trong app ckklt", "xay"),
           ("c1", 0, 2, 1, 1, "Môi trường|bench, site, các app", "trang"),
           ("c2", 1, 2, 1, 1, "dev/setup.ps1|dựng máy mới 15–30 phút", "xay"),
           ("s", 2, 0, 1, 3, "Site ckklt.localhost|trên máy mới", "ha")]
    canh = [("a1", "a2"), ("b1", "b2"), ("c1", "c2"), ("a2", "s"), ("b2", "s"), ("c2", "s")]
    luoi("H20", 3, 3, nut, canh, dem=0.12, f_he=18)


def H21():
    tang("H21", [("0 Nền", [("công ty, kho, đơn vị tính", "ha")]),
                 ("1 Gạch danh mục", [("vật tư", "san"), ("định mức", "san"), ("khách", "san"), ("giá", "san")]),
                 ("2 Phòng chính", [("chứng từ có sẵn", "san"), ("+ trường thêm", "xay")]),
                 ("3 Logic", [("hook", "xay"), ("Server Script", "xay"), ("báo cáo", "xay")]),
                 ("4 Cửa và khóa", [("vai trò", "nguoi"), ("quyền", "xay"), ("luồng duyệt", "xay")]),
                 ("5 Hành lang", [("nút Tạo →", "san"), ("Link", "san"), ("thông báo", "xay")]),
                 ("6 Đóng gói", [("fixtures", "xay"), ("script dựng lại", "xay")]),
                 ("7 Đi thử", [("kịch bản bằng tài khoản từng vai trò", "ngoai")])], f_he=18)


def H22():
    tang("H22", [("0 Nền", [("Company CKKLT, VND", "ha"), ("đơn vị tính", "ha"), ("kho", "ha")]),
                 ("1 Gạch danh mục", [("Workstation, Operation", "san"), ("BOM CANH-01, THAN-01 → LOCKER-6N", "san"),
                                      ("Item + 4 trường giá thành", "xay"), ("Customer Group → Customer", "san"),
                                      ("Item Price + 3 Pricing Rule", "san"), ("mặt hàng dịch vụ phụ phí, xe", "san")]),
                 ("2 Phòng chính", [("Quotation (có sẵn)", "san"), ("+ 12 trường: chi phí phát sinh, ô lãi", "xay")]),
                 ("3 Logic", [("hook validate → tinh_lai_du_kien", "xay"), ("thêm dòng phụ phí, chặn dưới hòa vốn", "xay")]),
                 ("4 Cửa và khóa", [("Sales User, Sales Manager", "nguoi"),
                                    ("Workflow: 3 trạng thái → 4 hành động → điều kiện đơn gấp", "xay")]),
                 ("5 Hành lang", [("Tạo → Sales Order", "san"), ("mẫu cọc 30% – 70%", "san"), ("giữ hàng", "san"),
                                  ("hook on_submit → mở Project", "xay"), ("Tạo → Payment Entry", "san")]),
                 ("6 Đóng gói", [("fixtures", "xay"), ("cau_hinh_ckklt.py, k1_du_lieu.py", "xay")]),
                 ("7 Đi thử", [("K1 40/40 · K7 71/71", "ngoai"), ("đơn demo → PROJ-0016", "ngoai")])], f_he=25)


def H23():
    lanes = ["Kinh doanh", "Máy (ERPNext)", "Giám đốc", "Kế toán"]
    nut = [("a", 0, 0, 1, 1, "Lập báo giá|SAL-QTN-2026-00011", "san"),
           ("b", 1, 1, 1, 1, "Khi lưu: tính lãi, hòa vốn", "xay"),
           ("c", 2, 0, 1, 1, "\"Gửi giám đốc duyệt\"|chỉ đơn gấp", "xay"),
           ("d", 3, 2, 1, 1, "Phụ phí 12%|\"Giám đốc duyệt\"", "xay"),
           ("e", 4, 0, 1, 1, "Tạo → Đơn bán|xác nhận SAL-ORD-2026-00027", "san"),
           ("f", 5, 1, 1, 1, "Tự mở hồ sơ lãi đơn|PROJ-0016", "xay"),
           ("g", 5, 3, 1, 1, "Tạo → Phiếu thu cọc|74.178.720", "san")]
    canh = [("a", "b", "validate"), ("b", "c"), ("c", "d", "Workflow"), ("d", "e"), ("e", "f", "on_submit"),
            ("e", "g", "nút Tạo")]
    luoi("H23", 6, 4, nut, canh, lanes=lanes, f_he=22, nhan_lane=0.11)


def H24():
    tang("H24", [("0 Nền", [("cây kho NVL → BTP → WIP → TP → phế phẩm", "ha"), ("lịch nghỉ", "ha"),
                            ("tài khoản chi phí giờ trạm", "ha")]),
                 ("1 Gạch danh mục", [("Workstation 391 phút/ca", "san"), ("Operation: phiếu theo lô", "san"),
                                      ("BOM 3 cấp, 18 tủ/lô (6N)", "san"), ("Supplier khóa tới khi duyệt", "xay"),
                                      ("giá mua, thuế mua", "san")]),
                 ("2 Phòng chính", [("Production Plan · Work Order · Job Card", "san"),
                                    ("Material Request · Purchase Order · Receipt · Invoice", "san"),
                                    ("2 Property Setter", "xay")]),
                 ("3 Logic", [("lập lịch theo công suất", "san"), ("mixin xếp lịch theo lô", "xay"),
                              ("2 báo cáo tủ thiếu, năng lực", "xay"), ("hóa đơn phải có đơn + phiếu nhập", "xay")]),
                 ("4 Cửa và khóa", [("vai trò CKKLT Tổ trưởng", "xay"), ("Workflow duyệt đơn mua", "xay"),
                                    ("tắt quyền tự Submit đơn mua", "xay")]),
                 ("5 Hành lang", [("dòng kế hoạch → đơn bán", "san"), ("Make Work Order", "san"),
                                  ("Get Raw Materials for Purchase", "san"), ("Tạo → đơn mua → nhập → hóa đơn", "san"),
                                  ("2 thông báo", "xay")]),
                 ("6 Đóng gói", [("fixtures", "xay"), ("k2_du_lieu.py, k4_cau_hinh.py", "xay")]),
                 ("7 Đi thử", [("K2 51/52 · K4 59/59", "ngoai"), ("3 lệnh, 78 phiếu, 12 dòng mua", "ngoai")])], f_he=25)


def H25():
    lanes = ["Quản đốc", "Tổ trưởng", "Thủ kho", "Kế toán", "Giám đốc"]
    nut = [("a", 0, 0, 1, 1, "Kế hoạch theo đơn|MFG-PP-2026-00047", "san"),
           ("b", 1, 0, 1, 1, "3 lệnh SX|100 tủ · 100 thân · 600 cánh", "san"),
           ("c", 2, 1, 1, 1, "78 phiếu công đoạn|ghi số lượng cuối ca", "san"),
           ("d", 1, 2, 1, 1, "Đề nghị mua 12 dòng|MAT-MR-2026-00005", "san"),
           ("e", 2, 3, 1, 1, "Đơn mua DH-26-1210-01|34.533.088", "san"),
           ("f", 3, 4, 1, 1, "Duyệt đơn mua", "xay"),
           ("g", 4, 2, 1, 1, "Phiếu nhập|MAT-PRE-2026-00015", "san"),
           ("h", 5, 3, 1, 1, "Hóa đơn mua|ACC-PINV-2026-00011", "san")]
    canh = [("a", "b", "Make Work Order"), ("b", "c", "Submit → tự sinh"), ("a", "d", "Get Raw Materials"),
            ("d", "e", "Tạo →"), ("e", "f", "Workflow + thông báo"), ("f", "g", "Tạo →"), ("g", "h", "Tạo →")]
    luoi("H25", 6, 5, nut, canh, lanes=lanes, f_he=20, nhan_lane=0.10)


def H26():
    nut = [("a", 0, 0, 1, 1, "Link|trỏ, không chép|Đơn bán.customer → Khách", "san"),
           ("b", 1, 0, 1, 1, "Nút Tạo →|chép chứng từ trước sang sau|Báo giá → Đơn bán", "san"),
           ("c", 2, 0, 1, 1, "Hook / Server Script|máy tự làm khi có sự kiện|Xác nhận đơn → mở hồ sơ lãi đơn", "xay"),
           ("d", 3, 0, 1, 1, "Luồng duyệt + thông báo|chuyển việc giữa người|Đơn mua chờ giám đốc duyệt", "xay")]
    luoi("H26", 4, 1, nut, [], dem=0.06, f_he=34)


def H27():
    nut = [("a", 0, 0, 1, 1, "Chứng từ ERPNext|hóa đơn bán · xuất vật tư · hóa đơn mua · phiếu lương", "san"),
           ("b", 0, 1, 1, 1, "Báo cáo xuất Excel cho MISA|chỉ chứng từ chưa xuất", "xay"),
           ("c", 0, 2, 1, 1, "File Excel đúng cột MISA", "trang"),
           ("d", 0, 3, 1, 1, "Kế toán nhập vào MISA", "ngoai"),
           ("e", 0, 4, 1, 1, "Điền ô \"đã xuất\"|hoặc số hóa đơn MISA", "xay"),
           ("f", 1, 4, 1, 1, "Chạy lại báo cáo|0 dòng", "xay")]
    canh = [("a", "b"), ("b", "c"), ("c", "d"), ("d", "e"), ("e", "f"), ("f", "b", "không xuất trùng", "dut")]
    luoi("H27", 2, 5, nut, canh, dem=0.12, f_he=16)


def H28():
    nut = [("n1", 0, 0, 1, 1, "NẠP: tài liệu xưởng|lưu / sửa → chạy nền", "xay"),
           ("n2", 0, 1, 1, 1, "Trích chữ theo trang|chia đoạn 200 từ", "xay"),
           ("n3", 0, 2, 1, 1, "Vector 768 số|Gemini", "ngoai"),
           ("n4", 0, 3, 1, 1, "Kho đoạn|648 đoạn", "xay"),
           ("q1", 1, 0, 1, 1, "TRUY VẤN: câu hỏi|+ vai trò người hỏi", "nguoi"),
           ("q2", 1, 1, 1, 1, "Lọc đoạn theo quyền|trước khi tìm", "xay"),
           ("q3", 1, 2, 1, 1, "Tìm 20 đoạn gần nghĩa|xếp hạng lại", "xay"),
           ("q4", 1, 3, 1, 1, "Gemini trả lời", "ngoai"),
           ("q5", 1, 4, 1, 1, "Trả lời + nguồn|hoặc KHÔNG TÌM THẤY", "san")]
    canh = [("n1", "n2"), ("n2", "n3"), ("n3", "n4"), ("q1", "q2"), ("q2", "q3"), ("q3", "q4"), ("q4", "q5"),
            ("n4", "q2", "", "dut")]
    luoi("H28", 2, 5, nut, canh, dem=0.12, f_he=16)


TAT_CA = {k: v for k, v in globals().items() if k.startswith("H") and k[1:].isdigit()}

if __name__ == "__main__":
    chon = sys.argv[1:] or sorted(TAT_CA)
    for ten in chon:
        TAT_CA[ten]()

import sys
from xml.sax.saxutils import escape

sys.stdout.reconfigure(encoding='utf-8')
OUT = r'D:\N4-HK1\Cơ sở Hệ thống thông tin\Project\docs\KienTrucHeThong\4_SoDo'
W, H = 1600, 900
FONT = "Segoe UI, Arial, sans-serif"

C = {
    'erp': ('#dbeafe', '#2563eb', '#1e40af'),
    'custom': ('#ffedd5', '#ea580c', '#9a3412'),
    'ext': ('#dcfce7', '#16a34a', '#166534'),
    'infra': ('#fef9c3', '#ca8a04', '#854d0e'),
    'client': ('#f3f4f6', '#9ca3af', '#374151'),
}

boxes = []   # (id, x, y, w, h, label, kind, size)
cyls = []    # (id, x, y, w, h, label, kind, size)
lines = []   # (pts, label, lpos)
bars = []    # (x, y, w, h, title, items, kind)
frames = []  # (x, y, w, h, title, sub)


def box(i, x, y, w, h, label, kind, size=15):
    boxes.append((i, x, y, w, h, label, kind, size))


def cyl(i, x, y, w, h, label, kind, size=14):
    cyls.append((i, x, y, w, h, label, kind, size))


def line(pts, label='', lpos=None):
    lines.append((pts, label, lpos))


# Dải Clients
bars.append((30, 60, 1540, 75, 'Clients',
             [('Khách hàng', 120), ('Cổng đại lý · NCC', 395), ('PC văn phòng · Thiết bị di động', 640),
              ('Thiết bị ngoại vi', 880), ('Máy tính bảng theo khu (×8)', 1105), ('IT thuê ngoài', 1450)], 'client'))

# Cột trái: kênh khách bên ngoài, Frappe HR
box('ZALO', 30, 195, 160, 105, 'Zalo OA + Fanpage\ntự trả lời 24/7\ngửi link Web Form', 'ext', 14)
box('HR', 30, 330, 160, 70, 'Frappe HR\nchấm công · ca · lương', 'erp', 13)
box('OT', 30, 405, 160, 75, '+ Kiểm trần tăng ca\n≤ 40 giờ/tháng\n≤ 200 giờ/năm', 'custom', 13)

# Lõi ERPNext
frames.append((240, 195, 525, 285, 'Lõi ERPNext', '7 phân hệ · một CSDL dùng chung'))
CX = [250, 422, 594]
CW = 165
box('WEB', CX[0], 238, CW, 64, 'Website\nWeb Form → Lead', 'erp', 14)
box('BH', CX[1], 238, CW, 64, 'Bán hàng\n& CRM', 'erp', 14)
box('MH', CX[2], 238, CW, 64, 'Mua hàng\n(kế toán kiêm)', 'erp', 14)
box('KHO', CX[0], 312, CW, 74, 'Kho', 'erp', 14)
box('SX', CX[1], 312, CW * 2 + 7, 74, 'Sản xuất ★\nBOM · kế hoạch · lệnh việc', 'erp', 16)
box('BT', CX[0], 396, CW, 70, 'Bảo trì máy', 'erp', 14)
box('BC', CX[1], 396, CW * 2 + 7, 70, 'Báo cáo & bảng tiến độ', 'erp', 14)

# Nơi lưu (hình trụ)
cyl('D1', 795, 195, 165, 100, 'CSDL ERPNext\nchứng từ\ndanh mục dùng chung', 'erp', 13)
cyl('D5', 795, 305, 165, 75, 'Kho vector\n(trong CSDL ERPNext)', 'custom', 13)
cyl('D2', 795, 390, 165, 90, 'Kho file\nbản vẽ, quy trình,\nchương trình CNC', 'erp', 13)

# Tự xây dựng
box('QA', 1040, 195, 210, 105, 'Chatbot: Hỏi – đáp\ngiọng nói → tìm đoạn\n→ lọc quyền → LLM\ntrả lời kèm nguồn', 'custom', 14)
box('NAP', 1040, 312, 210, 78, 'Chatbot: Nạp tài liệu\nđọc file → tách đoạn\n→ vector', 'custom', 14)
box('SYNC', 1040, 405, 210, 75, 'Đồng bộ MISA\nchứng từ · bảng lương', 'custom', 15)

# Bên ngoài
box('AI', 1345, 195, 225, 125, 'Dịch vụ AI\nLLM · vector\ngiọng nói', 'ext', 17)
box('MISA', 1345, 370, 225, 110, 'MISA AMIS → meInvoice\nkế toán · hóa đơn điện tử', 'ext', 16)

base = [('Đăng nhập &\nphân quyền', 'erp'), ('Thông báo', 'erp'), ('Tìm kiếm', 'erp'), ('Hàng đợi\nviệc chạy nền', 'erp'),
        ('Nhật ký\nthao tác', 'erp'), ('Sao lưu\nhằng ngày', 'erp'), ('Giám sát →\ncảnh báo IT', 'erp'), ('Email', 'ext')]
BY = 568
for k, (lab, kind) in enumerate(base):
    box(f'B{k}', 40 + k * 192, BY, 160, 56, lab, kind, 14)

# Dải hạ tầng
bars.append((30, 662, 1540, 70, '',
             [('Frappe Cloud (≈ PaaS): lõi, website, tự xây dựng, CSDL, dịch vụ nền', 330),
              ('Thuê ngoài (SaaS): MISA, AI, email, Zalo OA, Fanpage', 810),
              ('Nhà máy: mạng nội bộ · wifi · cáp quang + 4G · máy cầu nối', 1300)], 'infra'))

# Đường nối từ Clients
line([(95, 135), (95, 195)], 'nhắn tin', (95, 168))
line([(150, 135), (150, 158), (330, 158), (330, 195)], 'xem web · điền form', (235, 158))
line([(395, 135), (395, 195)], 'đặt hàng · báo giá', (395, 180))
line([(560, 135), (560, 195)], 'trình duyệt web', (560, 180))
line([(680, 135), (680, 195)], 'chấm công · mã vạch · cân', (680, 150))
line([(1000, 135), (1000, 170), (745, 170), (745, 195)], 'lệnh việc · báo số lượng', (875, 170))
line([(1130, 135), (1130, 195)], 'hỏi bằng giọng nói', (1130, 160))
# Cột trái → lõi
line([(190, 250), (250, 250)])
line([(190, 365), (240, 365)])
# Lõi ↔ nơi lưu
line([(765, 245), (795, 245)])
line([(765, 435), (795, 435)])
# Chatbot ↔ nơi lưu
line([(960, 245), (1040, 245)], 'ngữ cảnh', (1000, 245))
line([(960, 330), (1000, 330), (1000, 280), (1040, 280)], 'tìm đoạn', (1000, 300))
line([(960, 355), (1040, 355)], 'ghi', (1015, 355))
line([(960, 435), (1000, 435), (1000, 375), (1040, 375)], 'đọc file', (1000, 405))
# Tự xây dựng → bên ngoài
line([(1250, 235), (1345, 235)], 'đã lọc quyền', (1297, 235))
line([(1250, 350), (1297, 350), (1297, 290), (1345, 290)], 'tính vector', (1297, 320))
line([(1250, 440), (1345, 440)], 'API · Excel', (1297, 440))
# Lõi + Frappe HR → Đồng bộ MISA (đi dưới hình trụ)
line([(700, 480), (700, 505), (1145, 505), (1145, 480)], 'chứng từ · bảng lương', (920, 505))
# Thanh ngang nối hàng dịch vụ nền
bus_y = 545
line([(500, 480), (500, bus_y)])
line([(120, bus_y), (40 + 7 * 192 + 80, bus_y)])
for k in range(8):
    cx = 40 + k * 192 + 80
    line([(cx, bus_y), (cx, BY)])


def tblock(x, y, w, h, label, size, color, bold_first=True):
    ls = label.split('\n')
    lh = size * 1.3
    y0 = y + (h - lh * len(ls)) / 2 + size * 0.95
    tx = x + w / 2
    out = [f'<text x="{tx:.1f}" y="{y0:.1f}" font-family="{FONT}" font-size="{size}" fill="{color}" text-anchor="middle">']
    for k, s in enumerate(ls):
        sz = f' font-size="{size + 4}"' if (k == 0 and bold_first and size >= 17) else ''
        wgt = ' font-weight="700"' if (k == 0 and bold_first) else ''
        out.append(f'<tspan x="{tx:.1f}" dy="{0 if k == 0 else lh:.1f}"{wgt}{sz}>{escape(s)}</tspan>')
    out.append('</text>')
    return ''.join(out)


svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="#f5f5f5"/>',
       tblock(0, 10, W, 40, 'Kiến trúc tổng thể — Hệ thống quản trị xưởng tủ locker CKKLT', 26, '#111827')]

for (x, y, w, h, title, items, kind) in bars:
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="#e5e7eb" stroke-width="1.5"/>')
    if title:
        svg.append(f'<text x="{x + 14}" y="{y + 24}" font-family="{FONT}" font-size="18" font-weight="700" fill="#111827">{escape(title)}</text>')
    for it, cx in items:
        tw = len(it) * 7.6
        dy = 12 if title else 0
        svg.append(f'<rect x="{cx - tw / 2 - 18:.1f}" y="{y + h / 2 - 7 + dy}" width="12" height="12" rx="2" fill="{C[kind][1]}"/>')
        svg.append(f'<text x="{cx - tw / 2:.1f}" y="{y + h / 2 + 5 + dy}" font-family="{FONT}" font-size="15" fill="#111827">{escape(it)}</text>')

for (x, y, w, h, title, sub) in frames:
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="{C["erp"][1]}" stroke-width="2.5"/>')
    svg.append(f'<text x="{x + 14}" y="{y + 29}" font-family="{FONT}" font-size="20" font-weight="700" fill="{C["erp"][2]}">{escape(title)}'
               f'<tspan font-size="13" font-weight="400" fill="#6b7280" dx="10">{escape(sub)}</tspan></text>')

for (pts, lab, lpos) in lines:
    svg.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="#4b5563" stroke-width="1.6"/>')

for (i, x, y, w, h, lab, kind, size) in boxes:
    f, s, t = C[kind]
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="#e5e7eb" stroke-width="1.5"/>')
    svg.append(f'<rect x="{x}" y="{y}" width="6" height="{h}" fill="{s}"/>')
    svg.append(tblock(x + 6, y, w - 6, h, lab, size, t))

for (i, x, y, w, h, lab, kind, size) in cyls:
    f, s, t = C[kind]
    rx, ry = w / 2, 10
    svg.append(f'<path d="M{x},{y + ry} v{h - 2 * ry} a{rx},{ry} 0 0 0 {w},0 v{-(h - 2 * ry)}" fill="{f}" stroke="{s}" stroke-width="2"/>')
    svg.append(f'<ellipse cx="{x + rx}" cy="{y + ry}" rx="{rx}" ry="{ry}" fill="#ffffff" stroke="{s}" stroke-width="2"/>')
    svg.append(tblock(x, y + 2 * ry, w, h - 2 * ry, lab, size, t))

for (pts, lab, lpos) in lines:
    if lab:
        mx, my = lpos
        tw = len(lab) * 6.8 + 10
        svg.append(f'<rect x="{mx - tw / 2:.1f}" y="{my - 9}" width="{tw:.1f}" height="18" fill="#f5f5f5"/>')
        svg.append(f'<text x="{mx}" y="{my + 4}" font-family="{FONT}" font-size="12" fill="#374151" text-anchor="middle">{escape(lab)}</text>')

ly = 770
lx = 40
for kind, t in [('client', 'Cửa vào (Clients)'), ('erp', 'Có sẵn: ERPNext / Frappe'), ('custom', 'Tự xây dựng'), ('ext', 'Mượn bên ngoài'), ('infra', 'Hạ tầng')]:
    f, s, _ = C[kind]
    svg.append(f'<rect x="{lx}" y="{ly}" width="16" height="16" fill="{s}"/>')
    svg.append(f'<text x="{lx + 24}" y="{ly + 13}" font-family="{FONT}" font-size="15" fill="#111827">{escape(t)}</text>')
    lx += 24 + len(t) * 8 + 40
svg.append(f'<rect x="{lx}" y="{ly - 2}" width="34" height="20" fill="#ffffff" stroke="#9ca3af" stroke-width="1.5"/>')
svg.append(f'<text x="{lx + 42}" y="{ly + 13}" font-family="{FONT}" font-size="15" fill="#111827">Xử lý</text>')
lx += 42 + 60
svg.append(f'<path d="M{lx},{ly} v14 a17,5 0 0 0 34,0 v-14" fill="#ffffff" stroke="#9ca3af" stroke-width="1.5"/>')
svg.append(f'<ellipse cx="{lx + 17}" cy="{ly}" rx="17" ry="5" fill="#ffffff" stroke="#9ca3af" stroke-width="1.5"/>')
svg.append(f'<text x="{lx + 42}" y="{ly + 13}" font-family="{FONT}" font-size="15" fill="#111827">Nơi lưu dữ liệu</text>')
svg.append(f'<text x="40" y="830" font-family="{FONT}" font-size="13" fill="#6b7280">Hệ thống phục vụ 07:30–22:00 (ca 1 + ca 2 bán phần). '
           'Mỗi khối chạy trên máy nào, nối với nhau bằng đường mạng gì: xem Sơ đồ triển khai.</text>')
svg.append('</svg>')
open(OUT + r'\SoDo_TongQuan.svg', 'w', encoding='utf-8').write('\n'.join(svg))

# draw.io
Q = {'"': '&quot;'}
cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>',
         f'<mxCell id="title" value="Kiến trúc tổng thể — Hệ thống quản trị xưởng tủ locker CKKLT" style="text;html=1;align=center;fontSize=26;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="0" y="10" width="{W}" height="40" as="geometry"/></mxCell>']
for k, (x, y, w, h, title, items, kind) in enumerate(bars):
    val = (f'<b style="font-size:26px">{escape(title)}</b>&nbsp;&nbsp;&nbsp;&nbsp;' if title else '') + f'&nbsp;&nbsp;&nbsp;<font color="{C[kind][1]}">■</font> '.join([''] + [escape(i) for i, _ in items])
    cells.append(f'<mxCell id="bar{k}" value="{escape(val, Q)}" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#e5e7eb;align=left;spacingLeft=20;fontSize=15;" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
for k, (x, y, w, h, title, sub) in enumerate(frames):
    cells.append(f'<mxCell id="frame{k}" value="{escape("<b>" + title + "</b> " + sub, Q)}" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor={C["erp"][1]};strokeWidth=2.5;align=left;verticalAlign=top;spacingLeft=12;fontColor={C["erp"][2]};fontSize=18;" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')


def html_label(lab):
    ls = lab.split('\n')
    return '<b>' + escape(ls[0]) + '</b>' + ''.join('<br>' + escape(l) for l in ls[1:])


for (i, x, y, w, h, lab, kind, size) in boxes:
    f, s, t = C[kind]
    cells.append(f'<mxCell id="{i}" value="{escape(html_label(lab), Q)}" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor={s};strokeWidth=2;fontColor={t};fontSize={size};" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
for (i, x, y, w, h, lab, kind, size) in cyls:
    f, s, t = C[kind]
    cells.append(f'<mxCell id="{i}" value="{escape(html_label(lab), Q)}" style="shape=cylinder3;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;size=10;fillColor={f};strokeColor={s};strokeWidth=2;fontColor={t};fontSize={size};" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
for j, (pts, lab, lpos) in enumerate(lines):
    (sx, sy), (tx, ty) = pts[0], pts[-1]
    mids = ''.join(f'<mxPoint x="{a}" y="{b}"/>' for a, b in pts[1:-1])
    arr = f'<Array as="points">{mids}</Array>' if mids else ''
    cells.append(f'<mxCell id="l{j}" value="{escape(lab, Q)}" style="endArrow=none;html=1;rounded=0;strokeColor=#4b5563;strokeWidth=1.6;fontSize=12;labelBackgroundColor=#f5f5f5;" edge="1" parent="1">'
                 f'<mxGeometry relative="1" as="geometry"><mxPoint x="{sx}" y="{sy}" as="sourcePoint"/><mxPoint x="{tx}" y="{ty}" as="targetPoint"/>{arr}</mxGeometry></mxCell>')
open(OUT + r'\SoDo_TongQuan.drawio', 'w', encoding='utf-8').write(
    '<mxfile host="app.diagrams.net"><diagram name="Tong quan">'
    f'<mxGraphModel grid="1" gridSize="10" page="1" pageWidth="{W}" pageHeight="{H}" background="#f5f5f5"><root>'
    + ''.join(cells) + '</root></mxGraphModel></diagram></mxfile>')
print('ok')
# Ảnh PNG: msedge --headless=new --window-size=1600,900 --screenshot=SoDo_TongQuan.png <file:/// tới SVG>

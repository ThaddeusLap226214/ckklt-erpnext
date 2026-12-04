import sys
from xml.sax.saxutils import escape

sys.stdout.reconfigure(encoding='utf-8')
OUT = r'D:\N4-HK1\Cơ sở Hệ thống thông tin\Project\docs\KienTrucHeThong\4_SoDo'
W, H = 1600, 900
FONT = "Segoe UI, Arial, sans-serif"

C = {
    'erp': ('#eff6ff', '#2563eb', '#1e40af'),
    'custom': ('#fff7ed', '#ea580c', '#9a3412'),
    'ext': ('#f0fdf4', '#16a34a', '#166534'),
    'infra': ('#fefce8', '#ca8a04', '#854d0e'),
    'client': ('#f9fafb', '#9ca3af', '#374151'),
    'dev': ('#1f2937', '#111827', '#ffffff'),
}
# Kiểu đường: màu, độ dày, nét đứt
L = {
    'vp': ('#7c3aed', 3, ''),
    'xg': ('#0d9488', 3, ''),
    'trunk': ('#111827', 4, ''),
    'khach': ('#dc2626', 2.5, '6 4'),
    'wifi': ('#0d9488', 2.5, '6 4'),
    'inet': ('#111827', 4, ''),
    '4g': ('#111827', 2.5, '8 5'),
    'out': ('#374151', 3.5, ''),
    'vpn': ('#ca8a04', 3, '9 5'),
}

zones = []   # (x, y, w, h, title, kind, dashed)
boxes = []   # (id, x, y, w, h, label, kind, size)
lines = []   # (pts, kind, label, lpos, arrow)


def zone(x, y, w, h, title, kind, dashed=False):
    zones.append((x, y, w, h, title, kind, dashed))


def box(i, x, y, w, h, label, kind, size=13):
    boxes.append((i, x, y, w, h, label, kind, size))


def line(pts, kind, label='', lpos=None, arrow=False):
    lines.append((pts, kind, label, lpos, arrow))


# ===== Vùng ① Nhà máy =====
zone(20, 65, 880, 725, '① NHÀ MÁY — doanh nghiệp tự mua, tự lắp · IT thuê ngoài bảo trì', 'infra')

zone(35, 95, 850, 300, 'Nhà văn phòng', 'client', True)
zone(680, 105, 195, 175, 'Tủ mạng văn phòng · UPS', 'dev', True)
box('R', 695, 130, 165, 55, 'Router\ntường lửa · VPN · 4G', 'dev')
box('SW', 695, 210, 165, 55, 'Switch chính\nchia 3 vùng mạng', 'dev')
box('APV', 50, 125, 175, 55, 'Điểm phát wifi ×2\nnội bộ + khách', 'dev')
box('GTB', 50, 215, 175, 55, 'Khách ở góc trưng bày\nbắt wifi khách', 'client')
box('VP1', 50, 310, 175, 65, 'Máy văn phòng ×8\ntrình duyệt + Office', 'client')
box('VP2', 250, 310, 175, 65, 'Máy kế toán ×1\ntrình duyệt\n(MISA AMIS)', 'client')
box('VP3', 450, 310, 190, 65, 'Máy trạm kỹ thuật ×1–2\ntrình duyệt', 'client')
line([(777, 185), (777, 210)], 'trunk')
line([(695, 237), (640, 237), (640, 152), (225, 152)], 'trunk', 'vùng văn phòng + vùng khách', (430, 152))
line([(137, 180), (137, 215)], 'khach')
line([(777, 265), (777, 290), (137, 290)], 'vp')
for cx in (137, 337, 545):
    line([(cx, 290), (cx, 310)], 'vp')

zone(35, 410, 850, 370, 'Nhà xưởng — 20 máy · ca 1 + ca 2 bán phần (tới 22:00)', 'client', True)
zone(680, 420, 195, 175, 'Tủ mạng xưởng · UPS', 'dev', True)
box('SWX', 695, 445, 165, 55, 'Switch xưởng\n(phòng quản đốc)', 'dev')
box('BR', 695, 525, 165, 60, 'Máy cầu nối\nđồng bộ máy chấm công\ntự đẩy lên đám mây', 'erp')
box('X2', 50, 443, 190, 57, 'Máy quản đốc\n(phòng quản đốc)\ntrình duyệt', 'client')
box('X3', 255, 443, 190, 57, 'Khu kho\nPC kho + máy quét + cân\n(cắm thẳng vào PC kho)', 'client')
box('X5', 460, 443, 185, 57, 'Máy in tem ×2\nkho · khu đóng gói\nin từ trình duyệt', 'client')
box('X4', 50, 540, 190, 60, 'Máy chấm công (cổng)\ngiờ vào ra qua máy cầu nối', 'client')
box('APX', 460, 540, 185, 60, 'Điểm phát wifi xưởng\n×3–4, phủ 8 khu', 'dev')
box('X1', 50, 640, 395, 65, 'Máy tính bảng phổ thông ×8\ndùng chung theo khu dây chuyền · wifi\ntrình duyệt kiosk + mic, loa · đăng nhập PIN', 'client')
box('TAB', 460, 640, 185, 65, 'Thiết bị di động ×4\nquản đốc, thủ kho,\nbảo trì · trình duyệt', 'client')
box('NOS', 695, 640, 165, 65, 'Không đặt máy chủ\ntại nhà máy', 'infra')
line([(777, 500), (777, 525)], 'xg')
line([(695, 472), (668, 472), (668, 520), (145, 520)], 'xg')
for cx in (145, 350, 552):
    line([(cx, 500), (cx, 520)], 'xg')
for cx in (145, 552):
    line([(cx, 520), (cx, 540)], 'xg')
line([(552, 600), (552, 640)], 'wifi')
line([(552, 620), (248, 620), (248, 640)], 'wifi')
line([(860, 237), (890, 237), (890, 472), (860, 472)], 'trunk', 'cáp trục', (890, 355))

# ===== Internet =====
CX, CY, RX, RY = 990, 330, 72, 55
line([(860, 177), (935, 177), (935, 294)], 'inet', 'cáp quang', (935, 230))
line([(860, 160), (990, 160), (990, 275)], '4g', '4G dự phòng', (990, 205))
line([(1040, 290), (1040, 143), (860, 143)], 'vpn', '', None, True)

# ===== Vùng ② ③ ④ =====
RXZ = 1170
zone(RXZ, 65, 415, 190, '② FRAPPE CLOUD — thuê, Frappe lo máy chủ', 'erp')
box('F1', 1183, 100, 390, 70, 'Hệ thống chính\nERPNext + Frappe HR + website + phần tự xây dựng', 'erp')
box('F3', 1183, 180, 190, 60, 'CSDL + kho file\nchứng từ, kho vector, bản vẽ', 'erp')
box('F4', 1383, 180, 190, 60, 'Sao lưu hằng ngày\nmáy chủ khác (Mumbai)', 'erp')

zone(RXZ, 275, 415, 245, '③ NHÀ CUNG CẤP KHÁC — thuê, họ lo máy', 'ext')
box('E1', 1183, 310, 190, 60, 'Dịch vụ AI\ngiọng nói · vector · LLM', 'ext')
box('E2', 1383, 310, 190, 60, 'Email\ntên miền công ty', 'ext')
box('E3', 1183, 380, 390, 55, 'MISA AMIS Kế toán → meInvoice\nsổ kế toán chính · hóa đơn điện tử', 'ext')
box('E4', 1183, 445, 390, 60, 'Zalo OA · Fanpage Facebook\nnhận tin khách 24/7 · tự trả lời', 'ext')

zone(RXZ, 540, 415, 240, '④ NGƯỜI DÙNG Ở NGOÀI — thiết bị tự lo', 'client')
box('U1', 1183, 580, 190, 55, 'Khách hàng\nwebsite ERPNext\nZalo · Fanpage', 'client')
box('U2', 1383, 580, 190, 55, 'Đại lý · Nhà cung cấp\ncổng ERPNext', 'client')
box('U3', 1183, 650, 190, 55, 'Nhân viên đi ngoài\nđăng nhập + 2FA', 'client')
box('U4', 1383, 650, 190, 55, 'IT thuê ngoài\n2FA · VPN', 'client')

line([(1050, 300), (1100, 300), (1100, 135), (1183, 135)], 'out', 'HTTPS\nnhà máy +\nngười ở ngoài\nvào hệ thống', (1116, 215))
line([(1062, 330), (1183, 330)], 'out', 'API\nhệ thống gọi\nAI, email,\nMISA', (1116, 335))
line([(1037, 372), (1112, 372), (1112, 607), (1183, 607)], 'out', 'HTTPS\nkhách, đại lý,\nnhân viên\nđi ngoài', (1116, 480))
line([(1478, 705), (1478, 745), (1010, 745), (1010, 383)], 'vpn', 'VPN — cửa vào duy nhất của nhà máy, chỉ cho IT', (1259, 745))


def tblock(x, y, w, h, label, size, color, bold_first=True):
    ls = label.split('\n')
    lh = size * 1.3
    y0 = y + (h - lh * len(ls)) / 2 + size * 0.95
    tx = x + w / 2
    out = [f'<text x="{tx:.1f}" y="{y0:.1f}" font-family="{FONT}" font-size="{size}" fill="{color}" text-anchor="middle">']
    for k, s in enumerate(ls):
        wgt = ' font-weight="700"' if (k == 0 and bold_first) else ''
        out.append(f'<tspan x="{tx:.1f}" dy="{0 if k == 0 else lh:.1f}"{wgt}>{escape(s)}</tspan>')
    out.append('</text>')
    return ''.join(out)


svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
       '<path d="M0,0 L10,5 L0,10 z" fill="#ca8a04"/></marker></defs>',
       f'<rect width="{W}" height="{H}" fill="#f5f5f5"/>',
       tblock(0, 10, W, 40, 'Sơ đồ triển khai — Hệ thống quản trị xưởng tủ locker CKKLT', 26, '#111827')]

for (x, y, w, h, title, kind, dashed) in zones:
    f, s, t = C[kind]
    dash = ' stroke-dasharray="6 4"' if dashed else ''
    fill = 'none' if kind == 'dev' else ('#ffffff' if dashed else f)
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{s}" stroke-width="{1.5 if dashed else 2}"{dash}/>')

svg.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{RX}" ry="{RY}" fill="#e5e7eb" stroke="#6b7280" stroke-width="2"/>')
svg.append(tblock(CX - RX, CY - 22, 2 * RX, 44, 'Internet\nnhà mạng', 15, '#111827'))

for (pts, kind, lab, lpos, arrow) in lines:
    col, sw, dash = L[kind]
    d = f' stroke-dasharray="{dash}"' if dash else ''
    m = ' marker-end="url(#arr)"' if arrow else ''
    svg.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="{sw}"{d}{m}/>')

for (x, y, w, h, title, kind, dashed) in zones:
    f, s, t = C[kind]
    fs = 12 if kind == 'dev' else (14 if dashed else 16)
    tc = '#374151' if kind == 'dev' else t
    tw = min(len(title) * fs * 0.56, w - 12)
    bg = '#ffffff' if dashed else f
    svg.append(f'<rect x="{x + 6}" y="{y + 5}" width="{tw:.1f}" height="{fs + 9}" fill="{bg}"/>')
    svg.append(f'<text x="{x + 12}" y="{y + 9 + fs}" font-family="{FONT}" font-size="{fs}" font-weight="700" fill="{tc}">{escape(title)}</text>')

for (i, x, y, w, h, lab, kind, size) in boxes:
    f, s, t = C[kind]
    if kind == 'dev':
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{f}"/>')
        svg.append(tblock(x, y, w, h, lab, size, t))
    else:
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="#e5e7eb" stroke-width="1.5"/>')
        svg.append(f'<rect x="{x}" y="{y}" width="6" height="{h}" fill="{s}"/>')
        svg.append(tblock(x + 6, y, w - 6, h, lab, size, t))

for (pts, kind, lab, lpos, arrow) in lines:
    if lab:
        col = L[kind][0]
        mx, my = lpos
        ls = lab.split('\n')
        tw = max(len(s) for s in ls) * 6.3 + 10
        th = 14 * len(ls) + 5
        svg.append(f'<rect x="{mx - tw / 2:.1f}" y="{my - th / 2:.1f}" width="{tw:.1f}" height="{th}" rx="3" fill="#ffffff" stroke="{col}" stroke-width="1"/>')
        y0 = my - th / 2 + 13
        sp = ''.join(f'<tspan x="{mx}" dy="{0 if k == 0 else 14}"' + (' font-weight="700"' if k == 0 else '') + f'>{escape(s)}</tspan>' for k, s in enumerate(ls))
        svg.append(f'<text x="{mx}" y="{y0:.1f}" font-family="{FONT}" font-size="11.5" fill="{col}" text-anchor="middle">{sp}</text>')

svg.append(f'<text x="250" y="200" font-family="{FONT}" font-size="12.5" fill="#dc2626"><tspan x="250" font-weight="700">ACL trên router:</tspan><tspan x="250" dy="17">wifi khách CHỈ ra Internet, không tới được</tspan><tspan x="250" dy="17">máy văn phòng, kế toán, xưởng</tspan></text>')
svg.append(f'<text x="50" y="735" font-family="{FONT}" font-size="12.5" fill="#374151"><tspan x="50" font-weight="700">Mạng hình sao hai cấp:</tspan><tspan x="50" dy="17">máy đứng yên cắm dây · máy tính bảng, di động dùng wifi</tspan></text>')

ly = 805
lx = 30
for kind, t in [('vp', 'Dây — vùng văn phòng'), ('xg', 'Dây — vùng xưởng'), ('wifi', 'Wifi'), ('khach', 'Wifi khách'),
                ('trunk', 'Cáp trục / cáp quang'), ('4g', '4G dự phòng'), ('out', 'Qua Internet'), ('vpn', 'VPN cho IT (chiều vào)')]:
    col, sw, dash = L[kind]
    d = f' stroke-dasharray="{dash}"' if dash else ''
    svg.append(f'<line x1="{lx}" y1="{ly + 7}" x2="{lx + 34}" y2="{ly + 7}" stroke="{col}" stroke-width="{sw}"{d}/>')
    svg.append(f'<text x="{lx + 42}" y="{ly + 12}" font-family="{FONT}" font-size="14" fill="#111827">{escape(t)}</text>')
    lx += 42 + len(t) * 7.4 + 26
ly = 838
lx = 30
for kind, t in [('dev', 'Thiết bị mạng'), ('client', 'Máy, người dùng'), ('erp', 'Có sẵn: ERPNext / Frappe'),
                ('ext', 'Thuê ngoài'), ('infra', 'Hạ tầng tự lắp')]:
    f, s, _ = C[kind]
    svg.append(f'<rect x="{lx}" y="{ly}" width="16" height="16" rx="{3 if kind == "dev" else 0}" fill="{f if kind == "dev" else s}"/>')
    svg.append(f'<text x="{lx + 24}" y="{ly + 13}" font-family="{FONT}" font-size="14" fill="#111827">{escape(t)}</text>')
    lx += 24 + len(t) * 7.4 + 30
svg.append(f'<text x="30" y="882" font-family="{FONT}" font-size="12.5" fill="#6b7280">Mọi kết nối từ nhà máy đều do bên trong mở ra; router chỉ mở VPN cho IT. Hệ thống phục vụ 07:30–22:00 (2 ca). Hỏng ở vùng nào thì người lo vùng đó sửa. Đặc tả: SoDo_TrienKhai_DacTa.md</text>')
svg.append('</svg>')
open(OUT + r'\SoDo_TrienKhai.svg', 'w', encoding='utf-8').write('\n'.join(svg))

# draw.io
Q = {'"': '&quot;'}
cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>',
         f'<mxCell id="title" value="Sơ đồ triển khai — Hệ thống quản trị xưởng tủ locker CKKLT" style="text;html=1;align=center;fontSize=26;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="0" y="10" width="{W}" height="40" as="geometry"/></mxCell>',
         f'<mxCell id="inet" value="&lt;b&gt;Internet&lt;/b&gt;&lt;br&gt;nhà mạng" style="ellipse;shape=cloud;whiteSpace=wrap;html=1;fillColor=#e5e7eb;strokeColor=#6b7280;fontSize=15;" vertex="1" parent="1"><mxGeometry x="{CX - RX}" y="{CY - RY}" width="{2 * RX}" height="{2 * RY}" as="geometry"/></mxCell>']
for k, (x, y, w, h, title, kind, dashed) in enumerate(zones):
    f, s, t = C[kind]
    dash = 'dashed=1;' if dashed else ''
    fill = 'none' if kind == 'dev' else ('#ffffff' if dashed else f)
    cells.append(f'<mxCell id="z{k}" value="{escape(title, Q)}" style="rounded=0;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={s};{dash}align=left;verticalAlign=top;spacingLeft=8;fontStyle=1;fontColor={"#374151" if kind == "dev" else t};fontSize={12 if kind == "dev" else (14 if dashed else 16)};" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
for (i, x, y, w, h, lab, kind, size) in boxes:
    f, s, t = C[kind]
    ls = lab.split('\n')
    val = '<b>' + escape(ls[0]) + '</b>' + ''.join('<br>' + escape(l) for l in ls[1:])
    st = (f'rounded=1;whiteSpace=wrap;html=1;fillColor={f};strokeColor={s};fontColor={t};fontSize={size};' if kind == 'dev'
          else f'rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor={s};strokeWidth=2;fontColor={t};fontSize={size};')
    cells.append(f'<mxCell id="{i}" value="{escape(val, Q)}" style="{st}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
for j, (pts, kind, lab, lpos, arrow) in enumerate(lines):
    col, sw, dash = L[kind]
    (sx, sy), (tx, ty) = pts[0], pts[-1]
    mids = ''.join(f'<mxPoint x="{a}" y="{b}"/>' for a, b in pts[1:-1])
    arr = f'<Array as="points">{mids}</Array>' if mids else ''
    cells.append(f'<mxCell id="l{j}" value="{escape(lab, Q)}" style="endArrow={"block" if arrow else "none"};html=1;rounded=0;strokeColor={col};strokeWidth={sw};{"dashed=1;" if dash else ""}fontSize=12;fontStyle=1;fontColor={col};labelBackgroundColor=#ffffff;" edge="1" parent="1">'
                 f'<mxGeometry relative="1" as="geometry"><mxPoint x="{sx}" y="{sy}" as="sourcePoint"/><mxPoint x="{tx}" y="{ty}" as="targetPoint"/>{arr}</mxGeometry></mxCell>')
open(OUT + r'\SoDo_TrienKhai.drawio', 'w', encoding='utf-8').write(
    '<mxfile host="app.diagrams.net"><diagram name="Trien khai">'
    f'<mxGraphModel grid="1" gridSize="10" page="1" pageWidth="{W}" pageHeight="{H}" background="#f5f5f5"><root>'
    + ''.join(cells) + '</root></mxGraphModel></diagram></mxfile>')
print('ok')
# Ảnh PNG: msedge --headless=new --window-size=1600,900 --screenshot=SoDo_TrienKhai.png <file:/// tới SVG>

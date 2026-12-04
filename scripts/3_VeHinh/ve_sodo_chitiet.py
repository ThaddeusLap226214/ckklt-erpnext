import sys
from xml.sax.saxutils import escape

sys.stdout.reconfigure(encoding='utf-8')
OUT = r'D:\N4-HK1\Cơ sở Hệ thống thông tin\Project\docs\KienTrucHeThong\4_SoDo'

W, H = 1900, 1330
FONT = "Segoe UI, Arial, sans-serif"

COLORS = {
    'client': ('#f3f4f6', '#6b7280'),
    'erp': ('#dbeafe', '#2563eb'),
    'custom': ('#ffedd5', '#ea580c'),
    'ext': ('#dcfce7', '#16a34a'),
    'infra': ('#fef9c3', '#ca8a04'),
    'data': ('#ede9fe', '#7c3aed'),
    'dash': ('#ffffff', '#6b7280'),
}

bands, groups, nodes, edges, texts = [], [], {}, [], []


def band(x, y, w, h, title):
    bands.append((x, y, w, h, title))


def group(gid, x, y, w, h, title, kind):
    f, s = COLORS[kind]
    groups.append(dict(id=gid, x=x, y=y, w=w, h=h, title=title, f=f, s=s))


def node(i, x, y, w, h, label, kind, shape='rect'):
    nodes[i] = dict(x=x, y=y, w=w, h=h, label=label, kind=kind, shape=shape)


def edge(src, dst, pts, label='', kind='normal', lpos=None):
    # pts: danh sách điểm tuyệt đối (điểm đầu ... điểm cuối); lpos: vị trí nhãn
    edges.append(dict(src=src, dst=dst, pts=pts, label=label, kind=kind, lpos=lpos))


def text(x, y, s, size=12, color='#4b5563', bold=False):
    texts.append((x, y, s, size, color, bold))


# ===== TẦNG 1 — CLIENTS =====
band(20, 60, 1860, 215, 'TẦNG 1 — CLIENTS (cửa vào)')
group('USERS', 40, 92, 620, 168, 'Người dùng nội bộ', 'client')
node('C1', 55, 125, 140, 58, 'C1 PC văn phòng\n(+ máy trạm CAD/CAM)', 'client')
node('C2', 205, 125, 145, 58, 'C2 Màn hình cảm ứng\ntại trạm ×11', 'client')
node('C3', 360, 125, 140, 58, 'C3 Thiết bị di động\n(QC, kho, bảo trì…)', 'client')
node('C4', 510, 125, 135, 58, 'C4 Màn hình lớn\nở xưởng', 'client')

group('PERI', 680, 92, 520, 168, 'Thiết bị ngoại vi (qua máy cầu nối)', 'client')
node('C5', 695, 125, 115, 58, 'C5 Máy\nchấm công', 'client')
node('C6', 820, 125, 115, 58, 'C6 Máy quét\nmã vạch', 'client')
node('C7', 945, 125, 115, 58, 'C7 Máy\nin tem', 'client')
node('C8', 1070, 125, 115, 58, 'C8 Cân bàn', 'client')

group('OUTS', 1220, 92, 645, 168, 'Bên ngoài', 'client')
node('C9', 1235, 125, 115, 58, 'C9 Khách hàng\n(web, Zalo)', 'client')
node('C10', 1360, 125, 115, 58, 'C10 Đại lý\n(cổng)', 'client')
node('C11', 1485, 125, 120, 58, 'C11 Nhà cung cấp\n(cổng + email)', 'client')
node('C12', 1615, 125, 115, 58, 'C12 IT\nthuê ngoài', 'client')
node('C13', 1740, 125, 115, 58, 'C13 AI agent\nqua MCP', 'dash')

# ===== TẦNG 2 — SERVICES =====
band(20, 300, 1860, 690, 'TẦNG 2 — SERVICES')

group('ERP', 40, 335, 760, 330, '① Lõi ERPNext (có sẵn — chỉ cấu hình)', 'erp')
cw, ch = 235, 82
cols, rows = [55, 305, 555], [372, 466, 560]
erp = [
    ('S1', 'S1 Bán hàng & CRM\nLead · Báo giá · Đơn bán\n+ cổng đại lý'),
    ('S2', 'S2 Mua hàng\nYêu cầu vật tư · Đơn mua\n+ cổng nhà cung cấp'),
    ('S3', 'S3 Kho\nNhập · xuất · tồn\nPhiếu giao hàng'),
    ('S4', 'S4 Sản xuất ★\nBOM · Kế hoạch · Lệnh SX\nPhiếu công đoạn · Trạm máy'),
    ('S5', 'S5 Chất lượng (QC)\nPhiếu kiểm tra'),
    ('S6', 'S6 Bảo trì máy\nBảo trì tài sản · Sửa chữa\nGhi máy dừng'),
    ('S7', 'S7 Danh mục dùng chung\nMẫu tủ · vật tư · khách\nnhà cung cấp · máy'),
    ('S8', 'S8 Tài liệu kỹ thuật\nBản vẽ · quy trình vận hành\nchương trình máy CNC'),
    ('S9', 'S9 Báo cáo &\nbảng tiến độ'),
]
for k, (i, lab) in enumerate(erp):
    node(i, cols[k % 3], rows[k // 3], cw, ch, lab, 'erp')

group('HR', 40, 680, 760, 98, '② Frappe HR (app nhân sự của Frappe)', 'erp')
node('S10', 55, 712, 730, 54, 'S10 Nhân sự · Chấm công · Ca · Tăng ca · Bảng lương\n(+ phần tự viết: giới hạn tăng ca 40 giờ/tháng, 200 giờ/năm)', 'erp')

group('CH', 820, 335, 330, 150, '④ Kênh khách (tách khỏi lõi)', 'custom')
node('S13', 840, 368, 290, 105, 'S13 Website + Zalo\ntự động trả lời ngoài giờ\n→ tạo Lead ở S1; lõi sập thì\ngiữ lại, gửi sau', 'custom')

group('APP', 820, 495, 330, 283, '③ App tự viết (cắm vào Frappe)', 'custom')
node('S11', 840, 525, 290, 120, 'S11 Chatbot RAG giọng nói\nnhận: tài liệu (S8), ngữ cảnh máy (S4)\nkho vector lưu trong CSDL ERPNext\nlọc theo quyền · trả lời kèm nguồn', 'custom')
node('S12', 840, 660, 290, 105, 'S12 Đồng bộ kế toán\nnhận: chứng từ từ ①, bảng lương từ ②\n→ đẩy sang MISA\n(API, dự phòng: file Excel)', 'custom')

text(1170, 330, 'Mở rộng (nét đứt) — chưa làm', 13, '#6b7280', True)
node('X5', 1170, 345, 320, 48, 'X5 BI · dự báo nhu cầu  (gắn S9)', 'dash')
node('X6', 1170, 400, 320, 48, 'X6 AI agent nội bộ: đề xuất đơn mua\n(gắn S2, S3)', 'dash')
node('X8', 1170, 455, 320, 48, 'X8 Thiết kế mẫu mới / PLM  (gắn S7, S8)', 'dash')
node('X3', 1170, 610, 320, 48, 'X3 Kho vector chuyên dụng\ntrên máy chủ riêng', 'dash')

group('EXT', 1510, 335, 355, 443, '⑤ Phần mềm / dịch vụ bên ngoài', 'ext')
node('E3', 1530, 368, 150, 58, 'E3 Máy chủ email\n(nhận từ ① — L15)', 'ext')
node('E5', 1700, 368, 150, 58, 'E5 Đơn vị\nvận chuyển', 'dash')
node('BANK', 1530, 440, 320, 60, 'Ngân hàng · thuế · BHXH\nnhư hiện nay — đi qua MISA', 'ext')
node('E4', 1530, 545, 320, 80, 'E4 Dịch vụ AI (API)\nLLM · embedding\ngiọng → chữ · chữ → giọng', 'ext')
node('E1', 1530, 680, 150, 64, 'E1 MISA\nsổ kế toán chính', 'ext')
node('E2', 1700, 680, 150, 64, 'E2 MISA\nmeInvoice', 'ext')

group('BASE', 40, 795, 1220, 90, 'Dịch vụ nền & an toàn (có sẵn trong Frappe / Frappe Cloud)', 'erp')
nb = [('N1', 'N1 Đăng nhập &\nphân quyền vai trò'), ('N2', 'N2 Thông báo'), ('N3', 'N3 Tìm kiếm'),
      ('N4', 'N4 Hàng đợi\nviệc chạy nền'), ('N5', 'N5 Nhật ký\nthao tác'), ('N6', 'N6 Sao lưu hằng\nngày + bản sao'),
      ('N7', 'N7 Giám sát →\ncảnh báo IT')]
for k, (i, lab) in enumerate(nb):
    node(i, 55 + k * 172, 825, 160, 50, lab, 'erp')

group('DATA', 1275, 795, 590, 180, 'Dữ liệu', 'data')
node('D1', 1290, 828, 135, 135, 'D1 CSDL ERPNext\n(MariaDB)\n+ bảng vector\ncủa chatbot', 'data', 'cyl')
node('D2', 1435, 828, 135, 135, 'D2 Kho file\nbản vẽ,\nquy trình', 'data', 'cyl')
node('D3', 1580, 828, 135, 135, 'D3 Sổ MISA\n(chính thức)', 'data', 'cyl')
node('D4', 1725, 828, 125, 135, 'D4 Dữ liệu cũ\nExcel chỉ đọc\n+ tổng hợp\nđầu kỳ', 'data', 'cyl')

text(45, 910, 'Đường nội bộ giữa các khối trong ① không vẽ: cùng một hệ thống, cùng một CSDL (chi tiết thuộc phần nghiệp vụ).', 12)
text(45, 930, 'Nguyên tắc chọn: phần mềm có sẵn đáp ứng thì giữ và nối vào (MISA); chỗ trống thì ERPNext / Frappe HR lấp; chỉ tự viết khi không có sẵn.', 12)
text(45, 950, 'Độ ổn định: lõi được sập vài giờ (phiếu giấy + tăng ca bù), bắt buộc sao lưu; kênh khách ④ luôn sống vì chạy ở chỗ riêng.', 12)

# ===== TẦNG 3 — HẠ TẦNG =====
band(20, 1010, 1860, 205, 'TẦNG 3 — HẠ TẦNG')
node('H1', 40, 1045, 560, 150, 'H1 Frappe Cloud — gói private bench  (≈ PaaS)\nchạy ① ② ③ + D1, D2 + dịch vụ nền N1–N7\ntự cập nhật, sao lưu hằng ngày + bản sao nơi khác\n(trung tâm dữ liệu trên AWS / Oracle Cloud)', 'infra')
node('H2', 620, 1045, 260, 150, 'H2 Hosting riêng\ncho kênh khách ④\n(sống cả khi lõi sập)', 'infra')
node('H3', 900, 1045, 620, 150, 'H3 Tại xưởng (phần cứng)\nrouter 2 đường Internet (2 nhà mạng) · switch · wifi phủ xưởng · UPS\ncáp mạng tới 11 trạm · mạng tách 3 vùng: văn phòng / xưởng / khách\nmáy tính cầu nối cho C5–C8 · VPN cho người ở ngoài', 'infra')
node('X2', 1540, 1045, 320, 62, 'X2 Máy chủ dự phòng tự chuyển\n(độ ổn định Mức 2)', 'dash')
node('X1', 1540, 1125, 320, 70, 'X1 IoT nối máy CNC: gửi chương trình,\nđọc số liệu chạy máy (gắn S4 qua H3)', 'dash')

# ===== ĐƯỜNG NỐI (toạ độ tay, tránh cắt qua ô) =====
edge('C1', 'ERP', [(125, 183), (125, 335)], 'L1 web', lpos=(125, 300))
edge('C3', 'ERP', [(430, 183), (430, 335)], 'L1 web', lpos=(430, 300))
edge('C2', 'ERP', [(250, 183), (250, 335)], 'L2 lệnh việc ↓ (S4)', 'imp', lpos=(250, 228))
edge('ERP', 'C2', [(300, 335), (300, 183)], 'L3 báo số lượng ↑', 'imp', lpos=(300, 262))
edge('ERP', 'C4', [(577, 335), (577, 183)], 'bảng tiến độ (S9)', lpos=(577, 300))
edge('C2', 'S11', [(340, 183), (340, 288), (810, 288), (810, 585), (840, 585)], 'L4 hỏi bằng giọng nói', lpos=(700, 288))
edge('PERI', 'ERP', [(940, 260), (770, 335)], 'L5 qua máy cầu nối (H3)', lpos=(880, 287))
edge('C9', 'S13', [(1292, 183), (1040, 368)], 'L6 tin nhắn', lpos=(1180, 262))
edge('S13', 'ERP', [(840, 420), (800, 420)], '')
edge('C10', 'ERP', [(1417, 183), (1417, 230), (790, 318), (790, 335)], 'L8 đặt hàng, xem đơn mình', lpos=(1250, 247))
edge('C11', 'ERP', [(1545, 183), (1545, 215), (700, 318), (700, 335)], 'L9 báo giá, đơn mua', lpos=(1395, 216))
edge('ERP', 'S11', [(800, 610), (840, 610)], '')
edge('ERP', 'S12', [(800, 650), (815, 650), (815, 690), (840, 690)], '', 'imp')
edge('HR', 'S12', [(800, 735), (840, 735)], '', 'imp')
edge('S12', 'E1', [(1130, 712), (1530, 712)], 'L10 hóa đơn · phiếu nhập/xuất · bảng lương', 'imp', lpos=(1330, 712))
edge('E1', 'E2', [(1680, 712), (1700, 712)], '')
edge('S11', 'E4', [(1130, 585), (1530, 585)], 'L14 đoạn tài liệu đã lọc quyền', lpos=(1330, 585))
edge('X3', 'S11', [(1170, 634), (1130, 634)], '', 'dash')
edge('C12', 'H1', [(1672, 183), (1672, 285), (1873, 285), (1873, 1028), (320, 1028), (320, 1045)], 'L16 quản trị từ xa (VPN + MFA)', lpos=(1150, 1028))

# ===== VẼ SVG =====
def tblock(x, y, w, h, label, size=12, bold_first=True, color='#111827'):
    lines = label.split('\n')
    lh = size * 1.25
    y0 = y + (h - lh * len(lines)) / 2 + size * 0.95
    tx = x + w / 2
    out = [f'<text x="{tx:.1f}" y="{y0:.1f}" font-family="{FONT}" font-size="{size}" fill="{color}" text-anchor="middle">']
    for k, ln in enumerate(lines):
        wgt = ' font-weight="700"' if (k == 0 and bold_first) else ''
        out.append(f'<tspan x="{tx:.1f}" dy="{0 if k == 0 else lh:.1f}"{wgt}>{escape(ln)}</tspan>')
    out.append('</text>')
    return ''.join(out)


svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       '<defs>'
       '<marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#374151"/></marker>'
       '<marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#dc2626"/></marker>'
       '</defs>',
       f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
       tblock(0, 12, W, 40, 'Kiến trúc tổng thể — Hệ thống quản trị xưởng tủ locker CKKLT (doanh nghiệp nhỏ ~40 người, 1 nhà máy)', 22)]

for (x, y, w, h, t) in bands:
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fafafa" stroke="#9ca3af" stroke-width="1.5"/>')
    svg.append(f'<text x="{x + 12}" y="{y + 20}" font-family="{FONT}" font-size="14" font-weight="700" fill="#374151">{escape(t)}</text>')
for g in groups:
    svg.append(f'<rect x="{g["x"]}" y="{g["y"]}" width="{g["w"]}" height="{g["h"]}" rx="8" fill="{g["f"]}" fill-opacity="0.45" stroke="{g["s"]}" stroke-width="1.5"/>')
    svg.append(f'<text x="{g["x"] + 10}" y="{g["y"] + 18}" font-family="{FONT}" font-size="13" font-weight="700" fill="{g["s"]}">{escape(g["title"])}</text>')
for (x, y, s, size, color, bold) in texts:
    wgt = ' font-weight="700"' if bold else ''
    svg.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{color}"{wgt}>{escape(s)}</text>')
for i, n in nodes.items():
    f, s = COLORS[n['kind']]
    da = ' stroke-dasharray="6,4"' if n['kind'] == 'dash' else ''
    x, y, w, h = n['x'], n['y'], n['w'], n['h']
    if n['shape'] == 'cyl':
        ry = 12
        svg.append(f'<path d="M{x},{y + ry} A{w / 2},{ry} 0 0,1 {x + w},{y + ry} L{x + w},{y + h - ry} A{w / 2},{ry} 0 0,1 {x},{y + h - ry} Z" fill="{f}" stroke="{s}" stroke-width="1.5"/>')
        svg.append(f'<path d="M{x},{y + ry} A{w / 2},{ry} 0 0,0 {x + w},{y + ry}" fill="none" stroke="{s}" stroke-width="1.5"/>')
        svg.append(tblock(x, y + ry, w, h - ry, n['label']))
    else:
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{f}" stroke="{s}" stroke-width="1.5"{da}/>')
        svg.append(tblock(x, y, w, h, n['label']))

lab_svg = []
for e in edges:
    col = {'imp': '#dc2626', 'dash': '#6b7280'}.get(e['kind'], '#374151')
    mk = 'r' if e['kind'] == 'imp' else 'a'
    sw = 2.4 if e['kind'] == 'imp' else 1.6
    da = ' stroke-dasharray="6,4"' if e['kind'] == 'dash' else ''
    pts = ' '.join(f'{x},{y}' for x, y in e['pts'])
    svg.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{sw}"{da}/>')
    (px, py), (qx, qy) = e['pts'][-2], e['pts'][-1]
    L = ((qx - px) ** 2 + (qy - py) ** 2) ** 0.5 or 1
    ux, uy = (qx - px) / L, (qy - py) / L
    a = 11 if e['kind'] == 'imp' else 9
    b = 5 if e['kind'] == 'imp' else 4
    bx, by = qx - ux * a, qy - uy * a
    svg.append(f'<polygon points="{qx},{qy} {bx - uy * b:.1f},{by + ux * b:.1f} {bx + uy * b:.1f},{by - ux * b:.1f}" fill="{col}"/>')
    if e['label']:
        mx, my = e['lpos']
        tw = len(e['label']) * 6.4 + 12
        lab_svg.append(f'<rect x="{mx - tw / 2:.1f}" y="{my - 9:.1f}" width="{tw:.1f}" height="18" rx="3" fill="#ffffff" stroke="{col}" stroke-width="0.7"/>')
        lab_svg.append(f'<text x="{mx:.1f}" y="{my + 4:.1f}" font-family="{FONT}" font-size="11" fill="{col}" text-anchor="middle">{escape(e["label"])}</text>')
svg += lab_svg

ly = 1240
svg.append(f'<text x="30" y="{ly}" font-family="{FONT}" font-size="14" font-weight="700" fill="#111827">Chú thích — màu = nguồn gốc; vị trí trên/dưới = tầng (cách đọc giống sơ đồ Teams)</text>')
lx = 30
for kind, t in [('erp', 'Có sẵn trong ERPNext / Frappe'), ('custom', 'Nhóm tự viết'), ('ext', 'Mượn bên ngoài'),
                ('client', 'Người dùng / thiết bị'), ('infra', 'Hạ tầng'), ('data', 'Dữ liệu'), ('dash', 'Mở rộng (chưa làm)')]:
    f, s = COLORS[kind]
    da = ' stroke-dasharray="5,3"' if kind == 'dash' else ''
    svg.append(f'<rect x="{lx}" y="{ly + 14}" width="26" height="18" rx="3" fill="{f}" stroke="{s}" stroke-width="1.5"{da}/>')
    svg.append(f'<text x="{lx + 34}" y="{ly + 28}" font-family="{FONT}" font-size="12" fill="#111827">{escape(t)}</text>')
    lx += 34 + len(t) * 7 + 26
svg.append(f'<line x1="{lx}" y1="{ly + 23}" x2="{lx + 30}" y2="{ly + 23}" stroke="#dc2626" stroke-width="2.4"/>')
svg.append(f'<polygon points="{lx + 40},{ly + 23} {lx + 29},{ly + 18} {lx + 29},{ly + 28}" fill="#dc2626"/>')
svg.append(f'<text x="{lx + 48}" y="{ly + 28}" font-family="{FONT}" font-size="12" fill="#111827">Đường quan trọng nhất</text>')
svg.append(f'<text x="30" y="{ly + 62}" font-family="{FONT}" font-size="12" fill="#4b5563">Mã C/S/E/N/D/H/X/L khớp với SoDo_DacTa.md. Đã kiểm bằng 4 kịch bản (Bước 8): đại lý đặt 50 tủ · thợ hỏi chatbot ở trạm hàn · mất Internet 2 giờ · lỗi hệ thống lúc 2 giờ sáng.</text>')
svg.append('</svg>')
open(OUT + r'\SoDo_ChiTiet.svg', 'w', encoding='utf-8').write('\n'.join(svg))

# ===== XUẤT DRAW.IO =====
Q = {'"': '&quot;'}


def hl(t):
    ls = t.split('\n')
    return escape('<b>' + escape(ls[0]) + '</b>' + ''.join('<br>' + escape(l) for l in ls[1:]), Q)


cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>',
         f'<mxCell id="title" value="{hl("Kiến trúc tổng thể — Hệ thống quản trị xưởng tủ locker CKKLT")}" style="text;html=1;align=center;fontSize=22;" vertex="1" parent="1"><mxGeometry x="0" y="10" width="{W}" height="40" as="geometry"/></mxCell>']
for k, (x, y, w, h, t) in enumerate(bands):
    cells.append(f'<mxCell id="band{k}" value="{escape(t, Q)}" style="rounded=1;arcSize=2;whiteSpace=wrap;html=1;fillColor=#fafafa;strokeColor=#9ca3af;verticalAlign=top;align=left;spacingLeft=10;fontStyle=1;fontSize=14;" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
for g in groups:
    cells.append(f'<mxCell id="{g["id"]}" value="{escape(g["title"], Q)}" style="rounded=1;arcSize=3;whiteSpace=wrap;html=1;fillColor={g["f"]};strokeColor={g["s"]};verticalAlign=top;align=left;spacingLeft=8;fontStyle=1;fontSize=13;fontColor={g["s"]};" vertex="1" parent="1"><mxGeometry x="{g["x"]}" y="{g["y"]}" width="{g["w"]}" height="{g["h"]}" as="geometry"/></mxCell>')
for k, (x, y, s, size, color, bold) in enumerate(texts):
    cells.append(f'<mxCell id="txt{k}" value="{escape(s, Q)}" style="text;html=1;align=left;fontSize={size};fontColor={color};{"fontStyle=1;" if bold else ""}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y - size}" width="1200" height="{size + 6}" as="geometry"/></mxCell>')
for i, n in nodes.items():
    f, s = COLORS[n['kind']]
    if n['shape'] == 'cyl':
        st = f'shape=cylinder3;whiteSpace=wrap;html=1;boundedLbl=1;size=12;fillColor={f};strokeColor={s};fontSize=12;'
    else:
        st = f'rounded=1;whiteSpace=wrap;html=1;fillColor={f};strokeColor={s};fontSize=12;'
    if n['kind'] == 'dash':
        st += 'dashed=1;'
    cells.append(f'<mxCell id="{i}" value="{hl(n["label"])}" style="{st}" vertex="1" parent="1"><mxGeometry x="{n["x"]}" y="{n["y"]}" width="{n["w"]}" height="{n["h"]}" as="geometry"/></mxCell>')
for j, e in enumerate(edges):
    col = {'imp': '#dc2626', 'dash': '#6b7280'}.get(e['kind'], '#374151')
    st = f'endArrow=classic;html=1;rounded=0;strokeColor={col};strokeWidth={2.4 if e["kind"] == "imp" else 1.6};fontSize=11;fontColor={col};labelBackgroundColor=#ffffff;'
    if e['kind'] == 'dash':
        st += 'dashed=1;'
    (sx, sy), (tx, ty) = e['pts'][0], e['pts'][-1]
    mids = ''.join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in e['pts'][1:-1])
    arr = f'<Array as="points">{mids}</Array>' if mids else ''
    cells.append(f'<mxCell id="e{j}" value="{escape(e["label"], Q)}" style="{st}" edge="1" parent="1">'
                 f'<mxGeometry relative="1" as="geometry"><mxPoint x="{sx}" y="{sy}" as="sourcePoint"/><mxPoint x="{tx}" y="{ty}" as="targetPoint"/>{arr}</mxGeometry></mxCell>')
drawio = ('<mxfile host="app.diagrams.net"><diagram name="Kien truc tong the">'
          f'<mxGraphModel dx="1600" dy="1000" grid="1" gridSize="10" page="1" pageWidth="{W}" pageHeight="{H}"><root>'
          + ''.join(cells) + '</root></mxGraphModel></diagram></mxfile>')
open(OUT + r'\SoDo_ChiTiet.drawio', 'w', encoding='utf-8').write(drawio)

# Ảnh PNG: mở SVG bằng Edge chạy ẩn để chụp (MuPDF không vẽ nét đứt):
# msedge --headless=new --window-size=1900,1330 --screenshot=SoDo_ChiTiet.png <đường dẫn file:/// tới SVG>
print('ok', len(nodes), 'nodes', len(edges), 'edges')

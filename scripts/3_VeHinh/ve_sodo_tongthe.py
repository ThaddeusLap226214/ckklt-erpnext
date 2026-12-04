import os
import subprocess
import sys
from xml.sax.saxutils import escape

sys.stdout.reconfigure(encoding='utf-8')
OUT = r'D:\N4-HK1\Cơ sở Hệ thống thông tin\Project\docs\KienTrucHeThong\3_KienTruc\hinh'
TEN = 'SoDo_TongThe'
W, H = 1600, 780
FONT = "Segoe UI, Arial, sans-serif"
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'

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


def box(i, x, y, w, h, label, kind, size=13):
    boxes.append((i, x, y, w, h, label, kind, size))


def cyl(i, x, y, w, h, label, kind, size=12):
    cyls.append((i, x, y, w, h, label, kind, size))


def line(pts, label='', lpos=None):
    lines.append((pts, label, lpos))


# Tầng 1 — người dùng
bars.append((30, 60, 1540, 80, 'Tầng 1 — Người dùng',
             [('Khách · nhà cung cấp', 125), ('PC văn phòng (11 máy) · điện thoại', 360),
              ('Máy tính bảng ở xưởng', 1080), ('Nhóm kỹ sư CNTT (duy trì từ xa)', 1435)], 'client'))

# Cột trái: kênh khách, Frappe HR, máy chấm công
box('KENH', 30, 170, 175, 95, 'Kênh khách · NCC\ntrang quảng cáo trên\nmạng xã hội · Zalo\nKD, kế toán ghi lại', 'ext', 12)
frames.append((30, 280, 175, 105, 'Frappe HR', ''))
box('K6', 38, 316, 160, 62, 'K6 · Nhân sự – lương\nchấm công · phép · tăng ca\nnghỉ việc (nhắc hạn)', 'erp', 12)
box('OT', 30, 398, 175, 50, 'K6 · Trần tăng ca\n40 giờ/tháng · 200 giờ/năm', 'custom', 12)
box('MCC', 30, 460, 175, 40, 'Máy chấm công\nđẩy giờ vào/ra', 'ext', 12)

# ERPNext
frames.append((230, 170, 560, 330, 'ERPNext', 'các khối nghiệp vụ · một CSDL chung'))
X3 = [238, 422, 606]
BW = 176
box('K1', X3[0], 212, BW, 90, 'K1 · Bán hàng &\ncông nợ khách\nbáo giá · đơn · công nợ', 'erp', 13)
box('K2', X3[1], 212, BW, 90, 'K2 · Kế hoạch &\nsản xuất\nkế hoạch tuần · sản lượng', 'erp', 13)
box('K3', X3[2], 212, BW, 90, 'K3 · Kho &\ngiao hàng\ntồn · lĩnh · chuyến xe', 'erp', 13)
box('K4', X3[0], 310, BW, 90, 'K4 · Mua hàng &\ncông nợ NCC\nđơn mua · hóa đơn mua', 'erp', 13)
box('K5', X3[1], 310, BW, 90, 'K5 · Máy &\nbảo trì\nnăng lực · sửa · giờ dừng', 'erp', 13)
box('K7', X3[2], 310, BW, 90, 'K7 · Sản phẩm,\ngiá thành, lãi\nđịnh mức · giá · lãi thực', 'erp', 13)
box('K8', X3[0], 408, BW * 3 + 16, 84, 'K8 · Báo cáo\ncông nợ tuần · tháng · quý (đọc từ mọi khối)', 'erp', 13)

# Nơi lưu
cyl('D3', 820, 170, 160, 100, 'Kho vector\nlưu: đoạn tài liệu,\nvector, nguồn\nđặt: trong CSDL chung', 'custom', 12)
cyl('D2', 820, 285, 160, 100, 'Kho tệp\nlưu: bản vẽ, CNC, quy trình,\ngiấy tờ đã ký\nđặt: Frappe Cloud', 'erp', 12)
cyl('D1', 820, 400, 160, 100, 'CSDL chung\nlưu: danh mục, kế hoạch,\nchứng từ, số tự tính\nđặt: Frappe Cloud', 'erp', 12)

# Tự xây
box('QA', 1040, 170, 210, 90, 'K10 · Chatbot hỏi – đáp\ntìm đoạn → lọc quyền → AI\ntrả lời kèm nguồn', 'custom', 13)
box('NAP', 1040, 275, 210, 80, 'K10 · Xử lý tài liệu (RAG)\nđọc tệp → tách đoạn\n→ vector', 'custom', 13)
box('K9', 1040, 380, 210, 120, 'K9 · Đồng bộ kế toán\nđẩy: phiếu nhập/xuất,\nhóa đơn, bảng lương\nnhận: số hóa đơn, tiền về', 'custom', 13)

# Bên ngoài
box('AI', 1360, 170, 210, 110, 'Dịch vụ AI\nmô hình ngôn ngữ\ntính vector', 'ext', 15)
box('MISA', 1360, 340, 210, 110, 'MISA SME → meInvoice\nsổ sách · thuế\nhóa đơn điện tử\n(bản chính theo luật)', 'ext', 13)
box('NH', 1360, 462, 210, 38, 'Ngân hàng điện tử\nkế toán ghi vào MISA', 'ext', 12)

base = [('Đăng nhập &\nphân quyền', 'erp'), ('Thông báo –\nnhắc hạn', 'erp'), ('Hàng đợi\nviệc chạy nền', 'erp'),
        ('Nhật ký\nthao tác', 'erp'), ('Sao lưu\nhằng ngày', 'erp'), ('Giám sát →\nbáo nhóm kỹ sư', 'erp'), ('Email', 'ext')]
BY = 555
for k, (lab, kind) in enumerate(base):
    box(f'B{k}', 40 + k * 220, BY, 190, 56, lab, kind, 13)

# Tầng 3 — hạ tầng
bars.append((30, 640, 1540, 80, 'Tầng 3 — Hạ tầng',
             [('Frappe Cloud (≈ PaaS): ERPNext · Frappe HR · app tự xây · CSDL, kho tệp · dịch vụ nền', 400),
              ('SaaS: meInvoice, AI, email', 820),
              ('Tại chỗ: cáp quang + 4G · wifi xưởng (mới) · PC chấm công · PC kế toán chạy MISA SME', 1265)], 'infra'))

# Đường nối từ tầng 1
line([(117, 140), (117, 170)], 'nhắn tin · gọi', (117, 155))
line([(330, 140), (330, 170)], 'trình duyệt web', (330, 155))
line([(1010, 140), (1010, 158), (510, 158), (510, 170)], 'sản lượng ngày', (760, 158))
line([(1145, 140), (1145, 170)], 'tra tài liệu tại máy', (1145, 155))
# Kênh khách → ERPNext (kinh doanh ghi lại); máy chấm công → Frappe HR
line([(205, 220), (230, 220)])
line([(117, 398), (117, 385)])
line([(205, 480), (217, 480), (217, 345), (205, 345)])
# ERPNext ↔ nơi lưu
line([(790, 320), (820, 320)])
line([(790, 440), (820, 440)])
# Chatbot ↔ nơi lưu
line([(980, 215), (1040, 215)], 'tìm đoạn', (1010, 215))
line([(1040, 300), (1010, 300), (1010, 245), (980, 245)], 'ghi', (1010, 272))
line([(980, 330), (1040, 330)], 'đọc tệp', (1010, 330))
line([(980, 440), (1040, 440)], 'chứng từ', (1010, 440))
# Tự xây → bên ngoài
line([(1250, 200), (1360, 200)], 'đoạn đã lọc quyền', (1305, 200))
line([(1250, 315), (1305, 315), (1305, 250), (1360, 250)], 'tính vector', (1305, 285))
line([(1250, 410), (1360, 410)], 'file Excel ⇄', (1305, 410))
line([(1465, 450), (1465, 462)])
# Thanh dịch vụ nền
bus_y = 535
line([(510, 500), (510, bus_y)])
line([(135, bus_y), (40 + 6 * 220 + 95, bus_y)])
for k in range(7):
    cx = 40 + k * 220 + 95
    line([(cx, bus_y), (cx, BY)])


def tblock(x, y, w, h, label, size, color, bold_first=True):
    ls = label.split('\n')
    lh = size * 1.3
    y0 = y + (h - lh * len(ls)) / 2 + size * 0.95
    tx = x + w / 2
    out = [f'<text x="{tx:.1f}" y="{y0:.1f}" font-family="{FONT}" font-size="{size}" fill="{color}" text-anchor="middle">']
    for k, s in enumerate(ls):
        sz = f' font-size="{size + 3}"' if (k == 0 and bold_first and size >= 15) else ''
        wgt = ' font-weight="700"' if (k == 0 and bold_first) else ''
        out.append(f'<tspan x="{tx:.1f}" dy="{0 if k == 0 else lh:.1f}"{wgt}{sz}>{escape(s)}</tspan>')
    out.append('</text>')
    return ''.join(out)


svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="#f5f5f5"/>',
       tblock(0, 10, W, 40, 'Kiến trúc tổng thể — Hệ thống thông tin xưởng tủ locker CKKLT (bản 2, 27/10/2026)', 24, '#111827')]

for (x, y, w, h, title, items, kind) in bars:
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="#e5e7eb" stroke-width="1.5"/>')
    svg.append(f'<text x="{x + 14}" y="{y + 24}" font-family="{FONT}" font-size="17" font-weight="700" fill="#111827">{escape(title)}</text>')
    for it, cx in items:
        tw = len(it) * 7.2
        svg.append(f'<rect x="{cx - tw / 2 - 18:.1f}" y="{y + 45}" width="12" height="12" rx="2" fill="{C[kind][1]}"/>')
        svg.append(f'<text x="{cx - tw / 2:.1f}" y="{y + 56}" font-family="{FONT}" font-size="14" fill="#111827">{escape(it)}</text>')

for (x, y, w, h, title, sub) in frames:
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="{C["erp"][1]}" stroke-width="2.5"/>')
    svg.append(f'<text x="{x + 10}" y="{y + 27}" font-family="{FONT}" font-size="18" font-weight="700" fill="{C["erp"][2]}">{escape(title)}'
               f'<tspan font-size="12" font-weight="400" fill="#6b7280" dx="8">{escape(sub)}</tspan></text>')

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
        tw = len(lab) * 6.6 + 10
        svg.append(f'<rect x="{mx - tw / 2:.1f}" y="{my - 9}" width="{tw:.1f}" height="18" fill="#f5f5f5"/>')
        svg.append(f'<text x="{mx}" y="{my + 4}" font-family="{FONT}" font-size="12" fill="#374151" text-anchor="middle">{escape(lab)}</text>')

ly = 742
lx = 40
for kind, t in [('client', 'Người dùng'), ('erp', 'Có sẵn: ERPNext / Frappe HR'), ('custom', 'Tự xây (app riêng, không sửa mã gốc)'),
                ('ext', 'Bên ngoài'), ('infra', 'Hạ tầng')]:
    f, s, _ = C[kind]
    svg.append(f'<rect x="{lx}" y="{ly}" width="16" height="16" fill="{s}"/>')
    svg.append(f'<text x="{lx + 24}" y="{ly + 13}" font-family="{FONT}" font-size="14" fill="#111827">{escape(t)}</text>')
    lx += 24 + len(t) * 7.4 + 34
svg.append('</svg>')

os.makedirs(OUT, exist_ok=True)
duong_svg = os.path.join(OUT, TEN + '.svg')
open(duong_svg, 'w', encoding='utf-8').write('\n'.join(svg))

# draw.io để sửa tay
Q = {'"': '&quot;'}
cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
for k, (x, y, w, h, title, items, kind) in enumerate(bars):
    val = f'<b>{escape(title)}</b>&nbsp;&nbsp;&nbsp;' + '&nbsp;&nbsp;&nbsp;'.join(f'<font color="{C[kind][1]}">■</font> {escape(i)}' for i, _ in items)
    cells.append(f'<mxCell id="bar{k}" value="{escape(val, Q)}" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#e5e7eb;align=left;spacingLeft=14;fontSize=14;" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
for k, (x, y, w, h, title, sub) in enumerate(frames):
    cells.append(f'<mxCell id="frame{k}" value="{escape("<b>" + title + "</b> " + sub, Q)}" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor={C["erp"][1]};strokeWidth=2.5;align=left;verticalAlign=top;spacingLeft=10;fontColor={C["erp"][2]};fontSize=16;" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')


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
open(os.path.join(OUT, TEN + '.drawio'), 'w', encoding='utf-8').write(
    '<mxfile host="app.diagrams.net"><diagram name="Tong the">'
    f'<mxGraphModel grid="1" gridSize="10" page="1" pageWidth="{W}" pageHeight="{H}" background="#f5f5f5"><root>'
    + ''.join(cells) + '</root></mxGraphModel></diagram></mxfile>')

duong_png = os.path.join(OUT, TEN + '.png')
subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--window-size={W},{H}',
                f'--screenshot={duong_png}', 'file:///' + duong_svg.replace('\\', '/')], capture_output=True)
print('ok', os.path.exists(duong_png))

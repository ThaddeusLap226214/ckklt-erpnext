import os
import subprocess
import sys
from xml.sax.saxutils import escape

sys.stdout.reconfigure(encoding='utf-8')
OUT = r'D:\N4-HK1\Cơ sở Hệ thống thông tin\Project\docs\KienTrucHeThong\7_Frappe\hinh'
TEN = 'Frappe_1_TongThe'
W, H = 1600, 1075
SANS = "Segoe UI, Arial, sans-serif"
MONO = "Consolas, monospace"
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'

TXT, GREY, LINE = '#1f2937', '#4b5563', '#475569'
APP = {
    'site': ('#fdf0d5', '#c9971c'),
    'frappe': ('#fde2e1', '#d93025'),
    'erpnext': ('#ece4fb', '#7c4dff'),
    'custom': ('#dcecfd', '#1e88e5'),
    'plain': ('#ffffff', '#94a3b8'),
    'new': ('#fff4e5', '#ea580c'),
}
KIND = {  # kiểu dòng chữ: cỡ, phông, đậm, màu
    'b': (14, SANS, True, TXT), 'n': (13, SANS, False, TXT), 's': (12, SANS, False, GREY),
    'm': (13, MONO, False, TXT), 'mb': (14, MONO, True, TXT),
}

frames = []  # (x, y, w, h, title, sub, tag, real, stroke)
boxes = []   # (id, x, y, w, h, lines, color, dots)
arrows = []  # (pts, label_lines, lpos, dashed, both)


def frame(x, y, w, h, title, sub='', tag='', real=False, stroke='#64748b'):
    frames.append((x, y, w, h, title, sub, tag, real, stroke))


def box(i, x, y, w, h, lines, color='plain', dots=()):
    boxes.append((i, x, y, w, h, lines, color, dots))


def arrow(pts, label=(), lpos=None, dashed=False, both=False):
    arrows.append((pts, list(label), lpos, dashed, both))


# Dải 1 — giao diện và hàng đợi
frame(30, 70, 1190, 100, 'Giao diện người dùng', 'trình duyệt web', tag='khối gom')
box('DESK', 50, 100, 370, 58, [('Desk', 'b'), ('giao diện làm việc nội bộ: biểu mẫu, danh sách, báo cáo', 's')])
box('WEB', 440, 100, 370, 58, [('Website', 'b'), ('trang công khai, cổng cho khách', 's')])
box('API', 830, 100, 370, 58, [('API', 'b'), ('phần mềm khác gọi vào lấy / ghi dữ liệu', 's')])
box('RQ', 1310, 70, 260, 100, [('Hàng đợi việc nền', 'b'), ('redis-queue', 'm'), ('ảnh gốc: Request Queue', 's')])
arrow([(1220, 120), (1310, 120)], ['gửi việc nặng'], (1265, 108), both=True)

# Dải 2 trái — cấu hình
frame(30, 210, 300, 400, 'Cấu hình & môi trường', tag='khối gom')
CF = [(('common_site_config.json', 'mb'), ('chung cho mọi site', 's')),
      (('site_config.json', 'mb'), ('riêng từng site: dùng CSDL nào…', 's')),
      (('config/', 'mb'), ('cấu hình Redis, nginx, giám sát tiến trình', 's')),
      (('env/', 'mb'), ('Python riêng của bench: thư viện, Gunicorn', 's'))]
for k, ls in enumerate(CF):
    box(f'CF{k}', 50, 255 + k * 86, 260, 70, list(ls))

# Dải 2 giữa — nhiều khách thuê
frame(360, 210, 900, 400, 'Nhiều khách thuê (Multi-Tenant)', 'mã dùng chung · dữ liệu tách riêng từng site', tag='khối gom',
      stroke='#334155')


def instance(x, y, w, name, apps, sites, ncol):
    frame(x, y, w, 335, name, '', tag='frappe-bench/', real=True, stroke='#334155')
    ax = x + 15
    frames.append((ax - 5, y + 40, 130, 285, 'apps/', 'mã', '', True, '#cbd5e1'))
    for k, a in enumerate(apps):
        lab = {'frappe': [('frappe', 'mb'), ('khung nền · bắt buộc', 's')],
               'erpnext': [('erpnext', 'mb'), ('nghiệp vụ', 's'), ('doanh nghiệp', 's')],
               'custom': [('app tự viết', 'b'), ('xây trên Frappe', 's')]}[a]
        box(f'{name}{a}', ax, y + 75 + k * 70, 120, 60, lab, a)
    box(f'{name}note', ax, y + 75 + len(apps) * 70, 120, 36, [('một bản mã,', 's'), ('mọi site dùng chung', 's')], 'plain')
    sx = x + 190
    frames.append((sx - 5, y + 40, ncol * 150 + 0, 285, 'sites/', 'dữ liệu', '', True, '#cbd5e1'))
    for k, (nm, dom, inst) in enumerate(sites):
        cx, cy = sx + (k % ncol) * 150, y + 75 + (k // ncol) * 122
        box(f'S{nm}', cx, cy, 130, 108, [(f'site {nm}', 'b'), (dom, 'm'), ('CSDL riêng · tệp riêng', 's')], 'site', inst)
    arrow([(ax + 120, y + 180), (sx - 5, y + 180)], ['cài vào'], (x + 160, y + 168))


instance(375, 255, 495, 'bench-instance-1', ['frappe', 'erpnext', 'custom'],
         [('A', 'congty-a.vn', ('frappe', 'erpnext')), ('B', 'congty-b.vn', ('frappe', 'erpnext', 'custom')),
          ('C', 'congty-c.vn', ('frappe', 'custom')), ('D', 'congty-d.vn', ('frappe',))], 2)
instance(885, 255, 360, 'bench-instance-2', ['frappe', 'custom'],
         [('E', 'congty-e.vn', ('frappe', 'custom')), ('F', 'congty-f.vn', ('frappe',))], 1)

# Dải 2 phải — lập lịch và việc nền
frame(1310, 210, 260, 400, 'Lập lịch & việc nền', tag='khối gom')
box('SCH', 1330, 255, 220, 80, [('scheduler', 'mb'), ('đến giờ → đặt việc', 's'), ('vào hàng đợi', 's')])
box('WRK', 1330, 350, 220, 80, [('worker', 'mb'), ('lấy việc ra chạy', 's'), ('hàng default · short · long', 's')])
JOBS = ['site', 'site', 'frappe', 'site', 'erpnext', 'site', 'custom', 'site', 'site', 'frappe', 'site', 'site']
box('JOBS', 1330, 445, 220, 150, [], 'plain', ())
for k, c in enumerate(JOBS):
    boxes.append((f'J{k}', 1352 + (k % 6) * 30, 462 + (k // 6) * 30, 22, 22, [], c, ()))
boxes.append(('JCAP', 1330, 535, 220, 50, [('mỗi việc gắn với một site', 's'), ('(màu theo site / app)', 's')], 'none', ()))

arrow([(1440, 170), (1440, 210)], ['đặt / lấy việc'], (1440, 190), both=True)
arrow([(810, 170), (810, 210)], ['yêu cầu (qua nginx) → Frappe chọn site theo tên miền'], (810, 190))
arrow([(330, 410), (360, 410)])
arrow([(1260, 410), (1310, 410)])

# Dải 3 — bench
frame(360, 690, 900, 70, '', '', tag='bench', real=True, stroke='#4f46e5')
box('BENCH', 365, 694, 890, 62, [('bench — công cụ quản trị bằng dòng lệnh', 'b'),
                                 ('dựng bộ cài · thêm / bớt app, site · bật lịch · khởi động, cập nhật', 's')], 'none')
arrow([(360, 725), (180, 725), (180, 610)], ['setup · config'], (180, 655), dashed=True)
arrow([(450, 690), (450, 610)], ['app: get-app · new-app', '(un)install-app · remove-app'], (450, 650), dashed=True)
arrow([(800, 690), (800, 610)], ['site: new-site · drop-site · migrate'], (800, 650), dashed=True)
arrow([(1260, 725), (1440, 725), (1440, 610)], ['enable-scheduler', 'show-pending-jobs · purge-jobs'], (1440, 650), dashed=True)

# Dải 4 — dịch vụ nền
frame(30, 800, 1540, 92, 'Dịch vụ nền', 'bench cấu hình', tag='khối gom')
SV = [('MariaDB', 'lưu bền · mỗi site một CSDL', 'plain'), ('Redis', 'lưu tạm: bộ đệm · hàng đợi', 'plain'),
      ('nginx', 'cổng vào: chia yêu cầu, chuyển tên miền', 'plain'), ('wkhtmltopdf / Chrome', 'gọi khi in: biểu mẫu → PDF', 'plain'),
      ('fail2ban', 'chặn dò mật khẩu (tùy chọn)', 'plain')]
for k, (nm, ds, c) in enumerate(SV):
    box(f'SV{k}', 240 + k * 265, 830, 235, 52, [(nm, 'mb'), (ds, 's')], c)
arrow([(490, 760), (490, 800)], ['setup: viết cấu hình'], (575, 780), dashed=True)

# Dải 5 — nền máy chủ
frame(30, 915, 1540, 72, 'Nền máy chủ', '', tag='khối gom')
box('OS1', 200, 925, 640, 52, [('Chạy suốt khi hệ thống phục vụ', 'b'), ('hệ điều hành (Linux / macOS)  ·  Python  ·  Node.js', 'n')])
box('OS2', 870, 925, 610, 52, [('Chỉ dùng lúc cài đặt, cập nhật', 'b'), ('Git  ·  uv / pip  ·  Yarn', 'n')])
arrow([(1020, 925), (1020, 760)], ['uv tool install frappe-bench'], (1135, 780), dashed=True)


def text_lines(cx, y, h, lines, anchor='middle'):
    if not lines:
        return ''
    hs = [KIND[k][0] * 1.35 for _, k in lines]
    yy = y + (h - sum(hs)) / 2
    out = []
    for (s, k), lh in zip(lines, hs):
        size, font, bold, col = KIND[k]
        yy += lh
        wgt = ' font-weight="700"' if bold else ''
        out.append(f'<text x="{cx:.1f}" y="{yy - lh * 0.27:.1f}" font-family="{font}" font-size="{size}"{wgt} '
                   f'fill="{col}" text-anchor="{anchor}">{escape(s)}</text>')
    return ''.join(out)


svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
       f'<path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/></marker></defs>',
       f'<rect width="{W}" height="{H}" fill="#f8fafc"/>',
       f'<text x="{W / 2}" y="40" font-family="{SANS}" font-size="24" font-weight="700" fill="#111827" text-anchor="middle">'
       'Sơ đồ 1 — Tổng thể Frappe: một bộ cài, nhiều đơn vị dùng (vẽ lại theo cách hiểu, 10/11/2026)</text>']

for (x, y, w, h, title, sub, tag, real, stroke) in frames:
    dash = '' if real else ' stroke-dasharray="7 5"'
    fill = '#ffffff' if stroke != '#cbd5e1' else '#f8fafc'
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.8"{dash}/>')
    if title:
        svg.append(f'<text x="{x + 12}" y="{y + 24}" font-family="{MONO if real else SANS}" font-size="{15 if real else 16}" '
                   f'font-weight="700" fill="{TXT}">{escape(title)}'
                   f'<tspan font-family="{SANS}" font-size="12" font-weight="400" fill="{GREY}" dx="8">{escape(sub)}</tspan></text>')
    if tag:
        style = f'font-family="{MONO}" fill="#4338ca"' if real else f'font-family="{SANS}" font-style="italic" fill="#94a3b8"'
        svg.append(f'<text x="{x + w - 12}" y="{y + 22}" {style} font-size="12" text-anchor="end">{escape(tag)}</text>')

for (pts, lab, lpos, dashed, both) in arrows:
    dash = ' stroke-dasharray="6 4"' if dashed else ''
    start = ' marker-start="url(#ah)"' if both else ''
    svg.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{LINE}" stroke-width="1.6"{dash}'
               f' marker-end="url(#ah)"{start}/>')

for (i, x, y, w, h, lines, color, dots) in boxes:
    if color != 'none':
        f, s = APP[color]
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{f}" stroke="{s}" stroke-width="1.6"/>')
    hh = h - (20 if dots else 0)
    svg.append(text_lines(x + w / 2, y, hh, lines))
    for k, d in enumerate(dots):
        f, s = APP[d]
        svg.append(f'<rect x="{x + 10 + k * 20}" y="{y + h - 22}" width="14" height="14" fill="{s}"/>')

for (pts, lab, lpos, dashed, both) in arrows:
    if lab:
        mx, my = lpos
        tw = max(len(s) for s in lab) * 6.6 + 12
        th = 16 * len(lab) + 2
        svg.append(f'<rect x="{mx - tw / 2:.1f}" y="{my - th / 2:.1f}" width="{tw:.1f}" height="{th}" fill="#f8fafc"/>')
        svg.append(text_lines(mx, my - th / 2, th, [(s, 's') for s in lab]))

# Chú giải
ly, lx = 1005, 40
LEG = [('site', 'site — dữ liệu một đơn vị'), ('frappe', 'frappe'), ('erpnext', 'erpnext'), ('custom', 'app tự viết'),
]
for c, t in LEG:
    svg.append(f'<rect x="{lx}" y="{ly}" width="16" height="16" fill="{APP[c][1]}"/>')
    svg.append(f'<text x="{lx + 24}" y="{ly + 13}" font-family="{SANS}" font-size="14" fill="{TXT}">{escape(t)}</text>')
    lx += 24 + len(t) * 7.4 + 30
ly = 1037
lx = 40
svg.append(f'<rect x="{lx}" y="{ly}" width="34" height="18" fill="#fff" stroke="#334155" stroke-width="1.8"/>')
svg.append(f'<text x="{lx + 42}" y="{ly + 14}" font-family="{SANS}" font-size="14" fill="{TXT}">khối có thật (tên thật viết '
           f'<tspan font-family="{MONO}" fill="#4338ca">đơn cách</tspan>)</text>')
lx += 330
svg.append(f'<rect x="{lx}" y="{ly}" width="34" height="18" fill="#fff" stroke="#64748b" stroke-width="1.8" stroke-dasharray="7 5"/>')
svg.append(f'<text x="{lx + 42}" y="{ly + 14}" font-family="{SANS}" font-size="14" fill="{TXT}">khối gom — gộp cho dễ hình dung, '
           'hệ thống không có thứ mang tên này</text>')
lx += 560
svg.append(f'<line x1="{lx}" y1="{ly + 9}" x2="{lx + 40}" y2="{ly + 9}" stroke="{LINE}" stroke-width="1.6"/>')
svg.append(f'<text x="{lx + 48}" y="{ly + 14}" font-family="{SANS}" font-size="14" fill="{TXT}">luồng khi chạy</text>')
lx += 170
svg.append(f'<line x1="{lx}" y1="{ly + 9}" x2="{lx + 40}" y2="{ly + 9}" stroke="{LINE}" stroke-width="1.6" stroke-dasharray="6 4"/>')
svg.append(f'<text x="{lx + 48}" y="{ly + 14}" font-family="{SANS}" font-size="14" fill="{TXT}">lệnh quản trị của bench</text>')
svg.append('</svg>')

os.makedirs(OUT, exist_ok=True)
duong_svg = os.path.join(OUT, TEN + '.svg')
open(duong_svg, 'w', encoding='utf-8').write('\n'.join(svg))

# draw.io để sửa tay
Q = {'"': '&quot;'}


def html(lines):
    out = []
    for s, k in lines:
        size, font, bold, col = KIND[k]
        t = escape(s)
        if bold:
            t = f'<b>{t}</b>'
        out.append(f'<font face="{font.split(",")[0]}" style="font-size:{size}px" color="{col}">{t}</font>')
    return '<br>'.join(out)


cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
for k, (x, y, w, h, title, sub, tag, real, stroke) in enumerate(frames):
    val = f'<b>{escape(title)}</b> <font color="{GREY}" style="font-size:12px">{escape(sub)}</font>'
    if tag:
        val += f'&nbsp;&nbsp;<i><font color="#94a3b8" style="font-size:12px">[{escape(tag)}]</font></i>'
    st = (f'rounded=1;arcSize=2;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor={stroke};strokeWidth=1.8;'
          f'align=left;verticalAlign=top;spacingLeft=10;fontSize=15;dashed={0 if real else 1};')
    cells.append(f'<mxCell id="f{k}" value="{escape(val, Q)}" style="{st}" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
for k, (i, x, y, w, h, lines, color, dots) in enumerate(boxes):
    f, s = APP.get(color, ('none', 'none'))
    st = f'rounded=1;arcSize=6;whiteSpace=wrap;html=1;fillColor={f};strokeColor={s};strokeWidth=1.6;'
    cells.append(f'<mxCell id="b{k}" value="{escape(html(lines), Q)}" style="{st}" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
    for j, d in enumerate(dots):
        cells.append(f'<mxCell id="b{k}d{j}" value="" style="rounded=0;fillColor={APP[d][1]};strokeColor=none;" vertex="1" parent="1">'
                     f'<mxGeometry x="{x + 10 + j * 20}" y="{y + h - 22}" width="14" height="14" as="geometry"/></mxCell>')
for j, (pts, lab, lpos, dashed, both) in enumerate(arrows):
    (sx, sy), (tx, ty) = pts[0], pts[-1]
    mids = ''.join(f'<mxPoint x="{a}" y="{b}"/>' for a, b in pts[1:-1])
    arr = f'<Array as="points">{mids}</Array>' if mids else ''
    st = (f'endArrow=classic;startArrow={"classic" if both else "none"};html=1;rounded=0;strokeColor={LINE};strokeWidth=1.6;'
          f'dashed={1 if dashed else 0};fontSize=12;labelBackgroundColor=#f8fafc;')
    cells.append(f'<mxCell id="a{j}" value="{escape("<br>".join(lab), Q)}" style="{st}" edge="1" parent="1">'
                 f'<mxGeometry relative="1" as="geometry"><mxPoint x="{sx}" y="{sy}" as="sourcePoint"/>'
                 f'<mxPoint x="{tx}" y="{ty}" as="targetPoint"/>{arr}</mxGeometry></mxCell>')
open(os.path.join(OUT, TEN + '.drawio'), 'w', encoding='utf-8').write(
    '<mxfile host="app.diagrams.net"><diagram name="Frappe tong the">'
    f'<mxGraphModel grid="1" gridSize="10" page="1" pageWidth="{W}" pageHeight="{H}" background="#f8fafc"><root>'
    + ''.join(cells) + '</root></mxGraphModel></diagram></mxfile>')

duong_png = os.path.join(OUT, TEN + '.png')
subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--window-size={W},{H}',
                f'--screenshot={duong_png}', 'file:///' + duong_svg.replace('\\', '/')], capture_output=True)
print('ok', os.path.exists(duong_png))

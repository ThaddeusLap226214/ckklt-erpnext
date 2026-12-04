import os
import subprocess
from xml.sax.saxutils import escape

OUT = r'D:\N4-HK1\Cơ sở Hệ thống thông tin\Project\docs\KienTrucHeThong\7_Frappe\hinh'
SANS = "Segoe UI, Arial, sans-serif"
MONO = "Consolas, monospace"
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
TXT, GREY, LINE = '#1f2937', '#4b5563', '#475569'
COL = {
    'plain': ('#ffffff', '#94a3b8'), 'app': ('#fdebe3', '#ea580c'), 'data': ('#e8edf3', '#475569'),
    'ext': ('#eef0f3', '#9ca3af'), 'meta': ('#ece4fb', '#7c4dff'), 'gen': ('#dcfce7', '#16a34a'),
    'site': ('#fdf0d5', '#c9971c'), 'flow': ('#dcecfd', '#1e88e5'),
}
KIND = {'b': (14, SANS, True, TXT), 'n': (13, SANS, False, TXT), 's': (12, SANS, False, GREY),
        'm': (13, MONO, False, TXT), 'mb': (14, MONO, True, TXT), 'h': (17, SANS, True, TXT)}
ACOL = {'main': '#ea580c', 'http': '#2563eb', 'aux': '#475569'}


class Ve:
    def __init__(self, ten, w, h, title):
        self.ten, self.w, self.h, self.title = ten, w, h, title
        self.frames, self.boxes, self.arrows, self.legend = [], [], [], []

    def frame(self, x, y, w, h, title, sub='', dashed=True, stroke='#94a3b8', fill='#ffffff'):
        self.frames.append((x, y, w, h, title, sub, dashed, stroke, fill))

    def box(self, x, y, w, h, lines, color='plain', sw=1.6):
        self.boxes.append((x, y, w, h, lines, color, sw))

    def arrow(self, pts, label='', lpos=None, kind='aux', dashed=False, both=False):
        self.arrows.append((pts, label, lpos, kind, dashed, both))

    @staticmethod
    def _text(cx, y, h, lines):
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
                       f'fill="{col}" text-anchor="middle">{escape(s)}</text>')
        return ''.join(out)

    def render(self):
        W, H = self.w, self.h
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>']
        for k, c in ACOL.items():
            svg.append(f'<marker id="ah_{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                       f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>')
        svg.append('</defs>')
        svg.append(f'<rect width="{W}" height="{H}" fill="#f8fafc"/>')
        svg.append(f'<text x="{W / 2}" y="40" font-family="{SANS}" font-size="24" font-weight="700" fill="#111827" '
                   f'text-anchor="middle">{escape(self.title)}</text>')
        for (x, y, w, h, title, sub, dashed, stroke, fill) in self.frames:
            d = ' stroke-dasharray="7 5"' if dashed else ''
            svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.8"{d}/>')
            svg.append(f'<text x="{x + 14}" y="{y + 26}" font-family="{SANS}" font-size="15" font-weight="700" fill="{stroke if stroke != "#94a3b8" else TXT}">'
                       f'{escape(title)}<tspan font-size="12" font-weight="400" fill="{GREY}" dx="8">{escape(sub)}</tspan></text>')
        for (pts, lab, lpos, kind, dashed, both) in self.arrows:
            d = ' stroke-dasharray="6 4"' if dashed else ''
            st = f' marker-start="url(#ah_{kind})"' if both else ''
            svg.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{ACOL[kind]}" '
                       f'stroke-width="{2.4 if kind == "main" else 1.7}"{d} marker-end="url(#ah_{kind})"{st}/>')
        for (x, y, w, h, lines, color, sw) in self.boxes:
            if color != 'none':
                f, s = COL[color]
                svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
            svg.append(self._text(x + w / 2, y, h, lines))
        for (pts, lab, lpos, kind, dashed, both) in self.arrows:
            if lab:
                mx, my = lpos
                tw = len(lab) * 6.6 + 12
                svg.append(f'<rect x="{mx - tw / 2:.1f}" y="{my - 9}" width="{tw:.1f}" height="18" fill="#f8fafc"/>')
                svg.append(f'<text x="{mx}" y="{my + 4}" font-family="{SANS}" font-size="12" fill="{ACOL[kind]}" '
                           f'text-anchor="middle">{escape(lab)}</text>')
        lx, ly = 40, H - 34
        for kind, val, t in self.legend:
            if kind == 'box':
                f, s = COL[val]
                svg.append(f'<rect x="{lx}" y="{ly}" width="26" height="18" rx="4" fill="{f}" stroke="{s}" stroke-width="1.6"/>')
                lx += 34
            elif kind == 'frame':
                svg.append(f'<rect x="{lx}" y="{ly}" width="26" height="18" rx="4" fill="#fff" stroke="#94a3b8" '
                           f'stroke-width="1.6" stroke-dasharray="6 4"/>')
                lx += 34
            else:
                d = ' stroke-dasharray="6 4"' if kind == 'dash' else ''
                svg.append(f'<line x1="{lx}" y1="{ly + 9}" x2="{lx + 36}" y2="{ly + 9}" stroke="{ACOL[val]}" stroke-width="2"{d} '
                           f'marker-end="url(#ah_{val})"/>')
                lx += 44
            svg.append(f'<text x="{lx}" y="{ly + 14}" font-family="{SANS}" font-size="14" fill="{TXT}">{escape(t)}</text>')
            lx += len(t) * 7.2 + 34
        svg.append('</svg>')
        os.makedirs(OUT, exist_ok=True)
        p_svg = os.path.join(OUT, self.ten + '.svg')
        open(p_svg, 'w', encoding='utf-8').write('\n'.join(svg))
        self._drawio()
        p_png = os.path.join(OUT, self.ten + '.png')
        subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--window-size={W},{H}',
                        f'--screenshot={p_png}', 'file:///' + p_svg.replace('\\', '/')], capture_output=True)
        print('ok', os.path.exists(p_png))

    def _drawio(self):
        Q = {'"': '&quot;'}
        cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
        for k, (x, y, w, h, title, sub, dashed, stroke, fill) in enumerate(self.frames):
            val = f'<b>{escape(title)}</b> <font color="{GREY}" style="font-size:12px">{escape(sub)}</font>'
            st = (f'rounded=1;arcSize=2;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};strokeWidth=1.8;'
                  f'align=left;verticalAlign=top;spacingLeft=10;fontSize=15;dashed={1 if dashed else 0};')
            cells.append(f'<mxCell id="f{k}" value="{escape(val, Q)}" style="{st}" vertex="1" parent="1">'
                         f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        for k, (x, y, w, h, lines, color, sw) in enumerate(self.boxes):
            f, s = COL.get(color, ('none', 'none'))
            val = '<br>'.join((f'<b>{escape(t)}</b>' if KIND[kd][2] else escape(t)) for t, kd in lines)
            st = f'rounded=1;arcSize=6;whiteSpace=wrap;html=1;fillColor={f};strokeColor={s};strokeWidth={sw};fontSize=13;'
            cells.append(f'<mxCell id="b{k}" value="{escape(val, Q)}" style="{st}" vertex="1" parent="1">'
                         f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        for j, (pts, lab, lpos, kind, dashed, both) in enumerate(self.arrows):
            (sx, sy), (tx, ty) = pts[0], pts[-1]
            mids = ''.join(f'<mxPoint x="{a}" y="{b}"/>' for a, b in pts[1:-1])
            arr = f'<Array as="points">{mids}</Array>' if mids else ''
            st = (f'endArrow=classic;startArrow={"classic" if both else "none"};html=1;rounded=0;strokeColor={ACOL[kind]};'
                  f'strokeWidth=1.8;dashed={1 if dashed else 0};fontSize=12;labelBackgroundColor=#f8fafc;')
            cells.append(f'<mxCell id="a{j}" value="{escape(lab, Q)}" style="{st}" edge="1" parent="1">'
                         f'<mxGeometry relative="1" as="geometry"><mxPoint x="{sx}" y="{sy}" as="sourcePoint"/>'
                         f'<mxPoint x="{tx}" y="{ty}" as="targetPoint"/>{arr}</mxGeometry></mxCell>')
        open(os.path.join(OUT, self.ten + '.drawio'), 'w', encoding='utf-8').write(
            f'<mxfile host="app.diagrams.net"><diagram name="{self.ten}"><mxGraphModel grid="1" gridSize="10" page="1" '
            f'pageWidth="{self.w}" pageHeight="{self.h}" background="#f8fafc"><root>' + ''.join(cells) +
            '</root></mxGraphModel></diagram></mxfile>')

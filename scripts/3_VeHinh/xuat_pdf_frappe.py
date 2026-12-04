import os
import re
import shutil
import subprocess
import sys

import markdown
from pypdf import PdfWriter

sys.stdout.reconfigure(encoding='utf-8')
DIR = r'D:\N4-HK1\Cơ sở Hệ thống thông tin\Project\docs\KienTrucHeThong\7_Frappe'
MD = os.path.join(DIR, 'BaoCao_KienTruc_Frappe_3SoDo.md')
OUT = os.path.join(DIR, 'BaoCao_KienTruc_Frappe_3SoDo.pdf')
TAM = os.path.join(DIR, '_tam')
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'

CSS_DOC = """
@page { size: A4 portrait; margin: 16mm 15mm 16mm 15mm; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 10.5pt; color: #1f2937; line-height: 1.45; }
h1 { font-size: 19pt; margin: 0 0 4pt; } h2 { font-size: 14pt; margin: 14pt 0 6pt; border-bottom: 1.5px solid #cbd5e1; padding-bottom: 3pt; }
h3 { font-size: 12pt; margin: 12pt 0 5pt; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 9pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #cbd5e1; padding: 4pt 5pt; vertical-align: top; text-align: left; }
th { background: #eef2f7; }
table:has(th:nth-child(5)) { font-size: 8.3pt; table-layout: fixed; }
table:has(th:nth-child(5)) th:nth-child(1) { width: 9%; } table:has(th:nth-child(5)) th:nth-child(2) { width: 11%; }
table:has(th:nth-child(5)) th:nth-child(3) { width: 21%; } table:has(th:nth-child(5)) th:nth-child(4) { width: 31%; }
table:has(th:nth-child(5)) th:nth-child(5) { width: 28%; }
code { font-family: Consolas, monospace; font-size: 8.8pt; background: #f1f5f9; padding: 0 2px; }
ol, ul { margin: 4pt 0 8pt 16pt; padding: 0; } li { margin: 2pt 0; }
"""
CSS_IMG = """
@page { size: A4 landscape; margin: 0; }
html, body { margin: 0; padding: 0; background: #f8fafc; }
img { display: block; width: 297mm; height: 210mm; object-fit: contain; }
"""


def in_pdf(html, ten):
    p_html = os.path.join(TAM, ten + '.html')
    p_pdf = os.path.join(TAM, ten + '.pdf')
    open(p_html, 'w', encoding='utf-8').write(html)
    subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf={p_pdf}', 'file:///' + p_html.replace('\\', '/')], capture_output=True)
    if not os.path.exists(p_pdf):
        raise SystemExit('LOI: khong tao duoc ' + p_pdf)
    return p_pdf


os.makedirs(TAM, exist_ok=True)
text = open(MD, encoding='utf-8').read()
text = re.sub(r'^---\s*$', '', text, flags=re.M)
parts = re.split(r'^!\[[^\]]*\]\((hinh/[^)]+)\)\s*$', text, flags=re.M)

# parts: [md, hình, md, hình, md...]; tiêu đề "## N." đứng cuối đoạn trước được chuyển sang đầu đoạn sau
pdfs = []
carry = ''
for k, part in enumerate(parts):
    if k % 2 == 0:
        body = carry + part
        carry = ''
        lines = body.rstrip().split('\n')
        if k + 1 < len(parts) and lines and lines[-1].startswith('## '):
            carry = lines.pop() + '\n'
            body = '\n'.join(lines)
        if body.strip():
            html = markdown.markdown(body, extensions=['tables', 'sane_lists'])
            pdfs.append(in_pdf(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS_DOC}</style></head>'
                               f'<body>{html}</body></html>', f'doc{k}'))
    else:
        svg = os.path.join(DIR, part.replace('/', os.sep)).replace('.png', '.svg')
        src = 'file:///' + svg.replace('\\', '/')
        pdfs.append(in_pdf(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS_IMG}</style></head>'
                           f'<body><img src="{src}"></body></html>', f'img{k}'))

w = PdfWriter()
for p in pdfs:
    w.append(p)
with open(OUT, 'wb') as f:
    w.write(f)
shutil.rmtree(TAM)

import pymupdf
doc = pymupdf.open(OUT)
n = len(doc)
for i, page in enumerate(doc):
    r = page.rect
    page.insert_textbox(pymupdf.Rect(0, r.height - 30, r.width, r.height - 12), f'Trang {i + 1} / {n}',
                        fontsize=9, fontname='helv', color=(0.35, 0.35, 0.4), align=1)
doc.save(OUT + '.tmp')
doc.close()
os.replace(OUT + '.tmp', OUT)
print('ok', OUT, n, 'trang')

import re
import subprocess
import sys
from pathlib import Path

import markdown

THU_MUC = Path(__file__).resolve().parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

CSS = """
@page { size: A4; margin: 18mm 16mm; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 11pt; line-height: 1.55; color: #222; }
h1 { font-size: 20pt; border-bottom: 2px solid #2b5797; padding-bottom: 4px; margin-top: 28px; page-break-before: always; }
h1:first-of-type { page-break-before: avoid; }
h2 { font-size: 15pt; color: #2b5797; margin-top: 22px; }
h3 { font-size: 12.5pt; margin-top: 18px; }
table { border-collapse: collapse; width: 100%; margin: 10px 0; font-size: 9.5pt; page-break-inside: auto; }
th, td { border: 1px solid #bbb; padding: 4px 6px; vertical-align: top; }
th { background: #e8eef7; }
tr { page-break-inside: avoid; }
code { font-family: Consolas, monospace; font-size: 9pt; background: #f3f3f3; padding: 0 2px; }
pre { background: #f6f6f6; border: 1px solid #ddd; padding: 8px; white-space: pre-wrap; font-size: 9pt; }
blockquote { border-left: 4px solid #2b5797; margin: 10px 0; padding: 4px 12px; background: #f4f7fb; }
img { max-width: 100%; border: 1px solid #ccc; margin: 6px 0; }
em { color: #555; }
.mermaid { text-align: center; margin: 10px 0; }
"""


def doi_mermaid(html: str) -> str:
    return re.sub(
        r'<pre><code class="language-mermaid">(.*?)</code></pre>',
        lambda m: '<div class="mermaid">' + m.group(1) + "</div>",
        html,
        flags=re.S,
    )


def main(ten_ra: str, cac_file: list[str]) -> None:
    noi_dung = "\n\n".join((THU_MUC / f).read_text(encoding="utf-8") for f in cac_file)
    html = markdown.markdown(noi_dung, extensions=["tables", "fenced_code", "sane_lists"])
    html = doi_mermaid(html)
    trang = f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{CSS}</style>
<script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
<script>window.addEventListener('load',()=>{{ if(window.mermaid){{mermaid.initialize({{startOnLoad:false}});mermaid.run();}} }});</script>
</head><body>{html}</body></html>"""
    file_html = THU_MUC / (ten_ra + ".html")
    file_html.write_text(trang, encoding="utf-8")
    file_pdf = THU_MUC / (ten_ra + ".pdf")
    subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
         "--virtual-time-budget=15000", f"--print-to-pdf={file_pdf}", file_html.as_uri()],
        check=True, capture_output=True,
    )
    print(file_pdf, file_pdf.stat().st_size, "byte")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])

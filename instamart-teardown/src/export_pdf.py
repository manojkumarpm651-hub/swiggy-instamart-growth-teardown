"""
Build memo.pdf from memo.md.

    python src/export_pdf.py

Requires: markdown, weasyprint  (see requirements.txt)
On Debian/Ubuntu weasyprint also needs:
    apt-get install libpango-1.0-0 libpangoft2-1.0-0 libcairo2
"""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC_MD = os.path.join(ROOT, "memo.md")
OUT_PDF = os.path.join(ROOT, "memo.pdf")

CSS = """
@page {
    size: A4;
    margin: 20mm 18mm 22mm 18mm;
    @bottom-center {
        content: counter(page);
        font-family: 'DejaVu Sans', sans-serif;
        font-size: 8pt;
        color: #8a8a8a;
    }
}
body {
    font-family: 'DejaVu Serif', Georgia, serif;
    font-size: 10pt;
    line-height: 1.52;
    color: #1a1a1a;
}
h1 {
    font-family: 'DejaVu Sans', sans-serif;
    font-size: 21pt; line-height: 1.2; margin: 0 0 4pt 0;
    color: #111;
}
h2 {
    font-family: 'DejaVu Sans', sans-serif;
    font-size: 13pt; margin: 20pt 0 7pt 0;
    padding-bottom: 3pt; border-bottom: 0.6pt solid #d8d8d8;
    page-break-after: avoid;
}
h3 {
    font-family: 'DejaVu Sans', sans-serif;
    font-size: 10.5pt; margin: 14pt 0 5pt 0; color: #333;
    page-break-after: avoid;
}
p { margin: 0 0 8pt 0; }
strong { color: #000; }
table {
    border-collapse: collapse; width: 100%;
    margin: 10pt 0; font-size: 8.2pt;
    font-family: 'DejaVu Sans', sans-serif;
    page-break-inside: avoid;
}
th {
    background: #f4f4f4; text-align: left;
    padding: 4pt 5pt; border-bottom: 0.8pt solid #bbb;
    font-weight: bold;
}
td { padding: 3.5pt 5pt; border-bottom: 0.4pt solid #e8e8e8; }
blockquote {
    margin: 11pt 0; padding: 8pt 12pt;
    background: #faf6f2; border-left: 2.5pt solid #c1440e;
    page-break-inside: avoid;
}
blockquote p:last-child { margin-bottom: 0; }
code {
    font-family: 'DejaVu Sans Mono', monospace; font-size: 8pt;
    background: #f4f4f4; padding: 1pt 3pt; border-radius: 2pt;
}
pre {
    background: #f7f7f7; padding: 8pt; border-radius: 3pt;
    font-size: 8pt; line-height: 1.4; overflow-wrap: break-word;
    page-break-inside: avoid;
}
pre code { background: none; padding: 0; }
img { max-width: 100%; }
hr { border: none; border-top: 0.5pt solid #ddd; margin: 16pt 0; }
ul, ol { margin: 0 0 8pt 0; padding-left: 16pt; }
li { margin-bottom: 3pt; }
a { color: #2b6a8f; text-decoration: none; }
"""


def main():
    try:
        import markdown
        from weasyprint import CSS as WeasyCSS, HTML
    except ImportError as exc:
        sys.exit(f"Missing dependency: {exc}\nRun: pip install -r requirements.txt")

    if not os.path.exists(SRC_MD):
        sys.exit(f"Not found: {SRC_MD}")

    with open(SRC_MD, encoding="utf-8") as fh:
        text = fh.read()

    html_body = markdown.markdown(
        text, extensions=["tables", "fenced_code", "attr_list", "sane_lists"]
    )
    html = (f"<!DOCTYPE html><html><head><meta charset='utf-8'>"
            f"<title>The Discount Mirage</title></head>"
            f"<body>{html_body}</body></html>")

    HTML(string=html, base_url=ROOT).write_pdf(
        OUT_PDF, stylesheets=[WeasyCSS(string=CSS)]
    )
    size = os.path.getsize(OUT_PDF) / 1024
    print(f"Wrote {os.path.relpath(OUT_PDF, ROOT)}  ({size:.0f} KB)")


if __name__ == "__main__":
    main()

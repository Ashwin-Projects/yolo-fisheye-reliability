"""Build paper/paper.html and paper/paper.pdf from paper/paper.md.

Same pipeline and style as the YOLO11n detector reliability report
(yolo11n-detector-reliability/report/build_report.py): Python-Markdown with the tables
extension, its CSS, headings and figures kept with the block after them, and headless
Microsoft Edge (or Chrome) printing the HTML on A4.

Usage: python paper/build_paper.py [--figure]
  --figure  first redraw paper/figures/ with make_figure.py (needs the archive results)
Requires: pip install markdown (and matplotlib, pandas for --figure)
"""

import argparse
import re
import subprocess
import tempfile
import time
from pathlib import Path

import markdown

PAPER = Path(__file__).resolve().parent
BROWSERS = [Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
            Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
            Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")]

CSS = """
@page { size: A4; margin: 14mm 15mm 14mm 15mm; }
body { font-family: Cambria, Georgia, serif; font-size: 9.4pt; line-height: 1.3; color: #111; }
h1 { font-size: 14.5pt; line-height: 1.22; margin: 0 0 4px 0; }
h2 { font-size: 11pt; margin: 9px 0 3px 0; }
p { margin: 3px 0 5px 0; text-align: justify; }
ul { margin: 2px 0 5px 0; padding-left: 18px; }
li { margin: 1px 0; }
table { border-collapse: collapse; margin: 4px 0 6px 0; font-size: 8.4pt; width: 100%; }
th, td { border-bottom: 1px solid #bbb; padding: 1.5px 5px; text-align: right; }
th:first-child, td:first-child { text-align: left; }
th { border-bottom: 1.5px solid #333; }
img { display: block; margin: 4px auto 0 auto; }
img[alt="Figure 1"] { width: 7.0in; }
.keep { break-inside: avoid; page-break-inside: avoid; }
em { font-size: 8.6pt; }
code { font-size: 8.6pt; }
"""


def keep_together(html):
    """Wrap each h2 with the block after it, each table caption with its table, and each
    figure with its caption, so a page break cannot separate them."""
    block = r"(?:<p>.*?</p>|<ul>.*?</ul>|<table>.*?</table>)"
    html = re.sub(rf"(<h2>.*?</h2>\s*(?:<!--.*?-->\s*)?{block})", r'<div class="keep">\1</div>', html,
                  flags=re.S)
    html = re.sub(r"(<p><strong>Table \d+\.</strong>.*?</p>\s*<table>.*?</table>)",
                  r'<div class="keep">\1</div>', html, flags=re.S)
    return re.sub(r"(<p><img [^>]*></p>\s*<p><em>.*?</em></p>)", r'<div class="keep">\1</div>',
                  html, flags=re.S)


def print_pdf(html_path, pdf_path):
    browser = next(b for b in BROWSERS if b.exists())
    # Print to a temporary file so a failed build keeps the previous PDF. A separate
    # profile keeps headless Edge from handing off to a running browser instance.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temp:
        staged = Path(temp) / "out.pdf"
        subprocess.run([str(browser), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={Path(temp) / 'profile'}", f"--print-to-pdf={staged}",
                        html_path.as_uri()], check=True, capture_output=True, timeout=120)
        deadline = time.monotonic() + 60
        while time.monotonic() < deadline:
            payload = staged.read_bytes() if staged.exists() else b""
            if payload.startswith(b"%PDF-") and payload.rstrip().endswith(b"%%EOF"):
                break
            time.sleep(1)
        else:
            raise RuntimeError(f"{browser.name} did not produce a complete PDF")
        n_pages = len(re.findall(rb"/Type\s*/Page[^s]", payload))
        if not n_pages:
            raise RuntimeError("The rendered PDF contains no pages")
        staged.replace(pdf_path)
    return n_pages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", action="store_true", help="redraw the figure first")
    args = parser.parse_args()
    if args.figure:
        import make_figure
        make_figure.main([])
    md_text = (PAPER / "paper.md").read_text(encoding="utf-8")
    title = re.match(r"# (.*)", md_text).group(1)
    body = keep_together(markdown.markdown(md_text, extensions=["tables"]))
    html = (f"<!doctype html><html lang=\"en\"><head><meta charset='utf-8'><title>{title}</title>"
            f"<style>{CSS}</style></head><body>{body}</body></html>\n")
    html_path = PAPER / "paper.html"
    html_path.write_text(html, encoding="utf-8", newline="\n")
    n_pages = print_pdf(html_path, PAPER / "paper.pdf")
    print(f"Wrote {html_path} and {PAPER / 'paper.pdf'} ({n_pages} pages)")


if __name__ == "__main__":
    main()

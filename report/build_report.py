"""Build report/report.html and report/report.pdf from report/report.md.

HTML: Python-Markdown (tables extension) wrapped in the sharing edition's inline style.
PDF: headless Microsoft Edge (or Chrome) prints the HTML rendering on A4.

This reproduces the method used for the original sharing edition (commit 0d80a73):
without the caption rule marked in CSS, rendering that commit's report.md gives its
report.html byte for byte, apart from a final newline.

Usage: python report/build_report.py   (requires: pip install markdown)
"""

import re
import subprocess
import tempfile
import time
from pathlib import Path

import markdown

REPORT = Path(__file__).resolve().parent
BROWSERS = [Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
            Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
            Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")]

CSS = ("@page{size:A4;margin:15mm}body{max-width:900px;margin:auto;font:14px/1.45 Georgia,serif;"
       "color:#18232f}h1,h2{line-height:1.18;break-after:avoid}img{width:100%;height:auto}"
       "table{width:100%;border-collapse:collapse;font-size:10px;break-inside:avoid}"
       "th,td{border-bottom:1px solid #bbc3cd;padding:3px}p:has(img){break-inside:avoid}"
       # Added after the original build: keep a table caption on the same page as its table.
       "p:has(+table){break-after:avoid}")


def build_html(md_text):
    title = re.match(r"# (.*)", md_text).group(1)
    body = markdown.markdown(md_text, extensions=["tables"])
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title>'
            f"<style>{CSS}</style></head><body>{body}</body></html>\n")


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
    md_text = (REPORT / "report.md").read_text(encoding="utf-8")
    html_path = REPORT / "report.html"
    html_path.write_text(build_html(md_text), encoding="utf-8", newline="\n")
    n_pages = print_pdf(html_path, REPORT / "report.pdf")
    print(f"Wrote {html_path} and {REPORT / 'report.pdf'} ({n_pages} pages)")


if __name__ == "__main__":
    main()

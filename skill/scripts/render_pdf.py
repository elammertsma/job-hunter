#!/usr/bin/env python3
"""Render an HTML or .docx file to PDF and check the page count.

Standard library only. It looks for converters already on the computer:

  HTML  -> Chrome, Edge or Chromium (headless print to PDF)
  .docx -> LibreOffice (soffice), or Microsoft Word through the optional
           docx2pdf package

Usage:
  render_pdf.py --check
  render_pdf.py INPUT.html OUTPUT.pdf [--expect-pages N]
  render_pdf.py INPUT.docx OUTPUT.pdf [--expect-pages N]
  render_pdf.py --count-pages FILE.pdf

Exit codes: 0 ok, 1 usage or conversion error, 2 no converter found,
3 page count differs from --expect-pages.
"""

import argparse
import importlib.util
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import zlib

BROWSER_NAMES = [
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
    "chrome", "microsoft-edge", "microsoft-edge-stable", "msedge",
]
BROWSER_PATHS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]
OFFICE_NAMES = ["soffice", "libreoffice"]
OFFICE_PATHS = [
    "/Applications/LibreOffice.app/Contents/MacOS/soffice",
    r"C:\Program Files\LibreOffice\program\soffice.exe",
    r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
]


def find_program(names, paths, env_var):
    override = os.environ.get(env_var)
    if override and os.path.exists(override):
        return override
    for name in names:
        found = shutil.which(name)
        if found:
            return found
    local = os.environ.get("LOCALAPPDATA")
    if local:
        paths = paths + [os.path.join(local, r"Google\Chrome\Application\chrome.exe")]
    for path in paths:
        if os.path.exists(path):
            return path
    return None


def find_browser():
    return find_program(BROWSER_NAMES, BROWSER_PATHS, "RENDER_PDF_BROWSER")


def find_office():
    return find_program(OFFICE_NAMES, OFFICE_PATHS, "RENDER_PDF_OFFICE")


def has_docx2pdf():
    return importlib.util.find_spec("docx2pdf") is not None and sys.platform in ("darwin", "win32")


def count_pages(pdf_path):
    """Count pages without third-party packages.

    Counts page objects in the plain file. If none are visible (the PDF keeps
    them in compressed object streams), inflates the streams and counts there.
    """
    data = pathlib.Path(pdf_path).read_bytes()
    page = re.compile(rb"/Type\s*/Page(?![a-zA-Z])")
    count = len(page.findall(data))
    if count:
        return count
    for match in re.finditer(rb"stream\r?\n", data):
        start = match.end()
        end = data.find(b"endstream", start)
        if end == -1:
            continue
        try:
            inflated = zlib.decompressobj().decompress(data[start:end])
        except zlib.error:
            continue
        count += len(page.findall(inflated))
    return count


def render_html(src, out):
    browser = find_browser()
    if not browser:
        print("No browser found for HTML. Install Chrome, Edge or Chromium, "
              "or set RENDER_PDF_BROWSER to its path.", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory() as profile:
        base = [
            browser, "--disable-gpu", "--no-first-run", "--no-pdf-header-footer",
            f"--user-data-dir={profile}", f"--print-to-pdf={out}",
        ]
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            base.append("--no-sandbox")
        last = None
        for headless in ("--headless=new", "--headless"):
            last = subprocess.run(base + [headless, src.as_uri()],
                                  capture_output=True, text=True, timeout=180)
            if out.exists() and out.stat().st_size > 0:
                return 0
        print("The browser did not produce a PDF.\n" + (last.stderr or "")[-2000:],
              file=sys.stderr)
        return 1


def render_docx(src, out):
    office = find_office()
    if office:
        with tempfile.TemporaryDirectory() as work, tempfile.TemporaryDirectory() as profile:
            result = subprocess.run(
                [office, f"-env:UserInstallation={pathlib.Path(profile).as_uri()}",
                 "--headless", "--convert-to", "pdf", "--outdir", work, str(src)],
                capture_output=True, text=True, timeout=300)
            made = pathlib.Path(work) / (src.stem + ".pdf")
            if made.exists() and made.stat().st_size > 0:
                shutil.move(str(made), str(out))
                return 0
            print("LibreOffice did not produce a PDF.\n" + (result.stderr or "")[-2000:],
                  file=sys.stderr)
            return 1
    if has_docx2pdf():
        from docx2pdf import convert
        convert(str(src), str(out))
        if out.exists() and out.stat().st_size > 0:
            return 0
        print("Word did not produce a PDF.", file=sys.stderr)
        return 1
    print("No converter found for .docx. Install LibreOffice, or on macOS or "
          "Windows with Microsoft Word run: pip install docx2pdf", file=sys.stderr)
    return 2


def check():
    browser = find_browser()
    office = find_office()
    word = has_docx2pdf()
    print(f"HTML to PDF:  {'ok, ' + browser if browser else 'MISSING. Install Chrome, Edge or Chromium.'}")
    if office:
        print(f"docx to PDF:  ok, {office}")
    elif word:
        print("docx to PDF:  ok, Microsoft Word through docx2pdf")
    else:
        print("docx to PDF:  MISSING. Install LibreOffice, or use Word with: pip install docx2pdf")
    return 0 if (browser and (office or word)) else 2


def main():
    parser = argparse.ArgumentParser(description="Render HTML or .docx to PDF and check the page count.")
    parser.add_argument("input", nargs="?")
    parser.add_argument("output", nargs="?")
    parser.add_argument("--expect-pages", type=int, metavar="N")
    parser.add_argument("--check", action="store_true", help="list available converters")
    parser.add_argument("--count-pages", metavar="PDF", help="print the page count of a PDF")
    args = parser.parse_args()

    if args.check:
        return check()
    if args.count_pages:
        print(count_pages(args.count_pages))
        return 0
    if not args.input or not args.output:
        parser.print_usage(sys.stderr)
        return 1

    src = pathlib.Path(args.input).resolve()
    out = pathlib.Path(args.output).resolve()
    if not src.exists():
        print(f"Input not found: {src}", file=sys.stderr)
        return 1
    if src == out:
        print("Input and output are the same file.", file=sys.stderr)
        return 1
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()

    suffix = src.suffix.lower()
    if suffix in (".html", ".htm"):
        code = render_html(src, out)
    elif suffix == ".docx":
        code = render_docx(src, out)
    else:
        print(f"Unsupported input type: {suffix}. Use .html or .docx.", file=sys.stderr)
        return 1
    if code:
        return code

    pages = count_pages(out)
    print(f"Wrote {out} ({pages} page{'s' if pages != 1 else ''})")
    if args.expect_pages is not None and pages != args.expect_pages:
        print(f"Page count is {pages}, expected {args.expect_pages}.", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
#
# Print each papers/NAME/paper.html to docs/assets/papers/NAME.pdf.
#
# The papers are written in HTML with a print stylesheet (papers/paper.css)
# so that no TeX installation is needed: any Chromium-based browser can
# print them.  Edge is tried first because it ships with Windows.
#
#     python tools/build-papers.py            # all papers
#     python tools/build-papers.py ghost-busting
#
# The PDFs are committed, so the site build itself doesn't need a browser.

import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPERS = ROOT / "papers"
OUT = ROOT / "docs" / "assets" / "papers"

CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]


def find_browser():
    for name in ("msedge", "microsoft-edge", "google-chrome", "chromium",
                 "chromium-browser", "chrome"):
        path = shutil.which(name)
        if path:
            return path
    for path in CANDIDATES:
        if os.path.exists(path):
            return path
    sys.exit("No Edge or Chrome found to print the papers with.")


def build(browser, name):
    source = PAPERS / name / "paper.html"
    if not source.exists():
        sys.exit(f"No such paper: {source}")
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / f"{name}.pdf"
    target.unlink(missing_ok=True)

    # A throwaway profile keeps this from touching the user's browser
    # session, and lets it run while the browser is open.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        subprocess.run([
            browser,
            "--headless=new",
            "--disable-gpu",
            f"--user-data-dir={profile}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={target}",
            source.as_uri(),
        ], check=True, capture_output=True)

        # On Windows the launcher can exit while a child process is still
        # writing the PDF, so wait for the file to appear and stop growing.
        size = -1
        for _ in range(120):
            if target.exists() and target.stat().st_size == size > 0:
                break
            size = target.stat().st_size if target.exists() else -1
            time.sleep(0.5)
        else:
            sys.exit(f"The browser didn't write {target}")

    print(f"{target.relative_to(ROOT)}  ({target.stat().st_size // 1024} KB)")


def main():
    browser = find_browser()
    names = sys.argv[1:] or sorted(
        p.name for p in PAPERS.iterdir() if (p / "paper.html").exists()
    )
    for name in names:
        build(browser, name)


if __name__ == "__main__":
    main()

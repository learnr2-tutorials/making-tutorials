#!/usr/bin/env python3
"""Take a picture of a web page.

    python3 page_shot.py URL OUT.png [WIDTH HEIGHT [JAVASCRIPT]]

JAVASCRIPT, if given, runs in the page first. Needs the playwright package and
its Chromium (`playwright install chromium`).
"""
import sys

from playwright.sync_api import sync_playwright

if len(sys.argv) < 3:
    sys.exit(__doc__)
url, out, *rest = sys.argv[1:]
width = int(rest[0]) if rest else 1200
height = int(rest[1]) if len(rest) > 1 else 850

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": width, "height": height})
    page.goto(url, wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(1500)
    if len(rest) > 2:
        page.evaluate(rest[2])
        page.wait_for_timeout(1000)
    page.screenshot(path=out)
    browser.close()

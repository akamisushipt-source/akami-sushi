"""Scroll-triggered lazy-load verification. Usage: python qa_scroll.py [base-url]"""
import sys
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8124/"
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1280, "height": 800})
    page = ctx.new_page()
    errs = []
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(BASE, wait_until="load", timeout=60000)
    page.click("#consentReject")
    page.evaluate("""async () => {
        for (let y = 0; y < document.body.scrollHeight; y += 600) {
            window.scrollTo(0, y); await new Promise(r => setTimeout(r, 220));
        }
        window.scrollTo(0, 0);
    }""")
    page.wait_for_timeout(2500)
    imgs = page.evaluate("""() => Array.from(document.images).map(i => ({
        src: (i.currentSrc || i.src).split('/').pop(), nat: i.naturalWidth, complete: i.complete}))""")
    broken = [i for i in imgs if i["nat"] == 0]
    print("total:", len(imgs), "broken-after-scroll:", broken)
    print("pageerrors:", errs)
    ctx.close(); b.close()

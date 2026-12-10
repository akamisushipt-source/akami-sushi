from playwright.sync_api import sync_playwright
import sys
base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8124/"
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(base + "?v=4", wait_until="networkidle", timeout=60000)
    pg.wait_for_timeout(800)
    print("prefs display before customize:", pg.evaluate("getComputedStyle(document.getElementById('consentPrefs')).display"))
    print("save btn display before:", pg.evaluate("getComputedStyle(document.getElementById('consentSave')).display"))
    pg.screenshot(path="qa-shots/desktop-hero-fixed.png")
    pg.click("#consentCustomize"); pg.wait_for_timeout(400)
    print("prefs display after customize:", pg.evaluate("getComputedStyle(document.getElementById('consentPrefs')).display"))
    print("pageerrors:", errs)
    ctx.close(); b.close()

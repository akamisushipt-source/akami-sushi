"""Playwright: Digital/Original menu tabs. Usage: python qa_tabs.py [base]"""
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8124/"
with sync_playwright() as p:
    b = p.chromium.launch()
    errs = []
    ctx = b.new_context(viewport={"width": 1280, "height": 800})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.goto(BASE + "menu.html", wait_until="networkidle", timeout=60000)
    pg.click("#consentReject"); pg.wait_for_timeout(700)
    out = {}
    out["default_digital_visible"] = pg.evaluate("!document.getElementById('panel-digital').hidden")
    out["items"] = pg.evaluate("document.querySelectorAll('.mi').length")
    pg.click("#tab-original-btn"); pg.wait_for_timeout(500)
    out["original_visible"] = pg.evaluate("!document.getElementById('panel-original').hidden")
    out["digital_hidden"] = pg.evaluate("document.getElementById('panel-digital').hidden")
    out["orig_images"] = pg.evaluate("document.querySelectorAll('.orig-open img').length")
    pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    pg.wait_for_timeout(2500)
    out["orig_natural"] = pg.evaluate("Array.from(document.querySelectorAll('.orig-open img')).map(i => i.naturalWidth)")
    pg.evaluate("document.getElementById('panel-original').scrollIntoView()")
    pg.screenshot(path="qa-shots/menu-original-desktop.png")
    # open dialog page 1
    pg.click(".orig-open >> nth=0"); pg.wait_for_timeout(700)
    out["dialog_open"] = pg.evaluate("document.getElementById('origDialog').open")
    out["dialog_title"] = pg.evaluate("document.getElementById('dlgTitle').textContent")
    out["dialog_img_nat"] = pg.evaluate("document.getElementById('dlgImg').naturalWidth")
    pg.screenshot(path="qa-shots/menu-original-dialog.png")
    pg.click("#dlgNext"); pg.wait_for_timeout(500)
    out["dialog_next_title"] = pg.evaluate("document.getElementById('dlgTitle').textContent")
    pg.click("#dlgZoom"); pg.wait_for_timeout(400)
    out["dialog_zoomed"] = pg.evaluate("document.getElementById('origDialog').classList.contains('zoomed')")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(400)
    out["dialog_closed_esc"] = pg.evaluate("!document.getElementById('origDialog').open")
    # back to digital via button
    pg.click("#backToDigital"); pg.wait_for_timeout(400)
    out["back_to_digital"] = pg.evaluate("!document.getElementById('panel-digital').hidden")
    # EN labels
    pg.click("[data-lang-btn='en']"); pg.wait_for_timeout(400)
    out["tab_en"] = pg.evaluate("document.getElementById('tab-original-btn').textContent.trim()")
    out["pg1_en"] = pg.evaluate("document.querySelectorAll('.pg-name')[0].textContent.trim()")
    # deep link
    pg.goto(BASE + "menu.html?v=deeplink#original", wait_until="networkidle", timeout=60000)
    out["deeplink_original"] = pg.evaluate("!document.getElementById('panel-original').hidden")
    # category anchor from original -> digital
    pg.evaluate("document.getElementById('panel-original').scrollIntoView()")
    out["hash_after_deeplink"] = pg.evaluate("location.hash")
    ctx.close()
    # mobile
    ctx2 = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    pg2 = ctx2.new_page()
    pg2.goto(BASE + "menu.html", wait_until="networkidle", timeout=60000)
    pg2.click("#consentReject"); pg2.wait_for_timeout(700)
    pg2.click("#tab-original-btn"); pg2.wait_for_timeout(600)
    out["mobile_overflow"] = pg2.evaluate("document.documentElement.scrollWidth - window.innerWidth")
    out["mobile_original_visible"] = pg2.evaluate("!document.getElementById('panel-original').hidden")
    pg2.screenshot(path="qa-shots/menu-original-mobile.png")
    pg2.click(".orig-open >> nth=2"); pg2.wait_for_timeout(700)
    out["mobile_dialog_open"] = pg2.evaluate("document.getElementById('origDialog').open")
    pg2.screenshot(path="qa-shots/menu-original-mobile-dialog.png")
    ctx2.close(); b.close()
    out["pageerrors"] = errs
    print(out)

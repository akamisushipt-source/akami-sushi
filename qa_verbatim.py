from playwright.sync_api import sync_playwright
import sys
base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8124/"
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1280, "height": 800})
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(base + "menu.html", wait_until="networkidle", timeout=60000)
    pg.click("#consentReject"); pg.wait_for_timeout(600)
    def snap():
        return pg.evaluate("""() => ({
            h: document.querySelector('#entradas h2').textContent.trim(),
            name: document.querySelectorAll('.mi h3')[6].textContent.trim(),
            price: document.querySelectorAll('.mi .mi-price')[0].textContent.trim(),
            mango: Array.from(document.querySelectorAll('.mi h3')).some(e => e.textContent.includes('managa')),
            soj: document.body.textContent.includes('molho de alho e soj'),
            gunkanBeforeNigiri: document.getElementById('gunkan').compareDocumentPosition(document.getElementById('nigiri')) & 4 ? 'gunkan-first' : 'check',
            order: Array.from(document.querySelectorAll('.menu-sec h2')).map(e => e.textContent.trim()).join(' | ')
        })""")
    pt = snap()
    pg.click("[data-lang-btn='en']"); pg.wait_for_timeout(500)
    en = snap()
    print("PT:", pt)
    print("EN (must be identical dish content):", en)
    pg.screenshot(path="qa-shots/menu-digital-verbatim.png")
    print("pageerrors:", errs)
    ctx.close(); b.close()

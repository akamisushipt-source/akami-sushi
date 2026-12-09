from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    pg = ctx.new_page()
    pg.goto("http://127.0.0.1:8124/?v=5", wait_until="networkidle", timeout=60000)
    print("b-sub display:", pg.evaluate("getComputedStyle(document.querySelector('.brand .b-sub')).display"))
    print("matches mq:", pg.evaluate("matchMedia('(max-width:1500px) and (min-width:1025px)').matches"))
    print("innerWidth:", pg.evaluate("window.innerWidth"))
    pg.screenshot(path="qa-shots/nav1440.png", clip={"x": 0, "y": 0, "width": 1440, "height": 120})
    ctx.close(); b.close()

"""Playwright QA for https://akamisushi.pt/ (live) — real browser interaction."""
import json, os, re, sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "https://akamisushi.pt/"
SHOTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qa-shots")
os.makedirs(SHOTS, exist_ok=True)
R = {"console_errors": [], "page_errors": [], "failed_requests": [], "http_errors": []}

def wire(page, where):
    page.on("console", lambda m: R["console_errors"].append(f"{where}: {m.type}: {m.text[:200]}") if m.type == "error" else None)
    page.on("pageerror", lambda e: R["page_errors"].append(f"{where}: {str(e)[:200]}"))
    page.on("requestfailed", lambda r: R["failed_requests"].append(f"{where}: {r.url[:140]} ({r.failure})"))
    def on_resp(resp):
        if resp.status >= 400:
            R["http_errors"].append(f"{where}: HTTP {resp.status} {resp.url[:140]}")
    page.on("response", on_resp)

results = {}
with sync_playwright() as p:
    browser = p.chromium.launch()

    # ---------- DESKTOP ----------
    ctx = browser.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page(); wire(page, "desktop")
    page.goto(BASE, wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(1200)
    results["title"] = page.title()
    results["lang"] = page.evaluate("document.documentElement.lang")
    results["h1"] = page.eval_on_selector("h1", "e => e.textContent.trim().replace(/\\s+/g,' ')")
    page.screenshot(path=os.path.join(SHOTS, "desktop-full.png"), full_page=True)
    page.screenshot(path=os.path.join(SHOTS, "desktop-hero.png"))
    # images
    imgs = page.evaluate("""() => Array.from(document.images).map(i => ({
        src: i.currentSrc || i.src, nat: i.naturalWidth, complete: i.complete,
        alt: (i.alt||'').slice(0,60)}))""")
    results["images_total"] = len(imgs)
    results["broken_images"] = [i for i in imgs if i["nat"] == 0]
    results["hero_current_src"] = page.evaluate("document.getElementById('heroImg').currentSrc")
    # links inventory
    links = page.evaluate("""() => Array.from(document.querySelectorAll('a[href]')).map(a => ({
        href: a.getAttribute('href'), text: (a.textContent||'').trim().slice(0,40)}))""")
    results["links_total"] = len(links)
    results["empty_href"] = [l for l in links if not l["href"] or l["href"] == "#"]
    anchors = [l for l in links if l["href"] and l["href"].startswith("#") and len(l["href"]) > 1]
    bad_anchor = []
    for a in anchors:
        exists = page.evaluate(f"!!document.getElementById('{a['href'][1:]}')")
        if not exists: bad_anchor.append(a["href"])
    results["bad_anchors"] = bad_anchor
    # nav clicks (desktop): Menu -> menu.html
    with page.expect_popup(timeout=8000) as pop:
        page.click("a.btn-red.nav-cta")
    fork_page = pop.value
    fork_page.wait_for_load_state(timeout=30000) if False else fork_page.wait_for_timeout(3000)
    results["fork_url"] = fork_page.url
    results["fork_title"] = fork_page.title()
    fork_page.close()
    # order section buttons (href check only, platforms may bot-block)
    results["platform_hrefs"] = page.evaluate("""() => Array.from(document.querySelectorAll('.platform-btn')).map(a=>a.href)""")
    # contact/map/tel/whatsapp
    results["contact_links"] = page.evaluate("""() => Array.from(document.querySelectorAll('a[href^="tel:"],a[href^="mailto:"],a[href*="wa.me"],a[href*="maps"]')).map(a=>a.getAttribute('href'))""")
    # gallery lightbox
    page.evaluate("document.getElementById('gallery').scrollIntoView()")
    page.wait_for_timeout(600)
    page.click(".gal-item >> nth=0")
    page.wait_for_timeout(500)
    results["lightbox_open"] = page.evaluate("document.getElementById('lightbox').classList.contains('open')")
    page.keyboard.press("Escape")
    page.wait_for_timeout(300)
    results["lightbox_closed_esc"] = page.evaluate("!document.getElementById('lightbox').classList.contains('open')")
    results["focus_restored"] = page.evaluate("document.activeElement && document.activeElement.classList.contains('gal-item')")
    # menu page
    page.goto(BASE + "menu.html", wait_until="networkidle", timeout=60000)
    results["menu_items"] = page.evaluate("document.querySelectorAll('.mi').length")
    results["menu_cat_nav"] = page.evaluate("document.querySelectorAll('.menu-cats a').length")
    page.screenshot(path=os.path.join(SHOTS, "menu-desktop-full.png"), full_page=True)
    # lang toggle on menu
    page.click("[data-lang-btn='en']")
    page.wait_for_timeout(400)
    results["menu_lang_en"] = page.evaluate("document.documentElement.lang + ' | ' + document.title")
    ctx.close()

    # ---------- CONSENT: accept persists, GA loads only after ----------
    ctx2 = browser.new_context(viewport={"width": 1280, "height": 800})
    pg = ctx2.new_page(); wire(pg, "consent-accept")
    pg.goto(BASE, wait_until="networkidle", timeout=60000)
    results["consent_visible_fresh"] = pg.evaluate("!document.getElementById('consentBanner').hidden")
    results["ga_before_consent"] = pg.evaluate("!!document.querySelector('script[src*=googletagmanager]')")
    pg.click("#consentAccept"); pg.wait_for_timeout(1500)
    results["ga_after_accept"] = pg.evaluate("!!document.querySelector('script[src*=googletagmanager]')")
    pg.reload(wait_until="networkidle")
    results["banner_hidden_after_accept_reload"] = pg.evaluate("document.getElementById('consentBanner').hidden || !document.getElementById('consentBanner').classList.contains('show')")
    results["ga_after_accept_reload"] = pg.evaluate("!!document.querySelector('script[src*=googletagmanager]')")
    ctx2.close()
    # reject persists, no GA
    ctx3 = browser.new_context(viewport={"width": 1280, "height": 800})
    pg = ctx3.new_page(); wire(pg, "consent-reject")
    pg.goto(BASE, wait_until="networkidle", timeout=60000)
    pg.click("#consentReject"); pg.wait_for_timeout(800)
    pg.reload(wait_until="networkidle")
    results["banner_hidden_after_reject_reload"] = pg.evaluate("document.getElementById('consentBanner').hidden || !document.getElementById('consentBanner').classList.contains('show')")
    results["ga_after_reject_reload"] = pg.evaluate("!!document.querySelector('script[src*=googletagmanager]')")
    # customize reopens via footer button
    pg.click("#cookieSettingsBtn"); pg.wait_for_timeout(400)
    results["consent_reopen_footer"] = pg.evaluate("document.getElementById('consentBanner').classList.contains('show')")
    ctx3.close()

    # ---------- VIEWPORTS + MOBILE ----------
    for name, w, h in [("laptop", 1280, 800), ("tablet", 768, 1024), ("mobile", 390, 844), ("small", 360, 800)]:
        c = browser.new_context(viewport={"width": w, "height": h}, is_mobile=(w < 500), has_touch=(w < 900))
        pg = c.new_page(); wire(pg, name)
        pg.goto(BASE, wait_until="networkidle", timeout=60000)
        pg.wait_for_timeout(800)
        ov = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
        results[f"overflow_{name}"] = ov
        if name == "mobile":
            pg.screenshot(path=os.path.join(SHOTS, "mobile-full.png"), full_page=True)
            pg.screenshot(path=os.path.join(SHOTS, "mobile-hero.png"))
            # dismiss consent like a real user before testing the menu
            if pg.evaluate("!document.getElementById('consentBanner').hidden"):
                pg.click("#consentReject"); pg.wait_for_timeout(700)
            # hamburger
            pg.click("#burger"); pg.wait_for_timeout(700)
            results["mobile_menu_open"] = pg.evaluate("document.getElementById('mobileMenu').classList.contains('open')")
            pg.screenshot(path=os.path.join(SHOTS, "mobile-menu-open.png"))
            pg.click("#mobileMenu a[href='#order']"); pg.wait_for_timeout(1200)
            results["mobile_menu_order_link"] = pg.evaluate("location.hash")
            results["mobile_menu_closed_after_click"] = pg.evaluate("!document.getElementById('mobileMenu').classList.contains('open')")
            # float bar buttons visible?
            results["float_bar_btns"] = pg.evaluate("Array.from(document.querySelectorAll('#floatReserve .btn')).map(b=>b.textContent.trim()+'|'+b.getAttribute('href'))")
            # elementFromPoint on order button center (not covered?)
            results["float_bar_clickable"] = pg.evaluate("""() => { var b=document.querySelector('#floatReserve .btn-order-solid'); if(!b) return 'no-btn'; var r=b.getBoundingClientRect(); var el=document.elementFromPoint(r.left+r.width/2, r.top+r.height/2); return el===b || b.contains(el) ? 'ok' : 'covered:'+el.tagName+'.'+el.className; }""")
        c.close()

    # ---------- PERF (desktop navigation timing) ----------
    ctx4 = browser.new_context(viewport={"width": 1440, "height": 900})
    pg = ctx4.new_page(); wire(pg, "perf")
    pg.goto(BASE, wait_until="networkidle", timeout=60000)
    perf = pg.evaluate("""() => new Promise(res => {
        let lcp = 0, cls = 0;
        try {
          new PerformanceObserver(l => { for (const e of l.getEntries()) lcp = e.startTime; }).observe({type:'largest-contentful-paint', buffered:true});
          new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) cls += e.value; }).observe({type:'layout-shift', buffered:true});
        } catch(e) {}
        setTimeout(() => {
          const nav = performance.getEntriesByType('navigation')[0];
          res({lcp_ms: Math.round(lcp), cls: +cls.toFixed(3),
               domContentLoaded: Math.round(nav.domContentLoadedEventEnd),
               load: Math.round(nav.loadEventEnd)});
        }, 1500);
    })""")
    results["perf"] = perf
    ctx4.close()
    browser.close()

results["console_errors"] = R["console_errors"]
results["page_errors"] = R["page_errors"]
results["failed_requests"] = R["failed_requests"]
results["http_errors"] = R["http_errors"]
print(json.dumps(results, indent=1, ensure_ascii=False))
json.dump(results, open(os.path.join(SHOTS, "report.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("shots:", os.listdir(SHOTS))

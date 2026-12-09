"""Generate menu.html from the restaurant's printed menu (transcribed verbatim).
Prices/dishes come from menu photo pages in the repo. EN descriptions live in i18n.js (MENU_EN)."""
import os

def item(name, price, desc_pt=None, key=None, vegan=False, pcs=None):
    title = name + (f" ({pcs})" if pcs else "")
    tag = '<span class="tag-vegan" data-i18n="vegan_tag">Vegan</span>' if vegan else ""
    desc = ""
    if desc_pt:
        desc = f'<p class="mi-desc" data-i18n-d="{key}" data-pt="{desc_pt}">{desc_pt}</p>'
    return f'''<div class="mi"><div class="mi-main"><h3>{title} {tag}</h3>{desc}</div><span class="mi-price" data-price="{price.replace(".", ",")}">{price.replace(".", ",")} €</span></div>'''

def section(cid, title_key, title_pt, jp, items, photo=None, alt=""):
    photo_html = f'<img class="menu-photo" src="{photo}" alt="{alt}" loading="lazy">' if photo else ""
    return f'''
<section class="menu-sec" id="{cid}">
  <div class="wrap">
    <div class="menu-sec-head rv"><h2 data-i18n="{title_key}">{title_pt}</h2><span class="jp" aria-hidden="true">{jp}</span></div>
    {photo_html}
    <div class="menu-items">{items}</div>
  </div>
</section>'''

S = []
# Entradas
S.append(section("entradas", "cat_starters", "Entradas", "前菜", "".join([
    item("Miso Soup", "2.99", "Sopa japonesa tradicional com algas, tofu e cebolinha.", "d_miso", vegan=True),
    item("Wakami Salada", "4.99", "Salada fresca de algas com molho leve e ácido.", "d_wakami_salad"),
    item("Carpaccio de Salmão", "6.99", "Fatias finas de salmão fresco, delicadamente temperadas.", "d_carpaccio", pcs="7 un."),
    item("Tataki Atum", "6.99", "Fatias de atum levemente seladas e temperadas.", "d_tataki_tuna", pcs="7 un."),
    item("Tataki Salmão", "6.99", "Fatias de salmão levemente seladas, ricas e macias.", "d_tataki_salmon", pcs="7 un."),
    item("Porco Gyoza", "5.50", "Dumplings suculentos de porco, fritos na perfeição.", "d_gyoza", pcs="5 un."),
    item("Salmon Avocado Salad", "6.50", "Salmão fresco e abacate com molho de maionese picante.", "d_salmon_avocado_salad"),
    item("Kimuchi Salmon", "6.00", "Salmão marinado picante com sabor de kimchi.", "d_kimuchi_salmon"),
    item("Kimuchi Mistu", "6.90", "Mix picante de salmão, atum e peixe branco com sabor de kimchi.", "d_kimuchi_mistu"),
    item("Tuna Ceviche (Atum)", "7.99", "Atum fresco marinado em citrinos e especiarias.", "d_tuna_ceviche"),
    item("Salmão Ceviche", "7.99", "Salmão fresco marinado em citrinos e especiarias.", "d_salmon_ceviche"),
]), photo="images/opt/extra-sashimi-ice.jpg", alt="Sashimi sobre gelo no Akami Sushi"))

# Sashimi
S.append(section("sashimi", "cat_sashimi", "Sashimi (5 un.)", "刺身", "".join([
    item("Sashimi de Salmão", "5.99", "5 peças de sashimi fresco de salmão.", "d_sashimi_salmon"),
    item("Sashimi de Atum", "5.99", "5 peças de sashimi fresco de atum.", "d_sashimi_tuna"),
    item("Sashimi de Peixe Branco", "5.99", "5 peças de sashimi de peixe branco.", "d_sashimi_white"),
    item("Sashimi de Polvo", "5.99", "5 peças de sashimi de polvo.", "d_sashimi_octopus"),
]), photo="images/opt/sashimi.jpg", alt="Sashimi de salmão e atum com pepino"))

# Nigiri
S.append(section("nigiri", "cat_nigiri", "Nigiri (4 un.)", "握り", "".join([
    item("Atum Nigiri", "5.50"),
    item("Salmão Nigiri", "5.50"),
    item("Salmão Flamengo Nigiri", "5.99", "Salmão flamengo com queijo e molho de teriyaki.", "d_nigiri_flamengo"),
    item("Ebi Nigiri (Camarão)", "5.50"),
    item("Polvo Nigiri", "5.50"),
    item("Abacate Nigiri", "4.50"),
    item("Manga Nigiri", "4.50"),
]), photo="images/opt/extra-salmon-nigiri.jpg", alt="Nigiri de salmão no Akami Sushi"))

# Gunkan
S.append(section("gunkan", "cat_gunkan", "Gunkan e Rolos (3 un.)", "軍艦", "".join([
    item("Salmão Gunkan", "3.99"),
    item("Atum Gunkan", "3.99"),
    item("Wakami Gunkan", "3.50", vegan=True),
    item("Rolos Pepino Gunkan", "3.50", vegan=True),
    item("Rolos Salmon Gunkan", "4.50", "Arroz enrolado com salmão, maionese picante, sementes de sésamo, cebolinho.", "d_gunkan_rolos_salmon"),
    item("Rolos Tuna Gunkan", "4.50", "Arroz enrolado com atum, maionese picante, sementes de sésamo, cebolinho.", "d_gunkan_rolos_tuna"),
]), photo="images/opt/extra-tuna-tobiko.jpg", alt="Uramaki de atum e abacate com tobiko"))

# Maki
S.append(section("maki", "cat_maki", "Maki — Hosso Maki (8 un.)", "細巻き", "".join([
    item("Maki de Salmão", "5.50"),
    item("Maki de Atum", "5.50"),
    item("Akami Spicy Tuna Maki", "5.99"),
    item("Maki de Manga", "4.90"),
    item("Maki de Salmão e Abacate", "5.90"),
    item("Maki de Pepino", "4.90"),
    item("Maki de Abacate", "4.90"),
]), photo="images/opt/maki.jpg", alt="Rolos maki com tobiko no Akami Sushi"))

# Temaki
S.append(section("temaki", "cat_temaki", "Temaki — Rolos à Mão (2 un.)", "手巻き", "".join([
    item("Temaki Salmão", "5.99", "Com salmão, sésamo e maionese.", "d_temaki_salmon"),
    item("Temaki Atum", "5.99", "Com atum, sésamo e maionese.", "d_temaki_tuna"),
    item("Temaki Ebi", "5.99", "Com camarão, sésamo e maionese.", "d_temaki_ebi"),
    item("Temaki Salmão Queijo", "6.50", "Com salmão com queijo e sésamo.", "d_temaki_salmon_cheese"),
    item("Temaki Spicy Tuna", "6.50", "Com atum picante com sésamo.", "d_temaki_spicy_tuna"),
    item("Temaki Vegetal", "5.50", "Com abacate, manga, pepino, alface.", "d_temaki_veg"),
])))

# Tempuraki
S.append(section("tempura", "cat_tempura", "Tempuraki", "天ぷら", "".join([
    item("Prawn Tempura (Camarão)", "5.90", "5 peças.", "d_tempura_prawn"),
    item("Vegetable Tempura", "5.50", "6 peças.", "d_tempura_veg"),
    item("Prawn Panko", "5.90", "5 peças.", "d_panko_prawn"),
    item("Vegetable Spring Rolls", "5.90", "5 peças.", "d_spring_veg"),
    item("Prawn Spring Rolls (Camarão)", "5.90", "5 peças.", "d_spring_prawn"),
    item("Chicken Panko (Frango Panado)", "6.00", "Frango panado.", "d_panko_chicken"),
])))

# Hot Rolls + Futo
S.append(section("hotrolls", "cat_hotrolls", "Hot Rolls de Sushi (8 un. fritos)", "ホットロール", "".join([
    item("Golden California Frito", "7.90", "Com salmão, queijo, flocos de tempura, molho de maionese picante.", "d_golden_california"),
    item("Maki Queijo Frito", "7.50", "Com queijo e molho teriyaki.", "d_maki_queijo"),
    item("California Frito", "6.50", "Com molho de teriyaki.", "d_california_frito"),
    item("Maki Salmon Frito", "5.90", "Com molho de teriyaki.", "d_maki_salmon_frito"),
])))
S.append(section("futo", "cat_futo", "Futo Maki", "太巻き", "".join([
    item("Salmon Futo Maki", "8.50", "Com salmão, abacate, pepino, manga e queijo creme.", "d_salmon_futo"),
    item("Tuna Futo Maki", "8.50", "Com atum, palitos de caranguejo, pepino, abacate, maionese.", "d_tuna_futo"),
    item("Akami Special Futo Maki", "8.90", "Com salmão, atum, pepino, manga, alface, tobiko vermelho, maionese picante, cebolinho.", "d_akami_futo"),
]), photo="images/opt/extra-salmon-uramaki.jpg", alt="Uramaki de salmão e abacate"))

# Poke
S.append(section("poke", "cat_poke", "Poke Bowl", "ポキ", "".join([
    item("Salmon Poke", "10.90", "Com arroz de sushi, salmão, abacate, manga, salmão Phila, molho de maionese picante, sementes de sésamo, cebolinho.", "d_poke_salmon"),
    item("Tuna Poke", "10.90", "Com arroz de sushi, atum, abacate, edamame, cebola, kimuchi, tobiko vermelho, togarashi.", "d_poke_tuna"),
    item("Poke Vegetables", "10.50", "Com arroz de sushi, abacate, manga, tofu frito, edamame, wakami, molho de pimenta doce, sementes de sésamo, cebolinho.", "d_poke_veg"),
    item("Crispy Prawn Poke", "11.50", "Com arroz de sushi, camarão, cebola vermelha, edamame, camarão panko, maçã, maionese picante.", "d_poke_crispy_prawn"),
    item("Crispy Chicken Poke", "11.50", "Com arroz de sushi, frango panko, maçã verde, edamame, abacate, maionese picante.", "d_poke_crispy_chicken"),
]), photo="images/opt/poke.jpg", alt="Poke bowl de salmão com manga e abacate"))

# Combos
S.append(section("combinados", "cat_combo", "Combinados — Mix Platter", "寿司盛り合わせ", "".join([
    item("Combinado 1", "15.50", "Sushi (6 un.) · Nigiri (4 un.) · Gunkan (2 un.) · Sashimi de Salmão (4 un.) · Maki (4 un.).", "d_combo1", pcs="20PCS"),
    item("Combinado 2", "23.50", "Sushi (8 un.), Nigiri (6 un.), Gunkan (2 un.), Sashimi de Salmão (4 un.), Sashimi de Atum (4 un.), Maki (4 un.), Hot Maki (4 un.).", "d_combo2", pcs="32PCS"),
    item("Combinado 3", "34.50", "Sushi (12 un.), Nigiri (6 un.), Gunkan (4 un.), Sashimi de Salmão (5 un.), Sashimi de Atum (5 un.), Maki (8 un.), Hot Maki (4 un.), Hot Roll (4 un.).", "d_combo3", pcs="48PCS"),
    item("Combinado Braseado", "18.00", "Sushi (12 un.), Nigiri (4 un.), Sashimi (5 un.), Hot Maki (4 un.).", "d_combo_braseado", pcs="25PCS"),
    item("Hot Lovers", "18.00", "Hot Roll (4 un.), Hot Maki (4 un.), Gambas Panadas (4 un.), Gyoza (4 un.), Camarão Panado (4 un.), Prawns Tempura (4 un.).", "d_hot_lovers", pcs="24PCS"),
    item("Sashimi Lovers", "21.90", "Salmão (5 un.), Atum (5 un.), Peixe Branco (5 un.), Polvo (5 un.).", "d_sashimi_lovers", pcs="20PCS"),
]), photo="images/opt/rolls-yaki.jpg", alt="Travessa variada de sushi do Akami"))

# Hot dishes + sides
S.append(section("quentes", "cat_hot", "Pratos Quentes", "温かい料理", "".join([
    item("Chicken Teppanyaki", "9.90", "Com pernas de frango, cebola branca, pimento vermelho, pimento verde, cenoura, cebolinho, sementes de sésamo, molho de alho e soja.", "d_teppanyaki_chicken"),
    item("Prawn Teppanyaki", "9.90", "Com camarão, cebola branca, pimento vermelho, pimento verde, cenoura, cebolinho, sementes de sésamo, molho de alho e soja.", "d_teppanyaki_prawn"),
    item("Chicken Fried Rice", "10.50", "Arroz frito com frango, molho de alho e soja.", "d_fried_rice_chicken"),
    item("Prawn Fried Rice", "11.50", "Arroz frito com camarão, molho de alho e soja.", "d_fried_rice_prawn"),
    item("Vegetarian Fried Rice", "9.90", "Arroz frito com legumes, molho de alho e soja.", "d_fried_rice_veg"),
    item("Chicken Noodle (Massa de Frango)", "10.50"),
    item("Prawn Noodle (Massa de Camarão)", "11.50"),
    item("Vegetarian Noodle (Massa de Legumes)", "9.90"),
])))
S.append(section("acompanhamentos", "cat_sides", "Acompanhamentos", "サイド", "".join([
    item("Arroz Jasmim Simples", "3.00"),
    item("Batatas Fritas", "3.00"),
])))

CATS = [("entradas", "cat_starters", "Entradas"), ("sashimi", "cat_sashimi", "Sashimi"),
        ("nigiri", "cat_nigiri", "Nigiri"), ("gunkan", "cat_gunkan", "Gunkan"),
        ("maki", "cat_maki", "Maki"), ("temaki", "cat_temaki", "Temaki"),
        ("tempura", "cat_tempura", "Tempuraki"), ("hotrolls", "cat_hotrolls", "Hot Rolls"),
        ("poke", "cat_poke", "Poke"), ("combinados", "cat_combo", "Combinados"),
        ("quentes", "cat_hot", "Pratos Quentes")]
cats_nav = "".join(f'<a href="#{cid}" data-i18n="{k}">{label}</a>' for cid, k, label in CATS)

html = f"""<!DOCTYPE html>
<html lang="pt-PT">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Menu — Akami Sushi Lisboa</title>
<meta name="description" content="Menu completo do Akami Sushi, Lisboa: entradas, sashimi, nigiri, maki, temaki, hot rolls, poke bowls, combinados e pratos quentes, com preços. Aberto todos os dias, almoço 12:00–15:30 e jantar 19:00–22:30.">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://akamisushi.pt/menu.html">
<link rel="alternate" hreflang="pt-PT" href="https://akamisushi.pt/menu.html?lang=pt">
<link rel="alternate" hreflang="en" href="https://akamisushi.pt/menu.html?lang=en">
<link rel="alternate" hreflang="x-default" href="https://akamisushi.pt/menu.html">
<meta property="og:type" content="website">
<meta property="og:title" content="Menu — Akami Sushi Lisboa">
<meta property="og:description" content="Sashimi, nigiri, maki, hot rolls, poke e combinados — menu completo com preços. Aberto todos os dias.">
<meta property="og:url" content="https://akamisushi.pt/menu.html">
<meta property="og:image" content="https://akamisushi.pt/images/opt/hero-platter.jpg">
<meta name="theme-color" content="#0B0B0B">
<link rel="icon" href="images/opt/logo-small.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Manrope:wght@400;500;600;700;800&family=Noto+Serif+JP:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<link rel="stylesheet" href="style.css">
</head>
<body data-page="menu">
<a class="skip-link" href="#entradas" data-i18n="skip">Saltar para o conteúdo</a>
<nav class="nav scrolled" id="nav" aria-label="Navegação principal" data-i18n-aria="navlabel">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Akami Sushi — início">
      <img src="images/opt/logo-small.png" alt="Logótipo Akami Sushi" width="46" height="46">
      <span><span class="b-name">AKAMI</span><span class="b-sub" style="display:block">Sushi · Lisboa</span></span>
    </a>
    <ul class="nav-links">
      <li><a class="nl" href="index.html" data-i18n="nav_home">Início</a></li>
      <li><a class="nl" href="index.html#story" data-i18n="nav_story">A Nossa História</a></li>
      <li><a class="nl" href="index.html#gallery" data-i18n="nav_gallery">Galeria</a></li>
      <li><a class="nl" href="index.html#contact" data-i18n="nav_contact">Contacto</a></li>
      <li class="lang-switch" role="group" aria-label="Idioma / Language">
        <button type="button" data-lang-btn="pt" aria-pressed="true">PT</button><span aria-hidden="true">/</span><button type="button" data-lang-btn="en" aria-pressed="false">EN</button>
      </li>
      <li><a class="btn btn-red nav-cta" href="https://widget.thefork.com/b635310c-1853-4ec0-8f29-42aa95732856" target="_blank" rel="noopener noreferrer" data-i18n="book_table">Reservar Mesa</a></li>
    </ul>
    <button class="burger" id="burger" aria-label="Abrir menu" aria-expanded="false" aria-controls="mobileMenu"><span></span><span></span><span></span></button>
  </div>
</nav>
<div class="mobile-menu" id="mobileMenu" aria-hidden="true">
  <a href="index.html" data-i18n="nav_home">Início</a>
  <a href="#entradas" data-i18n="nav_menu">Menu</a>
  <a href="index.html#story" data-i18n="nav_story">A Nossa História</a>
  <a href="index.html#gallery" data-i18n="nav_gallery">Galeria</a>
  <a href="index.html#contact" data-i18n="nav_contact">Contacto</a>
  <div class="lang-switch mm-lang" role="group" aria-label="Idioma / Language">
    <button type="button" data-lang-btn="pt" aria-pressed="true">PT</button><span aria-hidden="true">/</span><button type="button" data-lang-btn="en" aria-pressed="false">EN</button>
  </div>
  <a class="btn btn-red mm-cta" href="https://widget.thefork.com/b635310c-1853-4ec0-8f29-42aa95732856" target="_blank" rel="noopener noreferrer" data-i18n="book_table">Reservar Mesa</a>
  <p class="mm-hours" data-i18n="everyday_hours">Todos os dias · 12:00–15:30 · 19:00–22:30</p>
</div>

<header class="menu-hero">
  <div class="wrap">
    <p class="eyebrow"><span data-i18n="m_eyebrow">Menu</span> · 赤味寿司</p>
    <h1><span data-i18n="m_heading1">O Nosso</span> <em data-i18n="m_heading2">Menu</em></h1>
    <p class="lead" style="color:rgba(245,240,231,.75);max-width:620px;margin-top:18px" data-i18n="m_lead">Sushi fresco, sashimi, rolos de autor, pratos quentes e poke — preparados à mão, todos os dias.</p>
    <div style="display:flex;gap:16px;flex-wrap:wrap;margin-top:34px">
      <a class="btn btn-red" href="https://widget.thefork.com/b635310c-1853-4ec0-8f29-42aa95732856" target="_blank" rel="noopener noreferrer" data-i18n="reserve_table">Reserve a Sua Mesa</a>
      <a class="btn btn-ghost" href="index.html" data-i18n="m_back_home">Voltar ao início</a>
    </div>
  </div>
</header>

<nav class="menu-cats" aria-label="Categorias do menu"><div class="wrap">{cats_nav}</div></nav>

<main class="on-light">
{''.join(S)}
<section class="menu-sec" style="padding-top:0">
  <div class="wrap">
    <div class="menu-note"><i class="fas fa-circle-info" aria-hidden="true"></i><p data-i18n="m_note_allergen">Informações sobre alergénios: disponível na nossa equipa em sala. Informe-nos de qualquer alergia ou intolerância.</p></div>
    <div style="display:flex;gap:16px;flex-wrap:wrap;margin-top:36px">
      <a class="btn btn-red" href="https://widget.thefork.com/b635310c-1853-4ec0-8f29-42aa95732856" target="_blank" rel="noopener noreferrer" data-i18n="reserve_table">Reserve a Sua Mesa</a>
      <a class="btn btn-line" href="index.html#takeaway" data-i18n="order_takeaway">Pedir Takeaway</a>
    </div>
    <p style="margin-top:26px;color:var(--ink-soft)"><span data-i18n="everyday2">Aberto todos os dias</span> · <b>Lunch</b> 12:00 — 15:30 · <b>Dinner</b> 19:00 — 22:30 · <a href="tel:+351217160316" style="color:var(--red);font-weight:700">+351 217 160 316</a></p>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <div class="foot-bottom" style="border-top:0">
      <span>© <span id="year">2026</span> Akami Sushi Lisboa. <span data-i18n="rights">Todos os direitos reservados.</span></span>
      <span><a href="index.html" data-i18n="nav_home">Início</a> · <a href="privacidade.html" data-i18n="privacy_policy">Política de Privacidade</a> · <a href="cookies.html" data-i18n="cookie_policy">Política de Cookies</a></span>
      <span data-i18n="foot_hours_line">Aberto todos os dias · 12:00–15:30 e 19:00–22:30</span>
    </div>
  </div>
</footer>

<div class="consent" id="consentBanner" role="dialog" aria-modal="false" aria-labelledby="consentTitle" aria-hidden="true">
  <div class="consent-box">
    <h2 id="consentTitle" data-i18n="consent_title">Valorizamos a sua privacidade</h2>
    <p data-i18n="consent_text">Utilizamos cookies estritamente necessários para o funcionamento do site e, com o seu consentimento, cookies de análise e publicidade para melhorar a sua experiência e medir o nosso desempenho. Pode aceitar tudo, rejeitar os cookies não essenciais, ou personalizar as suas preferências.</p>
    <div class="consent-prefs" id="consentPrefs" hidden>
      <label><input type="checkbox" checked disabled> <span data-i18n="consent_essential">Essenciais (sempre ativos)</span></label>
      <label><input type="checkbox" id="consentAnalytics"> <span data-i18n="consent_analytics">Análise</span></label>
      <label><input type="checkbox" id="consentAds"> <span data-i18n="consent_ads">Publicidade</span></label>
    </div>
    <div class="consent-actions">
      <button type="button" class="btn btn-red" id="consentAccept" data-i18n="consent_accept">Aceitar tudo</button>
      <button type="button" class="btn btn-ghost" id="consentReject" data-i18n="consent_reject">Rejeitar não essenciais</button>
      <button type="button" class="btn btn-link" id="consentCustomize" data-i18n="consent_customize">Personalizar</button>
      <button type="button" class="btn btn-red" id="consentSave" hidden data-i18n="consent_save">Guardar preferências</button>
    </div>
    <p class="consent-links"><a href="cookies.html" data-i18n="cookie_policy2">Política de Cookies</a> · <a href="privacidade.html" data-i18n="privacy_policy2">Política de Privacidade</a></p>
  </div>
</div>

<script src="consent.js"></script>
<script src="i18n.js"></script>
<script src="script.js" defer></script>
</body>
</html>
"""

open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "menu.html"), "w", encoding="utf-8").write(html)
print("menu.html written", len(html) // 1024, "KB")

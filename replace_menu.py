"""Replace digital-menu content with VERBATIM transcription of the printed menu.
Source: images/opt/menu-p1..p5 (original printed pages). No translation/correction."""
import re, html as H

def item(name, price, descs):
    d = "".join(f'<p class="mi-desc">{H.escape(x)}</p>' for x in descs)
    return (f'<div class="mi"><div class="mi-main"><h3>{H.escape(name)}</h3>{d}</div>'
            f'<span class="mi-price">{H.escape(price)}</span></div>')

DATA = {
"entradas": ("ENTRADAS (STARTERS)", [
    item("MISO SOUP ( VEGAN)", "2.99 €", ["EN: Traditional Japanese soup with seaweed, tofu, and green onions.", "PT: Sopa japonesa tradicional com algas, tofu e cebolinha."]),
    item("WAKAMI SALADA", "4.99 €", ["EN: Fresh seaweed salad with a light, tangy dressing.", "PT: Salada fresca de algas com molho leve e ácido."]),
    item("CARPACCIO DE SALMAO (7 PCS)", "6.99 €", ["EN: Thinly sliced fresh salmon, delicately seasoned.", "PT: Fatias finas de salmão fresco, delicadamente temperadas."]),
    item("TATAKI ATUM (7 PCS)", "6.99 €", ["EN: Lightly seared tuna slices with a touch of seasoning.", "PT: Fatias de atum levemente seladas e temperadas."]),
    item("TATAKI SALMAO (7 PCS)", "6.99 €", ["EN: Lightly seared salmon slices, rich and tender.", "PT: Fatias de salmão levemente seladas, ricas e macias."]),
    item("PORCO GYOZA (5 PCS)", "5.50 €", ["EN: Juicy pork dumplings, pan-fried to perfection.", "PT: Dumplings suculentos de porco, fritos na perfeição."]),
    item("SALMONAVOCADO SALAD", "6.50€", ["EN: Fresh salmon and avocado with spicy mayo sauce.", "PT: Salmão fresco e abacate com molho de maionese picante."]),
    item("KIMUCHI SALMON", "6.00 €", ["EN: Spicy marinated salmon with kimchi flavor.", "PT: Salmão marinado picante com sabor de kimchi."]),
    item("KIMUCHI MISTU", "6.90 €", ["EN: Spicy mix of salmon, tuna, and white fish with kimchi flavor.", "PT: Mix picante de salmão, atum e peixe branco com sabor de kimchi."]),
    item("TUNA CEVICHE (ATUM)", "7.99€", ["EN: Fresh tuna marinated in citrus and spices.", "PT: Atum fresco marinado em citrinos e especiarias."]),
    item("SALMAO CEVICHE", "7.99€", ["EN: Fresh salmon marinated in citrus and spices.", "PT: Salmão fresco marinado em citrinos e especiarias."]),
]),
"sashimi": ("SASHIMI (5 PCS)", [
    item(".Salmon(salmão)", "5.99 €", []),
    item(".Tuna( Atum)", "5.99 €", []),
    item(".white fish(peixe branco)", "5.99€", []),
    item("..octopus (polvo)", "5.99€", []),
]),
"gunkan": ("GUNKAN E ROLOS (3PCS", [
    item("Salmao Gunkan", "3.99€", []),
    item("Tuna Gunkan (Atum )", "3.99€", []),
    item("Wakami Gunkan ( Vegen )", "3.50€", []),
    item("Rolos pepino Gunkan ( Vegen )", "3.50€", []),
    item("Rolos salmon Gunkan", "4.50€", ["Rice Wrapped with salmon , spicy mayonnaise ,sesame seeds ,chives", "arroz enrolado com salmão , maionese picante, sésamo, cebolinho"]),
    item("Rolos tuna Gunkan", "4.50€", ["Rice Wrapped with Tuna , spicy mayonnaise ,sesame seeds ,chives", "arroz enrolado com Atum ,maionese picante,sesamo , cebolinho"]),
]),
"nigiri": ("NIGIRI(4 PCS)", [
    item(".Tuna Nigiri (Atum Nigiri)", "5.50 €", []),
    item(".Salmon Nigiri ( salmão Nigiri)", "5.50 €", []),
    item(".Salmon flamengo Nigiri", "5.99€", ["(salmão flamengo queijo Nigiri molho de teriyaki )"]),
    item(".Ebi Nigiri ( camarão Nigiri)", "5.50€", []),
    item("Octopus Nigiri (polvo Nigiri)", "5.50€", []),
    item("Avocado Nigiri ( abacate Nigiri)", "4.50€", []),
    item("Mango Nigiri ( managa Nigiri)", "4.50€", []),
]),
"maki": ("MAKI ( HOSSO MAKI) 8PCS", [
    item("Salmon maki", "5.50€", []),
    item("Tuna maki", "5.50€", []),
    item("Akami spicy tuna maki", "5.99€", []),
    item("Mango maki", "4.90€", []),
    item("Salmon avocado maki", "5.90€", []),
    item("Cucumber maki ( pepino)", "4.90€", []),
    item("Avocado maki", "4.90€", []),
]),
"temaki": ("TEMAKI( HAND ROLL ) 2PCS", [
    item("Salmon", "5.99€", ["(Com salmão , sésamo e maionese)"]),
    item("Tuna", "5.99€", ["( com atum, sésamo e maionese)"]),
    item("Ebi", "5.99€", ["(Com camarão, sésamo e maionese)"]),
    item("Salmon cheese", "6.50€", ["(Com salmão com queijo e sésamo)"]),
    item("Spicy tuna", "6.50€", ["(Com atum picante com sésamo)"]),
    item("Temaki vegetable", "5.50€", ["(Com abacate, manga, pepino, alface)"]),
]),
"tempura": ("TEMPURAKI", [
    item("Prawn Tempura (camarão) – 5 pieces", "5.90€", []),
    item("Vegetable Tempura – 6 pieces", "5.50€", []),
    item("Prawn Panko – 5 pieces", "5.90€", []),
    item("Vegetable Spring Rolls – 5 pieces", "5.90€", []),
    item("Prawn Spring Rolls (camarão) – 5 pieces", "5.90€", []),
    item("Chicken Panko (frango panado)", "6.00€", []),
]),
"hotrolls": ("SUSHI HOT ROLLS", [
    item("GOLDEN CALIFORNIA FRITO", "7.90€", ["((With salmon,cheese,tempura flakes, spicy mayonnaise sauce )", "(Com salmão, queijo, flocos de tempura, molho de maionese picante)"]),
    item("MAKI QUEIJO FRITO", "7.50€", ["(With cheese and triyaki sauce )", "( com queijo e molho teriyaki)"]),
    item("CALIFORNIA FRITO:", "6.50€", ["(With teriyaki sauce )", "(Com molho de teriyaki)"]),
    item("MAKI SALMON FRITO:", "5.90€", ["(With teriyaki sauce)", "(Com molho de teriyaki )"]),
]),
"futo": ("FUTO MAKI", [
    item("SALMON FUTO MAKI", "8.50€", ["(With salmon,avocado,cucumber,mango,cream cheese)", "(Com salmão, abacate, pepino, manga e queijo creme)"]),
    item("TUNA FUTO MAKI", "8.50€", ["( with tuna,crab sticks cucumber,avocado,mayonnaise)", "(Com atum, palitos de caranguejo, pepino, abacate, maionese)"]),
    item("AKAMI SPECIAL FUTO MAKI", "8.90€", ["(With salmon,tuna,cucumber,mango, lettuce, red tobiko , spicy mayonnaise,chives)", "(Com salmão, atum, pepino, manga, alface, tobiko vermelho, maionese picante, cebolinho )"]),
]),
"poke": ("POKE BOWL", [
    item("SALMON POKE", "10.90€", ["(With sushi rice, salmon ,avocado ,mango , salmon Phil's, spicy mayonnaise sauce,sesame , chives)", "(Com arroz de sushi,salmão, abacate, manga, salmão phila, molho de maionese picante,"]),
    item("TUNA POKE", "10.90€", ["(With sushi rice,tuna,avocado,edamame,onion, kimuchi,red tobiko,tongarashi)", "(Com arroz de sushi, atum, abacate, edamame, cebola, kimchi, tobiko vermelho, togarashi)"]),
    item("POKE VEGETABLES:", "10.50€", ["(With sushi rice,avocado,mango,fry tofu,edamame,wakami, sweet chili sauce,sesame,chives)", "(Com arroz de sushi, abacate, manga, tofu frito, edamame, wakami, molho de pimenta doce, sementes de sésamo, cebolinho)"]),
    item("CRISPY PRAWN POKE", "11.50€", ["( with sushi rice ,ebi, red onion ,edamame ,panko prawn,apple, spicy mayonnaise)", "(Com arroz de sushi, camarão, camarão panko, cebola, edamame, maçã e maionese picante)"]),
    item(".CRISPY CHICKEN POKE", "11.50€", ["(With sushi rice,panko chicken,green apple ,edamame,avocado,spicy mayonnaise)", "(Com arroz de sushi, frango panko, maçã verde, edamame, abacate, maionese picante)"]),
]),
"combinados": ("MIX PLATTER SUSHI COMBO", [
    item("COMBINADO 1 ... 20PCS", "15.50€", ["Sushi (6 pcs) · Nigiri (4 pcs) · Gunkan (2 pcs) · Salmon Sashimi (4 pcs) · Maki (4 pcs,)"]),
    item("COMBINADO 2 ... 32PCS", "23.50€", ["Sushi (8 pcs), Nigiri (6 pcs), Gunkan (2 pcs), Salmon Sashimi (4 pcs), Tuna Sashimi (4 pcs), Maki (4 pcs), Hot Maki (4 pcs)"]),
    item("COMBINADO 3 ... 48PCS", "34.50€", ["Sushi (12 pcs), Nigiri (6 pcs), Gunkan (4 pcs), Salmon Sashimi (5 pcs), Tuna Sashimi (5 pcs), Maki (8 pcs), Hot Maki (4 pcs), Hot Roll (4 pcs)"]),
    item("COMBINADO BRASEADO ... 25PCS", "18.00€", ["Sushi (12 pcs), Nigiri (4 pcs), Sashimi (5 pcs), Hot Maki (4 pcs)"]),
    item("HOT LOVERS... 24PCS", "18.00€", ["Hot Roll (4 pcs), Hot Maki (4 pcs), Gambas Panadas (4 pcs), Gyoza (4 pcs), Camarão Panadas (4 pcs), Prawns Tempura (4 pcs)"]),
    item("SASHIMI LOVERS... 20PCS", "21.90€", ["Salmon (5 pcs), Tuna (5 pcs), White Fish (5 pcs), Octopus (5 pcs)"]),
]),
"quentes": ("PRATOS QUENTE (HOT DISHES)", [
    item("CHICKEN TEPPANYAKI", "9.90€", ["with chicken thighs , white onion, red capsicum, green capsicum, carrot spring onions sesame seeds soy garlic sauce", "com pernas de frango, cebola branca, pimento vermelho, pimento verde, cenoura, cebolinho, sementes de sésamo, molho de alho e soj"]),
    item("PRAWN TEPPANYAKI", "9.90€", ["with prawn , white onion, red capsicum, green capsicum, carrot spring onions sesame seeds soy garlic sauce", "com camarão, cebola branca, pimento vermelho, pimento verde, cenoura, cebolinho, sementes de sésamo, molho de alho e soja"]),
    item("CHICKEN FRIED RICE", "10.50€", ["(Arroz Frito com Frango molho de alho e soja)"]),
    item("PRAWN FRIED RICE :", "11.50€", ["(Arroz Frito com camarão molho de alho e soja)"]),
    item("VEGETARIAN FRIED RICE", "9.90€", ["(Arroz Frito com legumes molho de alho e soja)"]),
    item("CHICKEN NOODLE (MASSA DE FRANGO)", "10.50€", []),
    item("PRAWN NOODLE ( MASSA DE CAMARAO )", "11.50€", []),
    item("VEGETARIAN NOODLE ( MASSA DE LEGUMES)", "9.90€", []),
]),
"acompanhamentos": ("ACOMPANHAMENTO (SIDE DISH)", [
    item(".PLAIN JASHMIN RICE (ARROZ JASMIM SIMPLES)", "3€", []),
    item(".FRENCH FRIED (BATATAS FRITAS)", "3€", []),
]),
}

html = open("menu.html", encoding="utf-8").read()

# 1) Replace each section's heading + items
for sid, (title, items) in DATA.items():
    # heading: <h2 ...>old</h2> within section id=sid
    pat_h = re.compile(r'(<section class="menu-sec" id="' + sid + r'">.*?<h2[^>]*>)(.*?)(</h2>)', re.S)
    html, n1 = pat_h.subn(lambda m: m.group(1) + H.escape(title) + m.group(3), html, count=1)
    # items: <div class="menu-items">...</div> within section (first occurrence after sid)
    pat_i = re.compile(r'(<section class="menu-sec" id="' + sid + r'">.*?<div class="menu-items">)(.*?)(</div>\s*</div>\s*</section>)', re.S)
    html, n2 = pat_i.subn(lambda m: m.group(1) + "".join(items) + m.group(3), html, count=1)
    print(sid, "heading:", n1, "items:", n2)

# 2) Reorder: move gunkan section before nigiri section (printed order)
def extract(sid, s):
    m = re.search(r'<section class="menu-sec" id="' + sid + r'">.*?</section>', s, re.S)
    return m.group(0), m.span()
gun, (gs, ge) = extract("gunkan", html)
nig, (ns, ne) = extract("nigiri", html)
html = html[:gs] + html[ge:]
ns2 = html.index('<section class="menu-sec" id="nigiri"')
html = html[:ns2] + gun + "\n" + html[ns2:]
print("reordered gunkan before nigiri")

# 3) Category chips: printed labels, printed order
chips = [("entradas", "ENTRADAS"), ("sashimi", "SASHIMI"), ("gunkan", "GUNKAN E ROLOS"),
         ("nigiri", "NIGIRI"), ("maki", "MAKI"), ("temaki", "TEMAKI"), ("tempura", "TEMPURAKI"),
         ("hotrolls", "HOT ROLLS"), ("poke", "POKE BOWL"), ("combinados", "COMBINADOS"),
         ("quentes", "PRATOS QUENTES")]
chips_html = "".join(f'<a href="#{c}">{lab}</a>' for c, lab in chips)
html, n = re.subn(r'<nav class="menu-cats".*?<div class="wrap">(.*?)</div></nav>',
                  lambda m: m.group(0).split('<div class="wrap">')[0] + '<div class="wrap">' + chips_html + '</div></nav>',
                  html, count=1, flags=re.S)
print("chips replaced:", n)

open("menu.html", "w", encoding="utf-8").write(html)
print("menu.html rewritten", len(html)//1024, "KB")

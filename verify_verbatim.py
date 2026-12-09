import re
h = open("menu.html", encoding="utf-8").read()
print("items:", h.count('<div class="mi">'))
print("leftover data-price:", h.count("data-price"))
print("leftover data-i18n-d:", h.count("data-i18n-d"))
print("sections:", re.findall(r'<section class="menu-sec" id="([^"]+)"', h))
for probe in ["SALMONAVOCADO SALAD", "managa Nigiri", "triyaki", "molho de alho e soj", ".PLAIN JASHMIN RICE",
              "PRATOS QUENTE (HOT DISHES)", "GUNKAN E ROLOS (3PCS", "(salmão flamengo queijo Nigiri molho de teriyaki )",
              "10.90€", "3€", "..octopus (polvo)", "COMBINADO 1 ... 20PCS", "Sushi (6 pcs) · Nigiri"]:
    print(repr(probe), "->", h.count(probe))
print("tabs intact:", 'id="panel-original"' in h, "| dialog:", 'id="origDialog"' in h)

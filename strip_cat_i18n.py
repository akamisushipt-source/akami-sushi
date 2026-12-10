import re
h = open("menu.html", encoding="utf-8").read()
h, n = re.subn(r'<h2 data-i18n="cat_[^"]+">', "<h2>", h)
open("menu.html", "w", encoding="utf-8").write(h)
print("stripped:", n, "| remaining cat_ attrs:", h.count('data-i18n="cat_'))

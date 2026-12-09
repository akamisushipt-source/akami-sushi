"""High-resolution derivatives of the original printed menu pages.
Order = logical menu order (Entradas first, as printed). Originals untouched."""
from PIL import Image
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "images", "opt")
pages = [
    ("images/WhatsApp Image 2025-07-07 at 15.48.28_f3a285f7.jpg", "menu-p1-entradas.jpg"),   # Entradas/Starters
    ("images/WhatsApp Image 2025-07-07 at 15.48.28_c1fff619.jpg", "menu-p2-sashimi.jpg"),    # Sashimi/Nigiri/Maki/Temaki/Tempura
    ("images/WhatsApp Image 2025-07-07 at 15.48.29_ca1c567c.jpg", "menu-p3-hotrolls.jpg"),   # Hot Rolls + Futo Maki
    ("images/WhatsApp Image 2025-07-07 at 15.48.29_6daa514b.jpg", "menu-p4-poke.jpg"),       # Poke + Combos
    ("images/WhatsApp Image 2025-07-07 at 15.48.29_88c6e5e6.jpg", "menu-p5-quentes.jpg"),    # Pratos Quentes
]
# NOTE: filenames above must match the actual mapped sources; verify by size/content below.
for src, name in pages:
    p = os.path.join(ROOT, src)
    if not os.path.exists(p):
        print("MISSING", src); continue
    im = Image.open(p).convert("RGB")
    print(name, "source", im.size, os.path.getsize(p) // 1024, "KB")
    if im.width > 1600:
        im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    dest = os.path.join(OUT, name)
    im.save(dest, "JPEG", quality=88, optimize=True, progressive=True)
    print(" ->", dest.split("opt")[-1], im.size, os.path.getsize(dest) // 1024, "KB")
print("DONE")

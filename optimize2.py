"""Extra food photos -> opt/ + WebP versions of key images."""
from PIL import Image
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "images", "opt")
os.makedirs(OUT, exist_ok=True)

EXTRAS = [
    ("images/WhatsApp Image 2025-07-07 at 15.48.28_0a235a1e.jpg", "extra-salmon-uramaki.jpg"),
    ("images/WhatsApp Image 2025-07-07 at 15.48.28_cb4f4567.jpg", "extra-sashimi-ice.jpg"),
    ("images/WhatsApp Image 2025-07-07 at 15.48.28_f13c37ef.jpg", "extra-salmon-nigiri.jpg"),
    ("images/WhatsApp Image 2025-07-07 at 15.48.29_2fb1d20c.jpg", "extra-tuna-tobiko.jpg"),
]
for src, name in EXTRAS:
    im = Image.open(os.path.join(ROOT, src)).convert("RGB")
    if im.width > 1200:
        im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
    dest = os.path.join(OUT, name)
    im.save(dest, "JPEG", quality=82, optimize=True, progressive=True)
    print(name, im.size, os.path.getsize(dest) // 1024, "KB")

# WebP for hero + signature + menu category images
WEBP = ["hero-platter.jpg", "sashimi.jpg", "maki.jpg", "signature-roll.jpg", "poke.jpg",
        "rolls-yaki.jpg", "interior-wide.jpg", "interior-tall.jpg",
        "extra-salmon-uramaki.jpg", "extra-sashimi-ice.jpg", "extra-salmon-nigiri.jpg", "extra-tuna-tobiko.jpg",
        "gallery-02.jpg", "gallery-03.jpg", "gallery-04.jpg", "gallery-06.jpg"]
for name in WEBP:
    p = os.path.join(OUT, name)
    if not os.path.exists(p):
        print("MISSING", name); continue
    im = Image.open(p).convert("RGB")
    dest = os.path.join(OUT, name[:-4] + ".webp")
    im.save(dest, "WEBP", quality=80, method=6)
    print(name + ".webp", os.path.getsize(dest) // 1024, "KB vs jpg", os.path.getsize(p) // 1024, "KB")
print("DONE")

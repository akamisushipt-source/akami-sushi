"""Create optimized web derivatives of genuine Akami Sushi photos (originals untouched)."""
from PIL import Image
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "images", "opt")
os.makedirs(OUT, exist_ok=True)

# (source relative path, output name, max width, quality)
JOBS = [
    ("images/hero2.jpg", "hero-platter.jpg", 1400, 82),
    ("images/hero3.jpg", "sashimi.jpg", 1400, 82),
    ("images/sushi1.jpg", "interior-wide.jpg", 1600, 82),
    ("images/hero1.jpg", "interior-tall.jpg", 1200, 82),
    ("images/sushi2.jpg", "maki.jpg", 1200, 82),
    ("images/hotdish1.jpg", "poke.jpg", 1200, 82),
    ("8piece.jpg", "signature-roll.jpg", 1400, 82),
    ("images/sushiroll.jpeg", "rolls-yaki.jpg", 1400, 82),
    ("images/complimentary1.jpeg", "starter.jpg", 1000, 82),
]
# Gallery (WhatsApp photos previously published in the old gallery/menu sections)
GALLERY = [
    "images/WhatsApp Image 2025-04-25 at 03.41.25_0249ca50.jpg",
    "images/WhatsApp Image 2025-07-07 at 15.48.28_88649eaf.jpg",
    "images/WhatsApp Image 2025-07-07 at 15.48.28_965306ec.jpg",
    "images/WhatsApp Image 2025-07-07 at 15.48.28_b43c9f59.jpg",
    "images/WhatsApp Image 2025-07-07 at 15.48.28_3881a224.jpg",
    "images/WhatsApp Image 2025-07-07 at 15.48.27_485e5f2a.jpg",
    "images/WhatsApp Image 2025-07-07 at 15.48.29_7079c717.jpg",
    "images/WhatsApp Image 2025-07-07 at 15.48.29_6daa514b.jpg",
    "images/WhatsApp Image 2025-07-07 at 15.48.29_ca1c567c.jpg",
    "images/WhatsApp Image 2025-07-07 at 15.48.28_f3a285f7.jpg",
    "images/WhatsApp Image 2025-07-07 at 15.48.28_c1fff619.jpg",
    "images/WhatsApp Image 2025-07-07 at 15.48.29_88c6e5e6.jpg",
]
for i, src in enumerate(GALLERY, 1):
    JOBS.append((src, f"gallery-{i:02d}.jpg", 1200, 80))

for src, name, maxw, q in JOBS:
    p = os.path.join(ROOT, src)
    im = Image.open(p).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    dest = os.path.join(OUT, name)
    im.save(dest, "JPEG", quality=q, optimize=True, progressive=True)
    print(f"{name}: {im.width}x{im.height} {os.path.getsize(dest)//1024}KB (from {os.path.getsize(p)//1024}KB)")

# Logo: crop black padding? Keep original (used on black bg). Just compress copy.
logo = Image.open(os.path.join(ROOT, "logo.png"))
print(f"logo.png original: {logo.size} {os.path.getsize(os.path.join(ROOT,'logo.png'))//1024}KB (kept as-is)")
print("DONE")

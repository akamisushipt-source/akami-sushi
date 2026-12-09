"""Crop unclear regions of original menu pages for verbatim reading."""
from PIL import Image
import os
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "qa-shots")
os.makedirs(OUT, exist_ok=True)

def crop(src, name, box):
    im = Image.open(os.path.join(ROOT, src))
    w, h = im.size
    region = im.crop((int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h)))
    # enlarge 2x for readability
    region = region.resize((region.width*2, region.height*2), Image.LANCZOS)
    dest = os.path.join(OUT, name)
    region.save(dest, quality=92)
    print(name, region.size)

# P5 top: chicken teppanyaki PT ending
crop("images/opt/menu-p5-quentes.jpg", "crop-teppanyaki.png", (0.02, 0.16, 0.72, 0.30))
# P2 nigiri flamengo + mango lines (right column middle)
crop("images/opt/menu-p2-sashimi.jpg", "crop-nigiri.png", (0.50, 0.28, 0.99, 0.48))
# P1 carpaccio EN line
crop("images/opt/menu-p1-entradas.jpg", "crop-carpaccio.png", (0.02, 0.24, 0.72, 0.32))
# P3 maki queijo EN line
crop("images/opt/menu-p3-hotrolls.jpg", "crop-queijo.png", (0.02, 0.16, 0.72, 0.30))

# Akami Sushi — akamisushi.pt

Premium website for **Akami Sushi, Lisbon** — dark luxury + Japanese minimalism.
Static site (GitHub Pages, custom domain via `CNAME`). No build step: `index.html` + `style.css` + `script.js`.

## Design system
- Colours: deep black `#0B0B0B`, charcoal `#151515`, warm ivory `#F5F0E7`, cream `#EAE2D5`, Japanese red `#B3262D`, champagne gold `#B59A69`
- Type: Cormorant Garamond (serif headlines), Manrope (sans), Noto Serif JP (赤味寿司 accents)
- Sections alternate dark / ivory / cream for editorial rhythm; scroll-reveal, hero parallax, lightbox gallery, live open-status (Europe/Lisbon), all respecting `prefers-reduced-motion`

## Reservations — TheFork
All booking buttons open the official widget in a new tab:
https://widget.thefork.com/b635310c-1853-4ec0-8f29-42aa95732856
(TheFork serves bot protection that blocks third-party iframe embedding, so buttons link out instead of embedding.)

## Opening hours — every day, two services
- **Lunch:** 12:00 – 15:30
- **Dinner:** 19:00 – 22:30
- Monday through Sunday, no closed days. Schema.org `OpeningHoursSpecification` uses two separate intervals per weekday.

## Verified business details (from previous site)
- R. Conselheiro José Silvestre Ribeiro 8A, Lisbon · +351 217 160 316 · WhatsApp wa.me/351920309613
- Instagram `@akamisushilisboa`, Facebook `Akamisushipt`
- Delivery: Bolt Food, Uber Eats, Glovo (links in contact section/footer)

## Images
Genuine restaurant photos from `images/`; optimized derivatives in `images/opt/` (regenerate with `python optimize_images.py`). Originals untouched.

## Local preview
```
python -m http.server 8124 --bind 127.0.0.1
```
Then open http://127.0.0.1:8124/

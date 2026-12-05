# Raabta website

AI-first digital agency site. Plain HTML, CSS and JavaScript, no framework.

## Pages

| Page | File | Purpose |
|------|------|---------|
| Home | `index.html` | First impression + conversions (globe hero) |
| About | `about.html` | Story, mission, vision, values |
| Services | `services.html` | Automate / Grow / Build + managed services |
| Industries | `industries.html` | Recruitment (featured), healthcare, professional services, e-commerce, real estate, SaaS |
| Service pages | `ai-agents-chatbots.html`, `business-automation.html`, `recruitment-automation.html`, `seo-aeo-geo.html`, `digital-marketing.html`, `branding.html`, `web-development.html`, `ecommerce.html` | One page per service (data in `SVC`) |
| Industry pages | `industry-*.html` (6) | One page per industry (data in `IND`) |
| Contact | `contact.html` | Project inquiry form |

`landing.html` is an extra animated slide-style landing page (not linked from the menu).

## Editing content

All page content lives in **`build.py`**. Edit it, then regenerate the pages:

```bash
python3 build.py
```

Placeholders to replace before launch (top of `build.py`): `LINKEDIN`, `INSTAGRAM`. FAQ answers are in the `FAQ` list.

## Other files

- `style.css`: all styles. Brand palette: Deep Black `#09090B`, Soft Charcoal `#141316`, Deep Burgundy `#65001F`, Rich Crimson `#A30B3D` (large text/hover only), accent `#E8456F` (small text, AA contrast), display crimson `#D61E58`, Warm White `#F5F1F0`, Muted Grey `#A6A0A3`
- Fonts: Plus Jakarta Sans (headings), DM Sans (text), Instrument Serif italic (accent phrases)
- `script.js`: menu, tickers, forms, work filters, scroll reveal
- `globe.js`: hero globe. Cities in `C`, travel order in `ROUTE`
- `assets/`: R logo mark, favicon, founder photos. `assets/brand/` has the full logo kit (white/dark lockups, marks, app icon, favicons)
- `vercel.json`: clean URLs on Vercel (`/about` instead of `/about.html`)

## Run locally

```bash
python3 -m http.server 8000
```

Open http://localhost:8000

## Before launch

- Connect the contact form (Formspree or a CRM) and newsletter (Mailchimp)
- Replace placeholder social links
- Add real case studies with verified results only

## Photos

Homepage photos in `assets/photos/` are from Unsplash (free to use under the Unsplash License, no attribution required).

To change the contact email everywhere, edit `EMAIL` at the top of `build.py` and run `python3 build.py`.

# Raabta website

AI-first digital agency site. Plain HTML, CSS and JavaScript, no framework.

## Pages

| Page | File | Purpose |
|------|------|---------|
| Home | `index.html` | First impression + conversions (globe hero) |
| About | `about.html` | Story, mission, vision, values |
| Services | `services.html` | Automate / Grow / Build + managed services |
| Industries | `industries.html` | Recruitment (featured), healthcare, professional services, e-commerce, real estate, SaaS |
| Work | `work.html` | Labelled demos + case study format |
| Pricing | `pricing.html` | Engagement models, custom proposals (no fixed prices) |
| Team | `team.html` | Founders |
| Insights | `insights.html` | Blog categories, first articles, newsletter |
| Contact | `contact.html` | Project inquiry form |

`landing.html` is an extra animated slide-style landing page (not linked from the menu).

## Editing content

All page content lives in **`build.py`**. Edit it, then regenerate the pages:

```bash
python3 build.py
```

Placeholders to replace before launch (top of `build.py`): `LINKEDIN`, `INSTAGRAM`. FAQ answers are in the `FAQ` list.

## Other files

- `style.css`: all styles (palette at the top: black, burgundy `#6D001A`, crimson `#D4213D`, white)
- `script.js`: menu, tickers, forms, work filters, scroll reveal
- `globe.js`: hero globe. Cities in `C`, travel order in `ROUTE`
- `assets/`: logo (wordmark, tagline version, R icon, favicon) and founder photos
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

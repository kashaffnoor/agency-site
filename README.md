# Agency Website

Website for our marketing, branding, e-commerce and AI solutions agency.

Plain HTML, CSS and JavaScript. No build step needed.

## Files

- `index.html`: main website structure
- `style.css`: all styles (palette at the top)
- `script.js`: content (services, pricing, blog) and interactions
- `globe.js`: animated globe in the hero

## Change the agency name and contact details

Open `script.js` and edit the `CONFIG` block at the top:

```js
const CONFIG = {
  brand: 'Raabta',
  email: 'hello@yourdomain.com',
  phone: '+92 300 0000000',
  location: 'Islamabad, Pakistan · Worldwide'
};
```

## Brand palette

| Color    | Hex       | Use                               |
|----------|-----------|-----------------------------------|
| Black    | `#0D0D0D` | Main background                   |
| Burgundy | `#6D001A` | Buttons, strips, highlighted card |
| Crimson  | `#D4213D` | Small accents on dark sections    |
| White    | `#FFFFFF` | Light sections, text              |

## Run locally

Open `index.html` in a browser, or:

```bash
python3 -m http.server 8000
```

Then visit http://localhost:8000

## Deploy (GitHub Pages)

Repo → Settings → Pages → Source: `main` branch, `/ (root)` → Save.

## Still to do

- Replace sample projects, pricing and blog posts with real ones
- Connect the contact form (Formspree or EmailJS) and newsletter (Mailchimp)
- Add logo and real social links

## Pages

- `index.html`: main website. Globe hero (the Raabta dot travels between cities and connects them), then services, work, process, pricing, team, reviews, blog and contact. Uses `style.css`, `script.js` and `globe.js`.
- `landing.html`: animated 5-slide landing page (preloader, network background, custom cursor, demo chat). Self-contained.

### Change the globe cities

Open `globe.js`: cities are in `C` (name, latitude, longitude) and the travel order is `ROUTE`.

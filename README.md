# Agency Website

Website for our marketing, branding, e-commerce and AI solutions agency.

Plain HTML, CSS and JavaScript. No build step needed.

## Files

- `index.html`: page structure
- `style.css`: all styles (palette at the top)
- `script.js`: content (services, pricing, blog) and interactions

## Change the agency name and contact details

Open `script.js` and edit the `CONFIG` block at the top:

```js
const CONFIG = {
  brand: 'Brandname',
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

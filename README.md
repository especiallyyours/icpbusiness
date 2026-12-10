# ICP Business website

The website for **ICP Business** (www.icpbusiness.com). It is a static site — plain HTML, CSS and JavaScript, no server or database — hosted on **Cloudflare Workers** (static assets).

## How it is built

| Folder / file | What it holds |
|---|---|
| `src/page.html` | The page template. Text, sections and layout live here. |
| `src/app.js` | Interactions: menus, service panels, stacked cards, testimonials, contact form. |
| `src/site.css` | Custom styles on top of Tailwind. |
| `src/hero.*`, `src/way_art.py` | The hero orbit animation and the "ways to work" illustrations. |
| `src/404.html` | The "Page not found" page. |
| `data/services.json` | The 9 services: titles, summaries, scope items, platforms, deliverables. |
| `public/` | Files copied as they are: icons, share image, project screenshots and logos. |
| `build.py` | Fills the template from the data. Settings at the top: site address, booking link, Google Form ids, analytics token. |
| `tools/finalize.py` | Produces `dist/`: fingerprinted file names, security headers (`_headers`), caching rules. |
| `tools/icons.js` | Inlines Lucide icons at build time (no icon requests from the browser). |
| `tools/brand_assets.py` | Regenerates favicon, app icons and the social share image (run by hand when the brand changes). |
| `wrangler.jsonc` | Cloudflare settings: serves `dist/`, branded 404 page. |

`dist/` is generated — never edit it by hand.

## Commands

Requires Node.js 18+ and Python 3.

```bash
npm install          # once
npm run build        # build into dist/
npm run dev          # build, then preview on http://localhost:8787 with Cloudflare's real headers
npm run deploy       # build, then deploy to Cloudflare
```

## Common changes

- **Text on the page:** edit `src/page.html`, then `npm run build`.
- **A service or its scope:** edit `data/services.json`.
- **Booking link, Google Form, site address:** the settings at the top of `build.py`.
- **Google Form:** the form's field ids are in `FORM_FIELDS` in `build.py`. If a question is deleted and re-added in Google Forms, its id changes and must be updated there.

## Security and hosting notes

- Security headers (Content Security Policy, HSTS, no framing, etc.) are written to `dist/_headers` by `tools/finalize.py`. Any new outside service the page loads from must be added to the Content Security Policy there.
- The `*.workers.dev` test address sends `X-Robots-Tag: noindex`, so only www.icpbusiness.com is indexed.
- Static asset requests on Cloudflare Workers are free and unlimited. Free plan limits: 20,000 files, 25 MiB per file.

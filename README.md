# Glamour African Hair Braiding — Perry, GA

Fast, mobile-first local SEO website for Glamour African Hair Braiding.

## Included
- Single-page responsive website
- LocalBusiness / BeautySalon JSON-LD structured data
- Perry, GA-focused title and meta description
- Service sections for key braiding keywords
- Click-to-call and booking CTAs
- robots.txt and sitemap.xml
- No build step required

## Editing styles, prices and photos

Pages are generated from `tools/site.json` (styles, prices, descriptions, photos, contact details) by `tools/build.py`:

```bash
python3 tools/build.py   # rewrites index, services, gallery, contact and one page per style
```

Commit the generated HTML with the JSON. Each style links to online booking with `?style=<name>`, which preselects the matching service on the InnovaCare booking page.

## Preview locally
Open `index.html` in a browser, or run:

```bash
python3 -m http.server 8080
```

Then visit http://localhost:8080.

## Before production launch
1. Replace gallery placeholders with original salon/client photos for which the business has permission.
2. Confirm service prices and booking URL.
3. Confirm business hours before adding `openingHoursSpecification` to schema.
4. The site currently lives on GitHub Pages (`https://nosby2007.github.io/glamour-African-hair-braiding/`). When a custom domain is bought, replace that address in the canonical links of `index.html`, `services.html`, `styles.html`, the JSON-LD `url`, `robots.txt` and `sitemap.xml`, and add a `CNAME` file.
5. Submit the sitemap in Google Search Console after deployment.

## Current business facts used
- Glamour African Hair Braiding
- 211 Rusty Plow Ln, Perry, GA 31069
- (478) 960-0406
- Online booking (InnovaCare / InnovaTax business page): https://innovacaresoftware.com/business/glamour-african-hair-braiding/book
  Confirmations, reminders, feedback requests and rebooking emails are sent by that platform.

## Deployment
This static site can deploy on GitHub Pages, Cloudflare Pages, Netlify, Firebase Hosting, or any standard web host.

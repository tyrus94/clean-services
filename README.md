# Cleaning Services Kenya website

A responsive static website built with HTML, CSS and JavaScript.

## Run locally
Open `index.html` in your browser.

## Deploy to Netlify
1. Extract this ZIP.
2. Open Netlify and choose **Add new site** > **Deploy manually**.
3. Drag the extracted `cleaning-services-kenya` folder (or its contents) into the deploy area.
4. Your site will be published.

No build command is required. Publish directory: `.`

## Contact integration
The website uses:
- Phone: `tel:+254740292662`
- WhatsApp: `https://wa.me/254740292662`

The booking form opens WhatsApp with the visitor's enquiry pre-filled. The visitor still needs to press Send in WhatsApp.

## Before going live
- Confirm that +254 740 292662 is the correct business number and that its WhatsApp account is active.
- Replace stock photography if you have your own team and cleaning photos.
- Add verified testimonials, exact service areas, business hours and any pricing details.
- Test phone and WhatsApp links on a mobile device.

## Website image assets

The four main image areas use compressed files in `Assets/`, served from this site:

- Hero image: `/Assets/floor.webp`
- Residential service card: `/Assets/home.webp`
- Commercial service card: `/Assets/work.webp`
- About section: `/Assets/team.webp`
- Social preview: `/Assets/og.jpg`


## Managing the website images

The four main website images are now regular HTML `<img>` elements in `index.html` (hero, residential service, commercial service, and about section). To replace one, update the image URL in that element’s `src` attribute. The image sizing and cropping remain controlled in `styles.css`. The images are not inserted by JavaScript.


## Programmatic SEO town pages

Files: `towns.csv` (towns), `town_profiles.json` (real local details per town), `testimonials.csv` (real client testimonials), `town-template.html`, `generate_pages.py`, `vercel.json`.

Pages are generated at `/cleaning-services/<town>/` (directory at `/cleaning-services/`). `vercel.json` 301-redirects the old `/towns/...` URLs. Delete any old `towns` folder from the project.

### Generate pages
```bash
python generate_pages.py
```

Canonical URLs, Open Graph tags, `sitemap.xml` and `robots.txt` use `https://www.cleaningserviceskenya.co.ke` unless you override `SITE_URL`. The script also writes the service pages at `/fumigation/`, `/fumigation/nairobi/`, `/fumigation/mombasa/`, `/fumigation/nakuru/`, `/fumigation/kisumu/`, `/fumigation/eldoret/`, `/fumigation/thika/`, `/fumigation/ruiru/`, `/fumigation/kitengela/`, `/fumigation/ongata-rongai/`, `/pest-control/`, `/pest-control/nairobi/`, `/pest-control/mombasa/`, `/pest-control/kisumu/`, `/pest-control/nakuru/`, `/pest-control/bed-bug-treatment/`, `/pest-control/cockroach-control/`, `/pest-control/termite-control/`, `/pest-control/rodent-control/`, `/pest-control/restaurants-and-hotels/`, `/pest-control/apartments-and-airbnbs/`, `/commercial-pest-control/`, `/carpet-cleaning/`, `/carpet-cleaning/nairobi/`, `/sofa-cleaning/`, `/sofa-cleaning/nairobi/`, `/parapet-cleaning/`, `/house-cleaning/`, `/house-cleaning/nairobi/`, `/office-cleaning/`, `/office-cleaning/nairobi/` and `/post-construction-cleaning/`, and the guides at `/guides/` (`python guides.py` writes the guides on their own). Fumigation and pest-control quote forms include a Residential vs Commercial contract toggle. The selected type is added to the WhatsApp message.

`python generate_pages.py` or `npm run build` also writes `/llms.txt` and `/llms-full.txt` from `towns.csv`, `town_profiles.json`, `testimonials.csv` and `site_catalog.py`. Those files stay evergreen and do not invent KES tariffs. `robots.txt` allows the named AI-search crawlers. The IndexNow key is the site-root file `2aa2b1395d2819471b263828252b27a6.txt`.

`vercel.json` sets `trailingSlash: true`, so `/fumigation` redirects to `/fumigation/`. Paths with a file extension, including `/sitemap.xml` and `/robots.txt`, are left as they are.

This is a service-area business: cleaning happens at the customer's property, and the only contact details are the phone number and WhatsApp. Do not add a street address, geo coordinates, or opening hours. Do not invent prices or review stars. HTML comments marked `TODO(owner)` are the remaining facts (prices, a logo, and social profiles).

### Making each page different
Each page picks its own intro, headings, meta text, FAQs and "local needs" cards from pools of variants (stable between runs). That reduces duplication, but the real fix is real local detail: fill in `town_profiles.json` per town (`type`: city, commuter, coastal, tourism, border or market; `areas`: neighbourhoods you genuinely serve; `note`: one true sentence about the town). Only fill what your team can verify.

### Testimonials
`testimonials.csv` (columns: name, town, service, rating, date, text; comma- or tab-separated) feeds every page. A town page shows that town's testimonials first, then ones from nearby towns, so all 84 pages have a testimonials section. The homepage shows a selection and `/testimonials/` lists all of them with a "Show more" button. Only publish testimonials from real customers, and do not add star-rating schema markup for your own business reviews.

**SEO quality note:** confirm operational coverage before indexing each page and avoid implying an office or presence that does not exist.

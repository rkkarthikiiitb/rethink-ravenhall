# Rethink Ravenhall

The website of **Rethink Ravenhall**, an independent community campaign for the communities around the Ravenhall landfill: Tarneit, Mt Atkinson, Truganina, Deer Park, Caroline Springs, Deanside, Ravenhall and Burnside. It is not run by, or branded as, any existing organisation, and it is strictly non-partisan: it asks every elected representative, of any party or none, to act. The campaign calls for no further expansion of the Ravenhall landfill (Melbourne Regional Landfill), a suspension of operations, and rehabilitation of the site as a public nature reserve.

The site is plain HTML, CSS and JavaScript, with no build step, no framework and no backend, and it is designed for **GitHub Pages**. Every page works without JavaScript. The small `assets/js/main.js` only adds the mobile menu toggle, share and copy-link buttons, the print button and in-page form submission.

> **Before you publish, work through `CONFIRM-LIST.md`.** It lists every fact still to confirm and every placeholder (styled yellow dashed boxes and `[PLACEHOLDER: …]` labels) that needs real content.

## Independent, non-partisan campaign

* Rethink Ravenhall is an independent community campaign. Do not brand it as any existing organisation, and do not name supporters unless the person running the campaign confirms them.
* **Authorisation line (required before publishing political material in Victoria):** every page footer and the Contact page carry `[PLACEHOLDER: authorised by NAME, ADDRESS ...]`. Replace it with a real person's name and address in every HTML file (`grep -rl "authorised by NAME" .`).
* `represent.html` lists every state district and council around the site from official sources (VEC enrolment data, VEC results, council websites). It names no party positions and no candidates. After the 2026 state election results are declared (writs due by 19 Dec 2026), replace each `[PLACEHOLDER: Member for ...]` with the declared Member's name, link their Parliament of Victoria page, and update the date in the note. Recheck councillor names each time (Melton's were read from a cached copy).
* Political strategy never goes on the site.

## Files

```
index.html            Home: one-line ask and one primary call to action
problem.html          The Problem: footprint, proximity, odour/dust/litter/traffic
vision.html           Our Vision: nature reserve and "what it could look like"
affected.html         Who's Affected: one card per community (incl. Deer Park, Truganina, Caroline Springs)
represent.html        Who represents you: state districts, councils, wards, councillors (non-partisan)
get-involved.html     Sign-up form, share buttons, letter downloads, official process
letter.html           Printable letter template
updates/index.html    Updates list and key-dates timeline
updates/2026-11-27-*.html   Seed update posts
updates/_template.html      Copy this file to write a new update (not linked, noindex)
precedents.html       Sunshine/Kealba, Tullamarine, Newport Lakes, Save Arthurs Seat, Save Our Seat, Hampton Park Hill
faq.html              FAQ
sources.html          Plans & reports, plus every numbered source
contact.html          Contact
privacy.html          Privacy statement
404.html              Not-found page
sitemap.xml, robots.txt, .nojekyll
assets/css/style.css  All styles (palette and accessibility notes at the top)
assets/js/main.js     Optional enhancements
assets/img/           Logo set (see "Logo and palette" below), favicons, apple-touch-icon, og-image.jpg (1200x630), hero-hills.svg and hero-edge.svg (header illustrations), photos/ (web-sized photos)
tools/make_logo.py    Optional: regenerates the logo SVGs/PNGs/favicons/OG image (not needed to run or deploy the site)
assets/docs/          Letter template (.docx and .txt) and Cleanaway's MRL Central fact sheet (Nov 2026)
```

## Deploy on GitHub Pages

1. Create a public repository on GitHub, ideally named **`rethink-ravenhall`**.
2. Push this folder to it:
   ```bash
   git remote add origin https://github.com/rkkarthikiiitb/rethink-ravenhall.git
   git branch -M main
   git push -u origin main
   ```
3. On GitHub, open **Settings > Pages**.
4. Under **Build and deployment**, set **Source** to **Deploy from a branch**. Choose branch **`main`** and folder **`/ (root)`**, then click **Save**.
5. After a minute or two the site will be live at `https://rethinkravenhall.au/`.

### Set your real address (canonical URLs, sitemap, social tags)

Every page includes the placeholder base URL `https://rethinkravenhall.au/` in its `<link rel="canonical">`, Open Graph and Twitter tags, in `sitemap.xml`, `robots.txt`, the share links on `get-involved.html` and the letter template. Find and replace it everywhere:

```bash
grep -rl "USERNAME.github.io/rethink-ravenhall/" . | xargs sed -i 's#https://USERNAME.github.io/rethink-ravenhall/#https://YOURNAME.github.io/rethink-ravenhall/#g'
```

You will also need to:

* Regenerate `assets/docs/letter-template.docx` by hand: open it in Word, update the sources link and save.
* Update `404.html`: it contains `<base href="/rethink-ravenhall/">` so its links work at any depth. Change this if your repository has a different name, or to `<base href="/">` on a custom domain.

**Custom domain (optional, e.g. `rethinkravenhall.org.au`, which is not yet registered):** register the domain, then in **Settings > Pages > Custom domain** enter it. GitHub creates a `CNAME` file. Follow GitHub's DNS instructions, tick **Enforce HTTPS**, and replace the base URL as above with `https://rethinkravenhall.org.au/`.

## Logo and palette

* Colours are the "Pistachio" ramp (hue 112): `--pistachio-50` to `--pistachio-900` at the top of `assets/css/style.css`, with the contrast ratios noted there. Use 900/800/700 for text on light backgrounds, 50/100 for text on 900/800/700 and on 600. Do not use 500 or lighter for body text.
* Logo files in `assets/img/`: `logo-lockup.svg` (mark and wordmark, for light backgrounds), `logo-lockup-light.svg` (for dark backgrounds, used in the header and footer), `logo-mark.svg` and `logo-mark-light.svg` (mark only), matching `.png` files, `favicon.svg`, `favicon.ico`, `favicon-32.png`, `icon-192.png`, `apple-touch-icon.png` and `og-image.jpg`.
* To tweak the logo, edit `tools/make_logo.py` and run `python3 tools/make_logo.py` (needs fontTools, Pillow, Playwright and the Open Sauce Sans fonts).

## Photos

* Photos live in `assets/img/photos/` as `.webp`, one large (1200 or 1600 px wide) and one small (600 or 800 px) version of each, with EXIF/GPS metadata removed. Keep each file under about 250 KB and give it a descriptive name.
* Home uses `ravenhall-view-mt-atkinson-4-*` as the hero. The gallery is the "The view from Mt Atkinson" section on `problem.html`, and one photo is used on `affected.html`.
* Every photo needs real alt text describing what is visible, a caption that does not overclaim, and a credit line. To add one, copy a `<li>` in the gallery in `problem.html`; links with `data-lightbox` open in the simple viewer in `assets/js/main.js`.

## Set up the sign-up form (Formspree)

GitHub Pages can't process forms, so the sign-up form posts to **Formspree** (free tier).

1. Create a free account at <https://formspree.io> using the campaign email address.
2. Create a new form. Formspree gives you an endpoint like `https://formspree.io/f/abcdwxyz`.
3. In `get-involved.html`, replace `YOUR_FORM_ID` in `action="https://formspree.io/f/YOUR_FORM_ID"` with your ID.
4. Submit a test entry and confirm it in the Formspree dashboard. Add the live site's domain under the form's allowed domains.
5. Export sign-ups from Formspree as CSV when needed. Keep them private (see `privacy.html`).

Until the ID is set, the form shows a "not connected yet" message instead of sending.

**Google Forms instead:** create the form, choose **Send > < > (embed)**, and replace the whole `<form …>…</form>` block in `get-involved.html` with the `<iframe>` it gives you. Add `title="Rethink Ravenhall sign-up form"` to the iframe. Then update `privacy.html` to name Google Forms instead of Formspree.

## Edit content

* Each page is a single HTML file. Edit the text inside `<main>…</main>`.
* The header navigation and footer are repeated in every page. If you change them, change them in **all** `.html` files. A find-and-replace across files works well.
* **Citations:** facts link to numbered entries on `sources.html` like `<sup class="cites"><a class="cite" href="sources.html#cw-mrlcentral">[1]</a></sup>`. To add a new source, add an `<li id="short-id">` to the list on `sources.html`, then link to `sources.html#short-id`. Don't renumber existing sources. Give a new one the next number.
* **Placeholders** use `<div class="placeholder">PLACEHOLDER: …</div>` (block) or `<span class="ph-inline">[PLACEHOLDER: …]</span>` (inline). Search for `PLACEHOLDER` to find them all. Remove them as you supply real content.
* **Photos:** put them in `assets/img/`, use only photos the campaign owns or has permission to use, and always write `alt="…"` describing what the photo actually shows. Resize to about 1600px wide or less and compress them.
* **One action per page:** each page ends with one green call-to-action band (`<aside class="cta-band">`). Keep it to one button.

### Update the "Last updated" date

Every page footer shows `Last updated: <time datetime="2026-11-27">27 November 2026</time>`. When you change content, update it across all pages:

```bash
grep -rl 'datetime="2026-11-27">27 November 2026' --include=*.html . | xargs sed -i 's#datetime="2026-11-27">27 November 2026#datetime="2027-01-15">15 January 2027#g'
```

Also update the `<lastmod>` dates in `sitemap.xml` for the pages you changed.

## Add an update post

1. Copy `updates/_template.html` to `updates/YYYY-MM-DD-short-title.html`, for example `updates/2027-02-10-submissions-open.html`.
2. In the new file:
   * Replace `POST TITLE` (in `<title>`, `og:title`, `twitter:title` and `<h1>`) and `ONE-SENTENCE DESCRIPTION` (in `description`, `og:description` and `twitter:description`).
   * Set the date in `<time datetime="YYYY-MM-DD">D Month YYYY</time>`.
   * Change the canonical and `og:url` to `https://rethinkravenhall.au/updates/YYYY-MM-DD-short-title.html`.
   * **Delete** the line `<meta name="robots" content="noindex">`.
   * Write the post and link every fact to a source.
   * Set the call-to-action band at the bottom to the post's one action (sign, share or attend).
3. In `updates/index.html`, add a new `<li class="post-item">…</li>` at the **top** of the "Latest updates" list. Copy an existing one and change the link, title, date and summary. If the post marks a key date, add it to the "Key dates so far" timeline too.
4. In `sitemap.xml`, add:
   ```xml
   <url><loc>https://rethinkravenhall.au/updates/YYYY-MM-DD-short-title.html</loc><lastmod>YYYY-MM-DD</lastmod></url>
   ```
5. Update the "Last updated" date (see above), commit and push. GitHub Pages republishes automatically.

## SEO

* Each page has a unique `<title>` and meta description containing local keywords (Ravenhall landfill, Tarneit, Mt Atkinson, Deanside, Caroline Springs, Burnside).
* `sitemap.xml` lists all public pages, and `robots.txt` points to it. After launch, add the site to Google Search Console and submit `sitemap.xml`.
* `assets/img/og-image.jpg` (1200×630) is the designed social image. If you replace it, keep the same file name, or update the `og:image` and `twitter:image` tags.

## Accessibility checklist (keep it this way)

* Semantic landmarks (`header`, `nav`, `main`, `footer`), one `<h1>` per page, a skip link, and visible focus outlines.
* Tap targets are at least 44px. Text and button colours meet WCAG AA contrast.
* Navigation works without JavaScript. On small screens, JS turns it into a "Menu" toggle.
* Every image needs meaningful `alt` text. Decorative SVG icons use `aria-hidden="true"`.

## Checks before each publish

```bash
python3 tools/check_site.py .      # HTML structure, internal links and anchors, required head tags, "Last updated", one CTA per page
# then check external links (some court and news sites block scripts; open any non-200 links in a browser):
while read u; do printf "%s %s\n" "$(curl -s -o /dev/null -L -m 20 -A 'Mozilla/5.0' -w '%{http_code}' "$u")" "$u"; done < external-urls.txt
```

`external-urls.txt` is created by the checker. Add it to `.gitignore` or delete it before committing.

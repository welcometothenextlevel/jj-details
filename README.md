# JJ Details: mobile car detailing in Modesto, CA

Static one-page site for JJ Details (Instagram [@jj_dets](https://www.instagram.com/jj_dets)).
Plain HTML, CSS and vanilla JS. No framework, no build step needed to serve it.

- Live: https://jjdets.com/ (GitHub Pages, custom domain set in `CNAME`)
- Booking (Square): https://jjdetails-104066.square.site

## Structure

```
index.html          the whole page (hero, steps, services, work, why, area, quote form, FAQ, CTA, footer)
css/style.css       all styles, mobile first
js/main.js          menu, gallery "show more", lightbox, SMS quote form
img/work/           201 of the client's photos, each as -480.webp and -960.webp
img/og-image.jpg    social share image (before/after cup holders)
img/logo-*.webp     header/footer badge; img/logo-*.png for icons and structured data (from the Instagram avatar)
favicon-32.png, apple-touch-icon.png, robots.txt, sitemap.xml, 404.html, CNAME
_build/             Python scripts that produced the images and gallery HTML (not needed to serve the site)
```

All paths in `index.html` are relative (`./css/style.css`). `404.html` is the exception: GitHub Pages serves it at any
missing URL and any depth, so it is self-contained (inline CSS, embedded logo) and links home with `/`.

## Editing

**Phone number** `(209) 225-7382` / `+12092257382` appears in `tel:` and `sms:` links, the JSON-LD,
the FAQ, the form (`data-sms` on `#quote-form`) and two messages in `js/main.js`. To change it,
search and replace both formats across `index.html` and `js/main.js`.

**Prices / services** live in the services section of `index.html`, the quote-form dropdown, the FAQ
durations, and the two JSON-LD blocks in `<head>`. Keep all four in step.

**Photos.** `_build/photos.py` tags each photo with a vehicle and a view (used for alt text and file
names) and lists the before/after pairs. To rebuild:

```bash
cd _build
python3 images.py "/path/to/client photo folder"   # resizes to img/work, og image, logo files
python3 build.py                                     # rewrites the HERO / PAIRS / GALLERY blocks in index.html
```

Requires Pillow. `build.py` only touches the text between the `<!--X:START-->` / `<!--X:END-->` markers.

## Domain and SEO

The site lives at https://jjdets.com/. That URL appears in the canonical tag, Open Graph/Twitter tags and both
JSON-LD blocks (`AutoWash` business and `FAQPage`) in `index.html`, and in `robots.txt` and `sitemap.xml`.
If the FAQ text changes, update the `FAQPage` JSON-LD to match. Business hours are in the footer and in
`openingHoursSpecification`; keep them in step.

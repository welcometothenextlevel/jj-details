# JJ Details: mobile car detailing in Modesto, CA

Static one-page site for JJ Details (Instagram [@jj_dets](https://www.instagram.com/jj_dets)).
Plain HTML, CSS and vanilla JS. No framework, no build step needed to serve it.

- Live (GitHub Pages): https://welcometothenextlevel.github.io/jj-details/
- Booking (Square): https://jjdetails-104066.square.site

## Structure

```
index.html          the whole page (hero, steps, services, work, why, area, quote form, FAQ, CTA, footer)
css/style.css       all styles, mobile first
js/main.js          menu, gallery "show more", lightbox, SMS quote form
img/work/           201 of the client's photos, each as -480.webp and -960.webp
img/og-image.jpg    social share image (before/after cup holders)
img/logo-*.png      the client's round badge, from the Instagram avatar
favicon-32.png, apple-touch-icon.png, robots.txt, sitemap.xml
_build/             Python scripts that produced the images and gallery HTML (not needed to serve the site)
```

All paths are relative (`./css/style.css`), so the site works under `/jj-details/` and on a custom domain.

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

## Moving to a custom domain

Replace `https://welcometothenextlevel.github.io/jj-details/` in `index.html` (canonical, Open Graph, JSON-LD),
`robots.txt` and `sitemap.xml`, and add a `CNAME` file.

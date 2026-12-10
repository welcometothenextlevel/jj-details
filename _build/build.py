"""Fill the HERO / PAIRS / GALLERY blocks of ../index.html from photos.py.
Run after images.py. Safe to re-run."""
import os, re, sys, html
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from photos import PHOTOS, VIEWS, VEHICLES, PAIRS, HERO_PAIR, EXCLUDED, LEAD

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
INITIAL = 24

def slug(i):
    veh, view = PHOTOS[i]
    return f'{veh}-{VIEWS[view][1]}-{i:03d}'

def dims(i):
    with Image.open(os.path.join(ROOT, 'img/work', slug(i) + '-480.webp')) as im:
        return im.size

def veh(i):
    return VEHICLES[PHOTOS[i][0]]

def article(word):
    return 'an' if word[0].lower() in 'aeiou' else 'a'

def img_tag(i, alt, sizes, eager=False, cls=''):
    w, h = dims(i)
    s = slug(i)
    # eager='high' for the LCP image, True for other above-the-fold images, False = lazy
    load = 'fetchpriority="high"' if eager == 'high' else ('loading="eager"' if eager else 'loading="lazy"')
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="./img/work/{s}-480.webp" srcset="./img/work/{s}-480.webp 480w, ./img/work/{s}-960.webp 960w" '
            f'sizes="{sizes}" width="{w}" height="{h}" {load} decoding="async" alt="{html.escape(alt)}">')

def lb_attrs(i, caption):
    return f'data-lb data-full="./img/work/{slug(i)}-960.webp" data-cap="{html.escape(caption)}"'

def half(i, label, alt, sizes, eager=False):
    cap = alt if alt.startswith(label) else label + ': ' + alt
    return (f'<button class="ba-half" type="button" {lb_attrs(i, cap)} aria-label="View full size: {html.escape(alt)}">'
            f'{img_tag(i, alt, sizes, eager)}<span class="ba-label ba-{label.lower()}">{label}</span></button>')

out = {}

b, a, bdesc, adesc = HERO_PAIR
hs = '(min-width: 1024px) 300px, (min-width: 768px) 25vw, 50vw'
out['HERO'] = ('<figure class="hero-ba">\n<div class="ba">'
    + half(b, 'Before', f'Before: {bdesc} in {article(veh(b))} {veh(b)}', hs, eager='high')
    + half(a, 'After', f'After: {adesc} by JJ Details', hs, eager=True)
    + '</div>\n<figcaption>One cup holder, one morning. Before and after an interior detail in Modesto.</figcaption>\n</figure>')

ps = '(min-width: 1024px) 270px, (min-width: 768px) 22vw, 50vw'
rows = []
for k, (b, a, bdesc, adesc) in enumerate(PAIRS):
    rows.append('<figure class="pair">\n<div class="ba">' + half(b, 'Before', bdesc, ps) + half(a, 'After', adesc, ps)
                + f'</div>\n<figcaption>{html.escape(veh(b)[0].upper() + veh(b)[1:])}</figcaption>\n</figure>')
out['PAIRS'] = '<div class="pairs">\n' + '\n'.join(rows) + '\n</div>'

used = {HERO_PAIR[0], HERO_PAIR[1]} | {x for p in PAIRS for x in p[:2]} | set(EXCLUDED) | {172}
assert not (set(LEAD) & used), set(LEAD) & used
order = LEAD + [i for i in sorted(PHOTOS, reverse=True) if i not in used and i not in LEAD]
items = []
gs = '(min-width: 1024px) 230px, (min-width: 768px) 30vw, 50vw'
for n, i in enumerate(order):
    v, view = PHOTOS[i]
    what = VIEWS[view][0]
    name = veh(i)
    alt = f'{what[0].upper() + what[1:]} of {article(name)} {name}, mobile interior detail by JJ Details in Modesto, CA'
    cap = f'{name[0].upper() + name[1:]}: {what}'
    hid = ' hidden' if n >= INITIAL else ''
    items.append(f'<li{hid}><button class="g-item" type="button" {lb_attrs(i, cap)} aria-label="View full size: {html.escape(cap)}">{img_tag(i, alt, gs)}</button></li>')
rest = len(order) - INITIAL
out['GALLERY'] = ('<ul class="gallery" id="gallery">\n' + '\n'.join(items) + '\n</ul>\n'
    + f'<div class="gallery-more"><button class="btn btn-ghost" type="button" id="more-btn" data-step="24">Show more photos <span id="more-count">({rest} more)</span></button></div>')

path = os.path.join(ROOT, 'index.html')
doc = open(path, encoding='utf-8').read()
for key, block in out.items():
    doc, n = re.subn(rf'<!--{key}:START-->.*?<!--{key}:END-->', lambda m: f'<!--{key}:START-->\n{block}\n<!--{key}:END-->', doc, flags=re.S)
    assert n == 1, key
open(path, 'w', encoding='utf-8').write(doc)
print('gallery', len(order), 'pairs', len(PAIRS), 'total photos shown', len(order) + 2 * len(PAIRS) + 2 + 1)

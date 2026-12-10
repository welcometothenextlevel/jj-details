"""Resize the client's photos into ../img. Usage: python3 images.py <source folder>"""
import os, sys
from PIL import Image, ImageOps, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
from photos import PHOTOS, VIEWS, EXCLUDED, HERO_PAIR

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
src = sys.argv[1]
files = sorted(f for f in os.listdir(src) if f.endswith('_n.jpg'))
assert len(files) == 202, len(files)

def slug(i):
    veh, view = PHOTOS[i]
    return f'{veh}-{VIEWS[view][1]}-{i:03d}'

def save(im, path, w, q):
    im = im.copy()
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(path, 'WEBP', quality=q, method=6)

def load(i):
    return ImageOps.exif_transpose(Image.open(os.path.join(src, files[i]))).convert('RGB')

if __name__ == '__main__':
    for i in range(len(files)):
        if i in EXCLUDED:
            continue
        im = load(i)
        base = os.path.join(ROOT, 'img/work', slug(i))
        save(im, base + '-480.webp', 480, 70)
        save(im, base + '-960.webp', 960, 72)

    # Open Graph image: before | after of the hero pair
    a, b = load(HERO_PAIR[0]), load(HERO_PAIR[1])
    og = Image.new('RGB', (1200, 630), (10, 22, 44))
    for k, im in enumerate((a, b)):
        im = ImageOps.fit(im, (596, 630), Image.LANCZOS, centering=(0.5, 0.45))
        og.paste(im, (k * 604, 0))
    d = ImageDraw.Draw(og)
    f = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 30, index=1)
    for k, label in enumerate(('BEFORE', 'AFTER')):
        x = k * 604 + 28
        w = d.textlength(label, font=f)
        d.rectangle([x, 560, x + w + 32, 606], fill=(10, 22, 44))
        d.text((x + 16, 566), label, font=f, fill=(255, 255, 255))
    og.save(os.path.join(ROOT, 'img/og-image.jpg'), quality=84)

    # Logo: the Instagram avatar has a fake checkerboard behind the round badge; mask it to a circle
    logo = Image.open(os.path.join(os.path.dirname(__file__), 'logo-source-instagram-150.jpg')).convert('RGB')
    S = 4
    big = logo.resize((150 * S, 150 * S), Image.LANCZOS)
    mask = Image.new('L', big.size, 0)
    ImageDraw.Draw(mask).ellipse([3 * S, 3 * S, 147 * S, 147 * S], fill=255)
    big.putalpha(mask)
    for size, name in ((192, 'img/logo-192.png'), (32, 'favicon-32.png'), (180, 'apple-touch-icon.png'), (512, 'img/logo-512.png')):
        out = big.resize((size, size), Image.LANCZOS)
        if name == 'apple-touch-icon.png':  # iOS fills transparency with black; put it on navy
            bg = Image.new('RGBA', out.size, (10, 22, 44, 255)); bg.alpha_composite(out); out = bg.convert('RGB')
        if name != 'favicon-32.png':  # palette PNG keeps alpha at a fraction of the size
            out = out.convert('RGBA').quantize(colors=256, method=Image.FASTOCTREE, dither=Image.FLOYDSTEINBERG)
        out.save(os.path.join(ROOT, name), optimize=True)
    for size, name in ((88, 'img/logo-88.webp'), (144, 'img/logo-144.webp')):  # header / footer
        big.resize((size, size), Image.LANCZOS).save(os.path.join(ROOT, name), 'WEBP', quality=85, method=6)
    print('done')

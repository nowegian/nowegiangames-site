"""Makes the site's web images from the originals.

Run from the site folder:  py tools/make_assets.py
Reads  art_in/logo_full.png, logo_mark.png, logo_wide.png  (transparent PNGs from ChatGPT; git-ignored)
and    ../website_title_screens/<game>_banner.png             (each game's 1024x500 store feature graphic)
Writes assets/: logo_wide.webp, logo_full.webp, mark.webp, favicon-32.png, favicon-192.png,
       apple-touch-icon.png, og.png (1200x630 link preview), game_<id>.webp.
"""
import os
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(HERE, 'art_in')
OUT = os.path.join(HERE, 'assets')
SHOTS = os.path.join(os.path.dirname(HERE), 'website_title_screens')
NAVY = (10, 14, 36)


def trimmed(name, pad=0.0):
    im = Image.open(os.path.join(ART, name)).convert('RGBA')
    # ignore near-invisible haze when finding the edges
    box = im.getchannel('A').point(lambda a: 255 if a > 24 else 0).getbbox()
    im = im.crop(box)
    if pad:
        p = int(max(im.size) * pad)
        c = Image.new('RGBA', (im.width + 2 * p, im.height + 2 * p), (0, 0, 0, 0))
        c.paste(im, (p, p))
        im = c
    return im


def fit(im, w=None, h=None):
    r = min((w or 1e9) / im.width, (h or 1e9) / im.height)
    return im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)


def square(im, size, bg=None, margin=0.0):
    c = Image.new('RGBA', (size, size), bg + (255,) if bg else (0, 0, 0, 0))
    inner = round(size * (1 - 2 * margin))
    m = fit(im, inner, inner)
    c.alpha_composite(m, ((size - m.width) // 2, (size - m.height) // 2))
    return c


def glow_bg(w, h):
    bg = Image.new('RGB', (w, h), NAVY)
    g = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(g)
    d.ellipse([w * .15, -h * .4, w * .85, h * .9], fill=120)
    g = g.filter(ImageFilter.GaussianBlur(w // 10))
    tint = Image.new('RGB', (w, h), (60, 40, 150))
    return Image.composite(tint, bg, g)


os.makedirs(OUT, exist_ok=True)
wide = trimmed('logo_wide.png')
full = trimmed('logo_full.png')
mark = trimmed('logo_mark.png')

fit(wide, h=160).save(os.path.join(OUT, 'logo_wide.webp'), quality=92)
fit(full, w=900).save(os.path.join(OUT, 'logo_full.webp'), quality=92)
fit(mark, h=320).save(os.path.join(OUT, 'mark.webp'), quality=92)
square(mark, 32, margin=0.02).save(os.path.join(OUT, 'favicon-32.png'))
square(mark, 192, margin=0.04).save(os.path.join(OUT, 'favicon-192.png'))
square(mark, 180, bg=NAVY, margin=0.14).convert('RGB').save(os.path.join(OUT, 'apple-touch-icon.png'))

og = glow_bg(1200, 630).convert('RGBA')
lg = fit(full, 640, 470)
og.alpha_composite(lg, ((1200 - lg.width) // 2, (630 - lg.height) // 2))
og.convert('RGB').save(os.path.join(OUT, 'og.png'), optimize=True)

for gid, src in [('fourrealms', 'fourrealms_banner.png'),
                 ('sinisterschemes', 'sinisterschemes_banner.png'),
                 ('barntobigtime', 'barntobigtime_banner.png')]:
    Image.open(os.path.join(SHOTS, src)).convert('RGB').save(os.path.join(OUT, 'game_' + gid + '.webp'), quality=84)

for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(os.path.join(OUT, f)) // 1024, 'KB')

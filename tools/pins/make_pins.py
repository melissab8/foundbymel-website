from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys, os

S = 2  # supersample
W, H = 1000 * S, 1500 * S
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "node_modules/@fontsource/")
def font(path, size): return ImageFont.truetype(F + path, size * S)
SYM = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def rich(d, xy, text, f, fill, symsize):
    # draw text, swapping in DejaVu for heart/arrow glyphs
    x, y = xy
    sf = ImageFont.truetype(SYM, symsize * S)
    for ch in text:
        if ch in "\u2661\u2192":
            d.text((x, y + (f.size - sf.size) * 0.55), ch, font=sf, fill=fill)
            x += d.textlength(ch, font=sf)
        else:
            d.text((x, y), ch, font=f, fill=fill)
            x += d.textlength(ch, font=f)
    return x
def rlen(d, text, f, symsize):
    sf = ImageFont.truetype(SYM, symsize * S)
    return sum(d.textlength(c, font=sf if c in "\u2661\u2192" else f) for c in text)
SERIF = "playfair-display/files/playfair-display-latin-700-normal.woff"
SERIF_I = "playfair-display/files/playfair-display-latin-700-italic.woff"
SCRIPT = "caveat/files/caveat-latin-600-normal.woff"
SANS = "dm-sans/files/dm-sans-latin-500-normal.woff"
SANS_B = "dm-sans/files/dm-sans-latin-700-normal.woff"

CREAM = (250, 246, 241)
BLUSH_BG = (251, 232, 236)
BLUSH = (246, 196, 208)
PLUM = (163, 72, 94)
INK = (30, 26, 28)
FOOT = (32, 28, 29)
GOLD = (232, 176, 74)
WHITE = (255, 255, 255)

import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

def rounded_mask(w, h, r, arch=False):
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    if arch:
        d.rounded_rectangle([0, w // 2, w, h], r, fill=255)
        d.ellipse([0, 0, w, w], fill=255)
        d.rectangle([0, w // 2, w, h - r], fill=255)
    else:
        d.rounded_rectangle([0, 0, w, h], r, fill=255)
    return m

def make(p):
    im = Image.new("RGB", (W, H), p["bg"])
    d = ImageDraw.Draw(im)
    blob = BLUSH if p["bg"] == CREAM else (255, 255, 255)
    # decorative circles
    d.ellipse([700*S, -80*S, 1080*S, 300*S], fill=blob)
    d.ellipse([-120*S, 980*S, 160*S, 1260*S], fill=blob)

    # product photo
    x0, y0, w, h = 70*S, 60*S, 860*S, 830*S
    src = Image.open(p["photo"]).convert("RGB")
    # crop to w:h ratio, keep centre-bottom
    sw, sh = src.size
    tr = w / h
    if sw / sh > tr:
        nw = int(sh * tr); src = src.crop(((sw - nw)//2, 0, (sw - nw)//2 + nw, sh))
    else:
        nh = int(sw / tr); t = (sh - nh)//2; src = src.crop((0, t, sw, t + nh))
    src = src.resize((w, h), Image.LANCZOS)
    mask = rounded_mask(w, h, 36*S, arch=(p["shape"] == "arch"))
    # shadow
    sh_ = Image.new("L", (W, H), 0)
    sh_.paste(mask, (x0 + 12*S, y0 + 14*S))
    sh_ = sh_.filter(ImageFilter.GaussianBlur(6*S))
    im.paste(Image.new("RGB", (W, H), INK), (0, 0), sh_.point(lambda v: int(v * 0.9)))
    im.paste(src, (x0, y0), mask)
    d = ImageDraw.Draw(im)

    # badge
    bx, by, br = 840*S, 760*S, 95*S
    d.ellipse([bx-br, by-br, bx+br, by+br], fill=PLUM)
    bf = font(SCRIPT, 40)
    for i, line in enumerate(p["badge"]):
        tw = d.textlength(line, font=bf)
        d.text((bx - tw/2, by - 46*S + i*44*S), line, font=bf, fill=WHITE)

    # kicker
    rich(d, (70*S, 920*S), p["kicker"], font(SCRIPT, 46), PLUM, 32)

    # headline
    y = 975*S
    for line in p["head"]:
        x = 70*S
        for txt, it in line:
            f = font(SERIF_I if it else SERIF, 84)
            d.text((x, y), txt, font=f, fill=PLUM if it else INK)
            x += d.textlength(txt, font=f)
        y += 98*S

    # chips
    cf = font(SANS, 28)
    x, cy = 70*S, 1200*S
    for c in p["chips"]:
        tw = d.textlength(c, font=cf)
        d.rounded_rectangle([x, cy, x + tw + 44*S, cy + 56*S], 28*S, outline=INK, width=2*S, fill=p["bg"])
        d.text((x + 22*S, cy + 11*S), c, font=cf, fill=INK)
        x += tw + 58*S

    # footer
    fy = 1340*S
    d.rectangle([0, fy, W, H], fill=FOOT)
    # logo tag
    lx, ly = 70*S, fy + 52*S
    tag = [(lx, ly), (lx+28*S, ly), (lx+56*S, ly+28*S), (lx+30*S, ly+56*S), (lx, ly+26*S)]
    d.polygon(tag, fill=BLUSH)
    d.ellipse([lx+8*S, ly+6*S, lx+20*S, ly+18*S], fill=FOOT)
    lf, lfl = font(SANS_B, 38), font(SANS, 38)
    x = lx + 72*S
    for txt, f in [("found", lf), (" by ", lfl), ("mel", lf)]:
        d.text((x, ly + 2*S), txt, font=f, fill=WHITE)
        x += d.textlength(txt, font=f)
    # cta pill
    pf = font(SANS_B, 30)
    tw = rlen(d, p["cta"], pf, 28)
    px1 = W - 70*S; px0 = px1 - tw - 64*S
    d.rounded_rectangle([px0, fy + 40*S, px1, fy + 112*S], 36*S, fill=BLUSH)
    rich(d, (px0 + 32*S, fy + 57*S), p["cta"], pf, INK, 28)

    out = im.resize((1000, 1500), Image.LANCZOS)
    out.save(os.path.join(OUT, p["id"] + ".jpg"), quality=90)

if __name__ == "__main__":
    # usage: python3 make_pins.py pins.json OUTDIR   (pins.json = list of pin objects)
    pins = json.load(open(sys.argv[1])); OUT = sys.argv[2]
    os.makedirs(OUT, exist_ok=True)
    for i, p in enumerate(pins):
        p.setdefault("bg", "cream" if i % 2 == 0 else "blush")
        p["bg"] = CREAM if p["bg"] == "cream" else BLUSH_BG
        p.setdefault("shape", "card")
        make(p)
        print(os.path.join(OUT, p["id"] + ".jpg"))

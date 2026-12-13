#!/usr/bin/env python3
"""Cut the wiki pictures out of the mod's sprites.

    python make_images.py <mod> <KAG/Base>
"""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sprites import Mod, canvas, trim, save, square
from PIL import Image

mod = Mod(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
data = json.load(open(os.path.join(HERE, 'data.json'), encoding='utf-8'))
IMG = os.path.join(HERE, 'img')


def fit(im, limit=64):
    """2x for small pictures; big sprites are reduced so that table rows stay compact."""
    scale = 2
    while scale > 1 and max(im.size) * scale > limit:
        scale -= 1
    im = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    if max(im.size) > limit + 16:
        im.thumbnail((limit + 16, limit + 16), Image.NEAREST)
    return im


def from_token(tok):
    t = data['icons'].get(tok)
    if not t:
        return None
    name, w, h, n = t[0].split('/')[-1], int(t[1]), int(t[2]), t[3]
    if name.lower() not in mod.png:
        return None
    n = int(n) if n.isdigit() else 0
    im = mod.sheet(name)
    w, h = min(w, im.width), min(h, im.height)
    if n >= (im.width // w) * (im.height // h):
        n = 0
    out = trim(mod.frame(name, w, h, n))
    return out if out.getbbox() else None


def from_blob(blob):
    try:
        im = mod.icon(blob)
    except Exception:
        return None
    return im if im is not None and im.getbbox() else None


names = set(data['blobs'])
missing = []
def body(blob):
    b = data['blobs'][blob]
    if not b['cfg'].startswith('Entities/Vehicles/'):
        return None
    sheet, w, h = b['sprite'], b['w'], b['h']
    if sheet.lower() not in mod.png or not (w.isdigit() and h.isdigit()):
        return None
    im = trim(mod.frame(sheet, int(w), int(h), 0))
    return im if im.getbbox() else None


for n in sorted(names):
    im = body(n) or from_blob(n) or from_token('$%s$' % n) or from_token('$icon_%s$' % n)
    if im is None:
        missing.append(n)
        continue
    save(fit(im), os.path.join(IMG, 'b_%s.png' % n.replace('+', 'p')))

# pictures that shop menus draw themselves
count = 0
for items in data['shops'].values():
    for it in items:
        tok = it['icon']
        blob = it['blob'].split('-')[0]
        if blob in names and blob not in missing:
            continue
        im = from_token(tok) or from_blob(tok.strip('$')) or from_blob(tok.strip('$').replace('icon_', ''))
        if im is not None:
            save(fit(im), os.path.join(IMG, 's_%s.png' % tok.strip('$')))
            count += 1

# coin
for cand in ('coins.png', 'coin.png'):
    if cand in mod.png:
        im = mod.sheet(cand)
        save(fit(trim(mod.frame(cand, min(16, im.width), min(16, im.height), 0)), 24), os.path.join(IMG, 'coin.png'))
        break
print('blob pictures:', len(names) - len(missing), 'token pictures:', count)
print('no picture:', ', '.join(missing))

# ---- characters: the standing frame of the body with a head on it ----
HEAD = mod.frame('Heads.png', 16, 16, 0) if 'heads.png' in mod.png else None
CLASSES = {
    # wiki name: (sheet, frame width, frame height, wears a head)
    'peasant': ('PeasantMale.png', 32, 32, True), 'builder': ('BuilderMale.png', 32, 32, True),
    'knight': ('KnightMale.png', 32, 32, True), 'archer': ('ArcherMale.png', 32, 32, True),
    'soldat': ('SoldierMale.png', 32, 32, True), 'royalguard': ('RoyalGuard.png', 32, 32, True),
    'engineer': ('EngineerMale.png', 32, 32, True), 'susengineer': ('SusEngineerMale.png', 32, 32, True),
    'bandit': ('BanditMale.png', 32, 32, True), 'slave': ('SlaveMale.png', 32, 32, True),
    'hardworkingslave': ('HardWorkingSlaveMale.png', 32, 32, True),
    'hazmat': ('HazmatMale.png', 32, 32, False), 'ninja': ('NinjaMale.png', 32, 32, True),
    'grappleknight': ('GrappleKnightMale.png', 32, 32, True),
    'juggernaut': ('JuggernautMale.png', 64, 64, False), 'freak': ('Freak.png', 64, 64, False),
    'exosuit': ('Exosuit.png', 32, 32, False), 'robosuit': ('Robosuit.png', 32, 32, False),
    'mound': ('Mound.png', 32, 24, False), 'amogus': ('AMOGUS.png', 24, 24, False),
    'viltrumite': ('Viltrumite.png', 32, 32, False), 'grandpa': ('Grandpa.png', 16, 16, False),
}
for name, (sheet, w, h, head) in CLASSES.items():
    if sheet.lower() not in mod.png:
        print('no sheet', sheet)
        continue
    im = mod.frame(sheet, w, h, 0)
    # the body sheets mark the neck with one magenta pixel: the engine puts the head there
    mark = None
    px = im.load()
    for x in range(im.width):
        for y in range(im.height):
            if px[x, y][3] and px[x, y][:3] == (255, 0, 255):
                mark, px[x, y] = (x, y), (0, 0, 0, 0)
    if head and HEAD is not None and mark:
        x0, y0, x1, y1 = HEAD.getbbox()
        hx, hy = mark[0] - (x0 + x1) // 2, mark[1] + 3 - y1
        im = canvas(w, h + 16, [(im, 0, 16), (HEAD, hx, hy + 16)])
    im = trim(im)
    big = im.resize((im.width * 3, im.height * 3), Image.NEAREST)
    save(big, os.path.join(IMG, 'c_%s.png' % name))
    save(square(big, 4), os.path.join(IMG, 'ci_%s.png' % name))

# ---- large pictures for galleries ----
for n in sorted(names):
    im = body(n) or from_blob(n)
    if im is None:
        continue
    scale = max(1, min(3, 180 // max(im.size)))
    big = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    if max(big.size) > 220:
        big.thumbnail((220, 220), Image.NEAREST)
    save(big, os.path.join(IMG, 'o_%s.png' % n.replace('+', 'p')))

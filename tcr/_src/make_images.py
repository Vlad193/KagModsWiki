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
    """2x for small pictures, natural size for big ones; only whole-number scaling, so nothing is distorted."""
    if max(im.size) * 2 <= limit:
        return im.resize((im.width * 2, im.height * 2), Image.NEAREST)
    k = (max(im.size) + 191) // 192
    return im if k <= 1 else im.resize((im.width // k, im.height // k), Image.NEAREST)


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
# things that stand in the world are shown as they look there, not as a menu icon
WORLD = ('Structures/', 'Entities/Vehicles/', 'Entities/NPC/', 'Entities/Events/', 'Entities/Sentries/', 'Entities/Crates/', 'Entities/Misc/')


# turrets are a base plus a gun on its own sprite layer: (sheet, frame w, frame h, SetOffset) from their scripts
TURRETS = {
    'gatlinggun': ('GatlingGun_Barrel.png', 24, 16, (-4, 0)), 'machinegun': ('MachineGun_Top.png', 32, 8, (-1, -3)),
    'mortar': ('Mortar_Cannon.png', 16, 8, (-6, 0)), 'howitzer': ('Howitzer_Cannon.png', 32, 16, (-6, 0)),
    'rocketlauncher': ('RocketLauncher_Cannon.png', 16, 16, (-4, -2)), 'incendiarymortar': ('IncendiaryMortar_Cannon.png', 32, 8, (-4, -2)),
    'coilgun': ('Coilgun_Cannon.png', 80, 16, (-6, -6)), 'hatc': ('hatc_cannon.png', 51, 11, (-11, -8)),
    'railcannon': ('Railcannon_Cannon.png', 80, 16, (-6, -8)), 'autocannon': ('autocannon_Cannon.png', 71, 20, (-36, -14)),
    'lws': ('LWS_Launcher.png', 32, 16, (0, 0)), 'sam': ('SAM_Launcher.png', 32, 16, (0, 0)), 'sentry': ('Sentry_Head.png', 24, 8, (0, 0)),
}


def turret(blob):
    b = data['blobs'][blob]
    sheet, aw, ah, (ox, oy) = TURRETS[blob]
    base_sheet = b['sprite'].split('/')[-1]
    base = mod.frame(base_sheet, int(b['w']), int(b['h']), 0)
    arm = mod.frame(sheet, aw, ah, 0)
    size = 200
    # the engine mirrors offsets: in the sheet's own direction a layer sits at (-x, y) from the centre
    out = canvas(size, size, [(base, size // 2 - base.width // 2, size // 2 - base.height // 2),
                              (arm, size // 2 - arm.width // 2 - ox, size // 2 - arm.height // 2 + oy)])
    return trim(out)


from vehicles import VEHICLES


def sheet_of(name, folder):
    """A sheet by file name, preferring the one next to the blob: Base has other files with the same names."""
    for root in (sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ''):
        f = os.path.join(root, folder, name)
        if root and os.path.isfile(f):
            mod.png[name.lower()] = f
            return True
    return name.lower() in mod.png


def vehicle(blob):
    frame, (sx, sy), layers = VEHICLES[blob]
    b = data['blobs'][blob]
    folder = os.path.dirname(b['cfg'])
    main = (b['sprite'].split('/')[-1], int(b['w']), int(b['h']), frame, sx, sy, 0)
    size = 400
    parts = []
    for sheet, w, h, n, ox, oy, z in sorted([main] + layers, key=lambda l: l[6]):
        if not sheet_of(sheet, folder):
            print('missing layer', blob, sheet)
            continue
        im = mod.frame(sheet, w, h, n)
        # the engine mirrors x: in the sheet's own direction a layer sits at (-x, y)
        parts.append((im, int(size // 2 - w / 2 - ox), int(size // 2 - h / 2 + oy)))
    return trim(canvas(size, size, parts))


def body(blob):
    if blob in TURRETS and blob in data['blobs']:
        return turret(blob)
    if blob in VEHICLES and blob in data['blobs']:
        return vehicle(blob)
    b = data['blobs'][blob]
    sheet, w, h = b['sprite'].split('/')[-1], b['w'], b['h']
    if not sheet_of(sheet, os.path.dirname(b['cfg'])) or not (w.isdigit() and h.isdigit() and int(w) and int(h)):
        return None
    w, h = int(w), int(h)
    same_sheet = b['iconf'].split('/')[-1].lower() in ('', sheet.lower())
    small_icon = b['iw'].isdigit() and b['ih'].isdigit() and (int(b['iw']) < w or int(b['ih']) < h)
    if not (b['cfg'].startswith(WORLD) or (same_sheet and small_icon)):
        return None
    im = mod.sheet(sheet)
    im = trim(mod.frame(sheet, min(w, im.width), min(h, im.height), 0))
    return im if im.getbbox() else None


for n in sorted(names):
    im = body(n) or from_blob(n) or from_token('$%s$' % n) or from_token('$icon_%s$' % n)
    if im is None:
        missing.append(n)
        continue
    # vehicles and turrets have fine detail: show them twice as large where it still fits a table
    save(fit(im, 200 if n in VEHICLES or n in TURRETS else 64), os.path.join(IMG, 'b_%s.png' % n.replace('+', 'p')))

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
# RunnerHead.as: a class either forces a head ("override head" in its Logic) or takes the default one
# (builder 30, knight 31, archer 32); frame = (index - 15) * 2 heads * 4 frames for a male.
HEAD_INDEX = {'knight': 31, 'archer': 32, 'hazmat': 102, 'exosuit': 100, 'robosuit': 124, 'royalguard': 53,
              'bandit': 68, 'hardworkingslave': 121}


def head_of(name):
    return mod.frame('Heads.png', 16, 16, (HEAD_INDEX.get(name, 30) - 15) * 2 * 4)


CLASSES = {
    # wiki name: (sheet, frame width, frame height, wears a head)
    'peasant': ('PeasantMale.png', 32, 32), 'builder': ('BuilderMale.png', 32, 32),
    'knight': ('KnightMale.png', 32, 32), 'archer': ('ArcherMale.png', 32, 32),
    'soldat': ('SoldierMale.png', 32, 32), 'royalguard': ('RoyalGuard.png', 32, 32),
    'engineer': ('EngineerMale.png', 32, 32), 'susengineer': ('SusEngineerMale.png', 32, 32),
    'bandit': ('BanditMale.png', 32, 32), 'slave': ('SlaveMale.png', 32, 32),
    'hardworkingslave': ('HardWorkingSlaveMale.png', 32, 32),
    'hazmat': ('HazmatMale.png', 32, 32), 'ninja': ('NinjaMale.png', 32, 32),
    'grappleknight': ('GrappleKnightMale.png', 32, 32),
    'juggernaut': ('JuggernautMale.png', 64, 64), 'freak': ('Freak.png', 64, 64),
    'exosuit': ('Exosuit.png', 32, 32), 'robosuit': ('Robosuit.png', 32, 32),
    'mound': ('Mound.png', 32, 24), 'amogus': ('AMOGUS.png', 24, 24),
    'viltrumite': ('Viltrumite.png', 32, 32), 'grandpa': ('Grandpa.png', 16, 16),
}
for name, (sheet, w, h) in CLASSES.items():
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
    # AMOGUS keeps the marker on its sheet but wears no head in the game
    if mark and name != 'amogus':
        im = canvas(w + 16, h + 16, [(im, 8, 16), (head_of(name), mark[0], mark[1] + 6)])
    im = trim(im)
    big = im.resize((im.width * 3, im.height * 3), Image.NEAREST)
    save(big, os.path.join(IMG, 'c_%s.png' % name))
    save(square(big, 4), os.path.join(IMG, 'ci_%s.png' % name))
    # for table rows: the class blob's own picture is often a body without its head
    save(im.resize((im.width * 2, im.height * 2), Image.NEAREST), os.path.join(IMG, 'k_%s.png' % name))

# ---- large pictures for galleries ----
for n in sorted(names):
    im = body(n) or from_blob(n)
    if im is None:
        continue
    scale = max(1, min(3, 180 // max(im.size)))
    save(im.resize((im.width * scale, im.height * scale), Image.NEAREST), os.path.join(IMG, 'o_%s.png' % n.replace('+', 'p')))
    # the design stretches page icons into a square, so give it one
    save(square(fit(im, 48)), os.path.join(IMG, 'i_%s.png' % n.replace('+', 'p')))
if os.path.exists(os.path.join(IMG, 'coin.png')):
    save(square(Image.open(os.path.join(IMG, 'coin.png')).convert('RGBA')), os.path.join(IMG, 'i_coin.png'))

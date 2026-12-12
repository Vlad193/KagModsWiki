#!/usr/bin/env python3
"""Compose the wiki pictures from the mod's own sprites.

usage: python -I make_images.py <path to kag-kiwi>      (writes into ./img)

Layers, offsets and frames follow the mod's scripts and configs; images are
scaled up with nearest-neighbour so pages can show them at their natural size.
"""
import os, re, sys
from PIL import Image

MOD = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img')

PNG, CFG = {}, []
for folder, _, files in os.walk(MOD):
    for f in files:
        path = os.path.join(folder, f)
        if f.lower().endswith('.png'):
            PNG.setdefault(f.lower(), path)
        elif f.lower().endswith('.cfg'):
            CFG.append(path)


def sheet(name):
    return Image.open(PNG[name.lower()]).convert('RGBA')


def frame(name, w=None, h=None, n=0):
    im = sheet(name)
    w, h = w or im.width, h or im.height
    cols = max(1, im.width // w)
    x, y = (n % cols) * w, (n // cols) * h
    return im.crop((x, y, x + w, y + h))


def trim(im):
    box = im.getbbox()
    return im.crop(box) if box else im


def save(name, im, scale=2):
    im.resize((im.width * scale, im.height * scale), Image.NEAREST).save(os.path.join(OUT, name + '.png'))


def canvas(w, h, layers):
    """layers: (image, x, y) from back to front."""
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    for im, x, y in layers:
        c.alpha_composite(im, (x, y))
    return c


def recolour(im, team):
    """The engine's team palette swap: colours of column 0 become column <team>."""
    pal = sheet('TeamPalette.png')
    swap = {pal.getpixel((0, y))[:3]: pal.getpixel((team, y))[:3] for y in range(pal.height)}
    out = im.copy()
    px = out.load()
    for x in range(out.width):
        for y in range(out.height):
            r, g, b, a = px[x, y]
            if a and (r, g, b) in swap:
                px[x, y] = swap[r, g, b] + (a,)
    return out


# --- inventory icons, the same picture the game shows in menus -----------------
ITEMS = ('lowcal highpow shells draground tankshells fuelcanister froggy molotov abomb bigbomb nuka '
         'landmine tankmine helm hehelm medhelm bino food firstaid bigmedkit bandage knightshield '
         'riotshield pointer bayonet underbarrelnader wrench masonhammer shovel sugoma drug mat_steel dirtpile').split()


def cfg_value(text, key):
    m = re.search(r'^[ \t]*[$@]?(?:[a-z0-9]+[_ \t]+)?' + key + r'[ \t]*=[ \t]*([^\r\n#]+)', text, re.M)
    return m.group(1).strip() if m else ''


def item_icons():
    done = set()
    for path in CFG:
        text = open(path, encoding='utf-8-sig', errors='replace').read()
        m = re.search(r'^\$name\s*=\s*(\S+)', text, re.M)
        if not m or m.group(1) not in ITEMS or m.group(1) in done:
            continue
        name = m.group(1)
        icon = cfg_value(text, 'inventory_icon')
        if not icon.lower().endswith('.png'):
            icon = cfg_value(text, 'sprite_texture')
        w = int(cfg_value(text, 'inventory_icon_frame_width') or 0) or int(cfg_value(text, r'sprite_frame_width') or 0)
        h = int(cfg_value(text, 'inventory_icon_frame_height') or 0) or int(cfg_value(text, r'sprite_frame_height') or 0)
        n = int(cfg_value(text, 'inventory_icon_frame') or 0)
        if icon.lower() not in PNG:
            continue
        im = sheet(icon)
        if w and h and n >= (im.width // w) * (im.height // h):
            n = 0                                   # the config points past the sheet
        if name == 'food':
            n = 5                                   # the Armory sells "$food_5$", the burger
        save('i_' + name, trim(frame(icon, w, h, n)), 2)
        done.add(name)
    print('item icons:', len(done), 'missing:', sorted(set(ITEMS) - done))


# --- guns -----------------------------------------------------------------------
def guns():
    for name, src, w, h in [
            ('revolver', 'nagant.png', 12, 8), ('semipistol', 'c96.png', 14, 8), ('drumsmg', 'ppsh.png', 20, 10),
            ('pocketsmg', 'uzi.png', 18, 16), ('semirifle', 'svt.png', 24, 8), ('assault', 'm16.png', 24, 10),
            ('sniper', 'Niper.png', 32, 10), ('atr', 'ATR.png', 48, 16), ('pumpshotgun', 'shaggy.png', 20, 8),
            ('autoshotgun', 'PTZ.png', 24, 8), ('nader', 'GrenadeLauncher.png', 20, 8),
            ('bazooka', 'RocketLauncher.png', 24, 12), ('multibazooka', 'multi_shot_bazooka.png', 38, 16),
            ('flamer', 'flamethrower.png', 28, 12), ('highmg', 'high_mg.png', 42, 14)]:
        save('g_' + name, trim(frame(src, w, h)), 3)


# --- soldiers -------------------------------------------------------------------
def soldier(team, officer, hat=None):
    """SoldierAnim.as: torso frame 0 (40 for officers), arms 10, legs 20; RunnerHead.as: head and hat."""
    def part(n):
        return recolour(frame('SoldierParts.png', 32, 32, n), team)
    top = 6
    layers = [(part(40 if officer else 0), 0, top), (part(20), 0, top), (part(10), 0, top),
              (recolour(frame('GruntHead.png', 16, 16, 0), team), 9, top + 6)]
    if hat:
        layers.append((recolour(frame(hat + '.png', 32, 32, 0), team), 0, top - 4))
    return canvas(32, 40, layers)


def soldiers():
    for team, t, nation in ((6, 'c', 'sov'), (1, 'i', 'imp')):
        for officer, r in ((False, 'sol'), (True, 'off')):
            save('s_%s_%s' % (t, r), trim(soldier(team, officer)), 5)
            save('s_%s_%s_helm' % (t, r), trim(soldier(team, officer, nation + ('_cap' if officer else '_helm'))), 5)
    save('s_medic', trim(soldier(6, False, 'hat_medhelm')), 5)
    save('s_blast', trim(soldier(6, False, 'hat_hehelm')), 5)


# --- ranks, emblems, poster -------------------------------------------------------
def ranks():
    for n in (0, 1, 2, 3, 5, 6, 7, 8):
        save('r_%d' % n, frame('ranks_big.png', 32, 56, n), 2)


def emblems():
    for src, name in (('bluz_emblem.png', 'emblem_c'), ('redz_emblem.png', 'emblem_i'), ('kiwi_poster.png', 'poster')):
        save(name, sheet(src), 1)


# --- blocks (world.png, ids from the base map and CustomBlocks.as) ----------------
def blocks():
    world = sheet('world.png')
    for name, tile in (('stone', 48), ('backstone', 64), ('wood', 196), ('backwood', 205), ('steel', 384),
                       ('beam', 288), ('dirt', 16), ('gold', 80), ('thickstone', 208)):
        x, y = (tile % 16) * 8, (tile // 16) * 8
        save('b_' + name, world.crop((x, y, x + 8, y + 8)), 5)


# --- structures and vehicles ------------------------------------------------------
def structures():
    for name, src, w, h, scale in (
            ('armory', 'Armory.png', 24, 24, 4), ('craft', 'CraftingTable.png', 32, 16, 4),
            ('yard', 'ConstructionYard.png', 64, 32, 3), ('camp', 'Camp.png', 64, 40, 3),
            ('forge', 'StoneForge.png', 24, 24, 3), ('rig', 'MiningRig.png', 32, 56, 2),
            ('sandbag', 'Sandbag.png', 32, 32, 3), ('door', 'SteelDoor.png', 16, 16, 3),
            ('banner', 'TeamBanner.png', 24, 36, 2), ('lamp', 'MercuryLamp.png', 16, 8, 3),
            ('conveyor', 'AdvancedConveyor.png', 24, 8, 3), ('meganuka', 'MegaNuka.png', 40, 112, 2),
            ('bigbomb', 'BigBomb.png', 16, 24, 3)):
        save('o_' + name, trim(frame(src, w, h)), scale)

    # SteelCrusher: pillar (z -2, offset 0,-25) and head (z -1) behind the body
    pillar, head, body = (frame(f, 24, 56) for f in ('CrusherPillar.png', 'CrusherHead.png', 'SteelCrusher.png'))
    save('o_crusher', trim(canvas(24, 81, [(pillar, 0, 0), (head, 0, 25), (body, 0, 25)])), 2)

    # W.Tank M1: offsets from FirstTank.as; x offsets are mirrored by the engine
    cx, cy = 40, 40                       # blob centre on the canvas
    seat = frame('FirstTankTurret.png', 40, 20, 0)
    plate = frame('FirstTankTurret.png', 40, 20, 1)
    hull = frame('FirstTank.png', 64, 32, 0)
    tracks = frame('FirstTankTracks.png', 64, 32, 0)
    cannon = frame('FirstTankCannon.png', 38, 10, 0)

    def at(im, ox, oy):
        return (im, cx - ox - im.width // 2, cy + oy - im.height // 2)
    save('o_tank', trim(canvas(96, 64, [at(seat, 6, -22), (cannon, cx - 6, cy - 27), at(hull, 0, -6),
                                        at(tracks, 0, -6), at(plate, 6, -22)])), 4)

    # High MG: the gun sits on the tripod's GUNPOINT (5,-3)
    tripod = frame('Tripod.png', 40, 16, 0)
    gun = frame('high_mg.png', 42, 14, 0)
    save('o_tripod', trim(canvas(64, 40, [(tripod, 12, 18), (gun, 14, 13)])), 4)

    # Mortar on its carriage: MortarCarriage.as layers, barrel on the MORTAR point (0,-7), raised 50 degrees
    carriage = frame('MortarCarriage.png', 24, 24, 0)
    plank = frame('MortarCarriage.png', 32, 8, 3)
    barrel = canvas(48, 16, [(frame('Mortar.png', 48, 16, 1), 0, 0), (frame('Mortar.png', 48, 16, 0), 0, 0)])
    barrel = barrel.rotate(50, Image.NEAREST, expand=True)
    cx, cy = 40, 40
    save('o_mortar', trim(canvas(80, 72, [(barrel, cx - barrel.width // 2, cy - 7 - barrel.height // 2),
                                          (carriage, cx - 12, cy - 7), (plank, cx - 16, cy + 2)])), 3)


# --- bullets: texture and size as BulletClass.as draws them ------------------------
def bullets():
    def bullet(name, texture, speed, heavy=False, big=1.0):
        width = 8 * (1.5 if heavy and speed >= 30 else 1.0)
        length = 16 * 1.25 if speed < 30 else min(max(16 * speed / 13, 20), 48)
        im = sheet(texture).resize((round(length * big), round(width * big)), Image.BILINEAR)
        save('u_' + name, im, 3)
    bullet('slow', 'f2456f00.png', 12)
    bullet('fast', 'f2456f00.png', 40)
    bullet('heavy', 'f2456f00.png', 60, heavy=True)
    bullet('purple', 'bullet_ruhm.png', 50)
    bullet('tank', '3a6d9c40.png', 40, big=1.3)


os.makedirs(OUT, exist_ok=True)
for step in (item_icons, guns, soldiers, ranks, emblems, blocks, structures, bullets):
    step()
print('done')

# --- crates, lantern and the square page icon of the ammo page ---------------------
save('i_crate', trim(frame('Crate.png', 32, 16, 0)), 2)
save('i_steelcrate', trim(frame('Crate.png', 32, 16, 2)), 2)
save('i_lantern', trim(frame('Lantern.png', 8, 8, 0)), 2)
icon = Image.open(os.path.join(OUT, 'i_highpow.png')).convert('RGBA')
side = max(icon.size) + 4
save('ammo', canvas(side, side, [(icon, (side - icon.width) // 2, (side - icon.height) // 2)]), 1)

# --- big shields: atlas frame 1, the one the shield shows while raised ---------------
save('o_knightshield', trim(frame('KagKnightShield.png', 24, 24, 1)), 4)
save('o_riotshield', trim(frame('RiotShield.png', 24, 24, 1)), 4)

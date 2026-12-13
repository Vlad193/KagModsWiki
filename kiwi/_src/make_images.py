#!/usr/bin/env python3
"""Compose the wiki pictures from the mod's own sprites.

usage: python -I make_images.py <path to kag-kiwi> [<KAG>/Base]   (writes into ./img)

Every picture is saved 1:1 (one file pixel = one art pixel). make_pages.py then
gives all pictures of a page the same zoom. Layers, offsets and frames follow the
mod's scripts and configs.
"""
import os, re, sys
from PIL import Image, ImageDraw

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprites import Mod, canvas, trim

MOD = Mod(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img')
CLETTA, IMPERATA = 6, 1


def save(name, im):
    im.save(os.path.join(OUT, name + '.png'))


def center(w, h, im):
    return canvas(w, h, [(im, (w - im.width) // 2, (h - im.height) // 2)])


def put(layers, size=None):
    """Layers given as (image, x, y) that may fall partly outside the canvas."""
    c = Image.new('RGBA', size, (0, 0, 0, 0))
    for im, x, y in layers:
        c.paste(im, (x, y), im) if x < 0 or y < 0 else c.alpha_composite(im, (x, y))
    return c


def frame(name, w=None, h=None, n=0, team=0):
    return MOD.recolour(MOD.frame(name, w, h, n), team)


# --- guns -----------------------------------------------------------------------
# name: file, frame w, frame h, SPRITE_TRANSLATION, sprite offset y, ADDON, ADDON_UNDER_BARREL
GUNS = {
    'revolver': ('nagant.png', 12, 8, (4, 2), 0, (1, -5), (7, 1)),
    'semipistol': ('c96.png', 14, 8, (5, 2), 0, (2, -5), (9, 1)),
    'drumsmg': ('ppsh.png', 20, 10, (5, 3), 0, (-2, -6), (10, 2)),
    'pocketsmg': ('uzi.png', 18, 16, (5, 5), 2, (-1, -7), (10, 0)),
    'semirifle': ('svt.png', 24, 8, (7, 2), 0, (-2, -6), (13, 1)),
    'assault': ('m16.png', 24, 10, (8, 2), 0, (-1, -6), (8, 3)),
    'sniper': ('Niper.png', 32, 10, (9, 2), 0, (-2, -6), (18, 0)),
    'atr': ('ATR.png', 48, 16, (19, 1), 0, (-2, -6), (26, 2)),
    'pumpshotgun': ('shaggy.png', 20, 8, (5, 2), 0, (3, -5), (13, 1)),
    'autoshotgun': ('PTZ.png', 24, 8, (7, 2), 0, (-2, -6), (13, 0)),
    'nader': ('GrenadeLauncher.png', 20, 8, (5, 2), 0, (-1, -4), (12, 4)),
    'bazooka': ('RocketLauncher.png', 24, 12, (-1, 2), 0, (-2, -6), (15, 2)),
    'multibazooka': ('multi_shot_bazooka.png', 38, 16, (-5, 1), 2, (-2, -7), (13, 5)),
    'flamer': ('flamethrower.png', 28, 12, (14, 1), 0, (-1, -6), (8, 3)),
    'highmg': ('high_mg.png', 42, 14, (8, 0), 0, (-4, -8), (10, 2)),
}
# name: file, frame, PICKUP offset of the addon, its sprite offset (x forward)
ADDONS = {
    'pointer': ('att_laserpointer.png', 11, 4, (-4, 0), (2, 2)),
    'bayonet': ('Bayonet.png', 14, 6, (-4, -2), (0, 0)),
    'nader': ('Podstvolnik.png', 10, 4, (0, 0), (0, 0)),
}
COMBOS = {
    'svt_bayonet': ('semirifle', ['bayonet']),
    'm16_full': ('assault', ['pointer', 'nader']),
    'sniper_pointer': ('sniper', ['pointer']),
    'ppsh_bayonet': ('drumsmg', ['bayonet']),
    'ppsh_nader': ('drumsmg', ['nader']),
}


# Guns that are born with attachments (StandardFire2.as, onInit)
FITTED = {'semirifle': ['bayonet'], 'assault': ['pointer', 'nader'], 'sniper': ['pointer']}
TRENCH = ('bazooka', 'multibazooka')   # vars.TRENCH_AIM: always held on the shoulder


def addon_centre(name, a, x, y):
    """Centre of attachment a on the gun centred on (x, y): the gun's socket meets the
    attachment's own PICKUP point."""
    so, top, under = GUNS[name][4:]
    _, _, _, plug, off = ADDONS[a]
    socket = top if a == 'pointer' else under
    return x + socket[0] - plug[0] + off[0], y + socket[1] - so - plug[1] + off[1]


def addon_layer(name, a, x, y, team=0):
    f, w, h = ADDONS[a][:3]
    cx, cy = addon_centre(name, a, x, y)
    return frame(f, w, h, 0, team), cx - w // 2, cy - h // 2


def gun_layers(name, x, y, addons=(), team=0):
    """The gun centred on (x, y) with its attachments, as (image, left, top)."""
    f, w, h = GUNS[name][:3]
    return [(frame(f, w, h, 0, team), x - w // 2, y - h // 2)] + [addon_layer(name, a, x, y, team) for a in addons]


def laser_layer(x, y):
    """Pointer.as: the 32x1 ray, stretched to its 80 px limit, additive, on top of the pointer.
    (x, y) is the centre of the pointer's sprite."""
    ray = MOD.sheet('Laserpointer_Ray.png')
    beam = Image.new('RGBA', ray.size)
    for i in range(ray.width):
        r = ray.getpixel((i, 0))[0]                  # black adds nothing: red is the strength
        beam.putpixel((i, 0), (255, 40, 40, min(255, r + r // 4)))
    return beam.resize((80, 1), Image.NEAREST), x + 2, y - 1


def guns():
    for name, (f, w, h, *_) in GUNS.items():
        save('g_' + name, trim(frame(f, w, h)))       # no padding: left edges line up in tables
    for combo, (gun, addons) in COMBOS.items():
        save('a_' + combo, center(64, 24, trim(put(gun_layers(gun, 32, 12, addons), (80, 32)))))


# --- soldiers ---------------------------------------------------------------------
# The body parts share one 32x32 frame; the head sits where SoldierMale.png has its
# marker pixel (RunnerHead.as); the blob's centre is 4 px below the frame centre.
# Z order: torso +.1, legs +.2, arms +.4, gun 0 (drawn in front of the body), head +.55,
# helmet +.85, laser pointer offsetZ 1, the gun's arm layer +50.
HEAD = {'stand': (17, 16), 'prone': (20, 22), 'sit': (17, 18)}


def part(n, team):
    return frame('SoldierParts.png', 32, 32, n, team)


def head_layers(fx, fy, pose, team, hat):
    mx, my = HEAD[pose]
    layers = [(frame('GruntHead.png', 16, 16, 0, team), fx + mx - 8, fy + my - 10)]
    if hat:
        layers.append((frame(hat + '.png', 32, 32, 0, team), fx + mx - 17, fy + my - 20))
    return layers


def helmet(team, officer=False):
    return ('sov' if team == CLETTA else 'imp') + ('_cap' if officer else '_helm')


def soldier(team, officer, hat=None):
    fx, fy = 0, 6
    layers = [(part(40 if officer else 0, team), fx, fy), (part(20, team), fx, fy), (part(10, team), fx, fy)]
    return put(layers + head_layers(fx, fy, 'stand', team, hat), (32, 40))


def soldiers():
    for team, t in ((CLETTA, 'c'), (IMPERATA, 'i')):
        for officer, r in ((False, 'sol'), (True, 'off')):
            save('s_%s_%s' % (t, r), soldier(team, officer))
            save('s_%s_%s_helm' % (t, r), soldier(team, officer, helmet(team, officer)))
    save('s_medic', soldier(CLETTA, False, 'hat_medhelm'))
    save('s_blast', soldier(CLETTA, False, 'hat_hehelm'))


def holding(gun, team, pose='stand', addons=None):
    """A helmeted soldier aiming straight ahead. StandardFire2.as puts the gun at
    SPRITE_TRANSLATION from the soldier's centre and draws the arm as its own layer."""
    addons = FITTED.get(gun, []) if addons is None else addons
    laser = 'pointer' in addons
    bx, by = 20, 24                              # blob centre on the canvas
    fx, fy = bx - 16, by - 20
    st = GUNS[gun][3]
    if pose == 'prone':                          # trans_from_holder = (-3, 4)
        body = [(strip_marker(frame('SoldierMale.png', 32, 32, 10, team)), fx, fy)]
        gx, gy, ax, ay = bx + st[0] + 3, by + st[1] + 4, bx + 5, by + 4
    else:
        body = [(part(0, team), fx, fy), (part(20, team), fx, fy)]
        gx, gy, ax, ay = bx + st[0], by + st[1], bx + 2, by
    arm_frame = 0
    if gun in TRENCH:                            # trench_aim = (3,-5), arm animation "aim"
        gx, gy, arm_frame = gx + 3, gy - 5, 1
    if gun == 'flamer':                          # flamethrower.as: tank layer behind the soldier
        body.insert(0, (frame('SteamEngine.png', 32, 32, 0, team), bx - 6 - 16, by - 8 - 16))
    under = [a for a in addons if a != 'pointer']
    layers = body + gun_layers(gun, gx, gy, under, team) + head_layers(fx, fy, pose, team, helmet(team))
    if laser:
        layers.append(addon_layer(gun, 'pointer', gx, gy, team))
        layers.append(laser_layer(*addon_centre(gun, 'pointer', gx, gy)))
    layers.append((frame('right_arm.png', 16, 16, arm_frame, team), ax - 8, ay - 8))
    return put(layers, (124 if laser else 72, 40))


def strip_marker(im):
    im = im.copy()
    px = im.load()
    for x in range(im.width):
        for y in range(im.height):
            if px[x, y][:3] in ((255, 0, 255), (255, 255, 0)):
                px[x, y] = (0, 0, 0, 0)
    return im


def hands():
    for name in GUNS:
        if name == 'highmg':                      # only exists mounted on the tripod
            continue
        for team, t in ((CLETTA, 'c'), (IMPERATA, 'i')):
            save('h_%s_%s' % (name, t), holding(name, team))
    for name in ('sniper', 'atr'):
        for team, t in ((CLETTA, 'c'), (IMPERATA, 'i')):
            save('p_%s_%s' % (name, t), holding(name, team, 'prone'))
    for i, (combo, (gun, addons)) in enumerate(COMBOS.items()):
        save('ha_' + combo, holding(gun, (CLETTA, IMPERATA)[i % 2], 'stand', addons))


# --- items: what the inventory shows and what lies in the world --------------------
ITEMS = ('lowcal highpow shells draground tankshells fuelcanister froggy molotov abomb bigbomb nuka '
         'landmine tankmine helm hehelm medhelm bino food firstaid bigmedkit bandage drug knightshield '
         'riotshield pointer bayonet underbarrelnader wrench masonhammer shovel sugoma mat_steel').split()
# name: (file, frame w, frame h, frame) of the sprite lying in the world, where it differs from the icon
WORLD = {
    'bino': ('Binoculars.png', 12, 5, 0), 'masonhammer': ('MasonHammer.png', 11, 13, 0),
    'drug': ('drug_pill_ingame.png', 8, 8, 0), 'firstaid': ('SmallMedBag.png', 16, 16, 0),
    'bigmedkit': ('BigMedBag.png', 16, 16, 0), 'lowcal': ('Lowcal.png', 9, 9, 0),
    'highpow': ('Highpow.png', 9, 9, 0), 'shells': ('Shells.png', 12, 12, 0),
}


def items():
    save('i_bucket', center(24, 24, trim(frame('Bucket.png', 16, 16))))     # from the game's Base
    missing = []
    for name in ITEMS:
        im = MOD.icon(name)
        if name == 'food':
            im = trim(frame('Food.png', 16, 16, 5))       # the Armory sells "$food_5$"
        if name == 'froggy':
            im = trim(frame('cool_FragGrenade.png', 8, 10))  # set by FragGrenade.as
            save('w_froggy', center(24, 24, trim(frame('FragGrenade.png', 8, 10))))
        if im is None:
            missing.append(name)
            continue
        save('i_' + name, center(24, 24, im))
        save('t_' + name, trim(im))
    for name, (f, w, h, n) in WORLD.items():
        save('w_' + name, center(24, 24, trim(frame(f, w, h, n))))
    save('i_crate', center(32, 16, trim(frame('Crate.png', 32, 16, 0))))
    save('i_steelcrate', center(32, 16, trim(frame('Crate.png', 32, 16, 2))))
    save('i_lantern', center(24, 24, trim(frame('Lantern.png', 8, 8, 0))))
    save('i_tripod', center(72, 48, frame('high_mg_icon.png', 48, 18)))
    save('i_tank', center(72, 48, frame('TankIcon.png', 72, 48)))
    save('i_mortar', center(72, 48, frame('MortarIcon.png', 48, 48)))
    print('items without icon:', missing)


# --- menus, cell by cell as the game lays them out ----------------------------------
def menu(cols, buttons):
    """buttons: (image or None, width, height) in the order the script adds them;
    each takes the first free place, left to right and top to bottom."""
    taken, placed = set(), []
    for im, w, h in buttons:
        y = 0
        while True:
            x = next((x for x in range(cols - w + 1)
                      if not any((x + i, y + j) in taken for i in range(w) for j in range(h))), None)
            if x is not None:
                break
            y += 1
        taken.update((x + i, y + j) for i in range(w) for j in range(h))
        placed.append((im, x, y, w, h))
    rows = 1 + max(y for _, y in taken)
    page = Image.new('RGBA', (cols * 24 + 4, rows * 24 + 4), (28, 25, 42, 255))
    draw = ImageDraw.Draw(page)
    for im, x, y, w, h in placed:
        box = (x * 24 + 2, y * 24 + 2, (x + w) * 24 + 1, (y + h) * 24 + 1)
        draw.rectangle(box, fill=(62, 56, 88, 255), outline=(112, 102, 150, 255))
        if im is not None:
            bw, bh = box[2] - box[0] + 1, box[3] - box[1] + 1
            if im.width > bw or im.height > bh:
                im = trim(im)
            page.alpha_composite(im, (box[0] + (bw - im.width) // 2, box[1] + (bh - im.height) // 2))
    return page


def icon(name):
    return Image.open(os.path.join(OUT, name + '.png')).convert('RGBA')


def gun(name):
    return trim(icon('g_' + name))


def item(name):
    return trim(icon('i_' + name))


def menus():
    def one(name, w=1, h=1):
        return (item(name), w, h)

    def g(name, w):
        return (gun(name), w, 1)
    empty = (None, 3, 1)

    def banner(f):
        return (frame(f, 168, 28).crop((0, 2, 168, 26)), 7, 1)
    amogus = frame('AmogusIcon.png', 24, 24)
    # Armory.as, MakeWarTradeMenu
    save('menu_armory', menu(7, [
        banner('TradingMenuGunsTier1.png'), g('revolver', 1), g('drumsmg', 2), g('pumpshotgun', 2),
        g('semirifle', 2), g('nader', 2), g('bazooka', 2), empty,
        banner('TradingMenuGunsTier2.png'), g('semipistol', 1), g('pocketsmg', 2), g('autoshotgun', 2),
        g('assault', 2), g('sniper', 3), g('atr', 4), g('flamer', 2), g('multibazooka', 2), empty,
        banner('TradingMenuAmmo.png')]
        + [one(n) for n in ('froggy_shop', 'molotov', 'abomb', 'landmine', 'tankmine', 'helm', 'hehelm',
                            'lowcal', 'draground', 'tankshells', 'shells', 'fuelcanister', 'highpow')]
        + [(amogus, 1, 1)] + [one(n) for n in ('bino', 'food', 'firstaid', 'bigmedkit')]))
    # CraftingTable.as
    bucket = (trim(frame('Bucket.png', 16, 16)), 1, 1) if 'bucket.png' in MOD.png else (None, 1, 1)
    save('menu_craft', menu(4, [
        bucket, one('crate', 2), one('knightshield'), one('helm'), one('froggy_shop'), one('landmine'),
        one('riotshield'), one('bino'), one('bayonet'), one('pointer'), one('underbarrelnader'),
        one('lowcal'), one('draground'), one('tankshells'), one('lantern'), one('highpow'), one('shells'),
        one('wrench'), one('masonhammer'), one('steelcrate', 2), one('tankmine', 2), one('medhelm'),
        one('bandage'), one('shovel', 2)]))
    # ConstructionYard.as
    save('menu_yard', menu(5, [one('tank', 3, 2), one('mortar', 2, 2), one('nuka'), one('tripod', 3)]))


def addon_menu():
    """GunAttachmentsFromInv.as: a 3x2 grid of 24x28 pictures, rows 24 px apart."""
    for name, on in (('menu_addons_off', 0), ('menu_addons_on', 1)):
        layers = []
        for i in range(6):
            sheet = MOD.sheet('gun_addons_slot_%d.png' % (i + 1))
            n = on if sheet.width >= 48 else 0
            layers.append((sheet.crop((24 * n, 0, 24 * n + 24, 28)), 24 * (i % 3), 24 * (i // 3)))
        save(name, canvas(72, 52, layers))


# --- ranks, emblems, poster -----------------------------------------------------------
def ranks():
    for n in (0, 1, 2, 3, 5, 6, 7, 8):
        save('r_%d' % n, frame('ranks_big.png', 32, 56, n))


def emblems():
    for src, name in (('bluz_emblem.png', 'emblem_c'), ('redz_emblem.png', 'emblem_i'), ('kiwi_poster.png', 'poster')):
        im = MOD.sheet(src)                      # drawn at 4x: back to one pixel per art pixel
        save(name, im.resize((im.width // 4, im.height // 4), Image.NEAREST))


# --- blocks (world.png, ids from the base map and CustomBlocks.as) --------------------
def blocks():
    world = MOD.sheet('world.png')
    for name, tile in (('stone', 48), ('backstone', 64), ('wood', 196), ('backwood', 205), ('steel', 384),
                       ('beam', 288), ('dirt', 16), ('gold', 80), ('thickstone', 208)):
        x, y = (tile % 16) * 8, (tile // 16) * 8
        save('b_' + name, world.crop((x, y, x + 8, y + 8)))


# --- structures and vehicles ------------------------------------------------------------
def structures():
    for name, src, w, h in (
            ('armory', 'Armory.png', 24, 24), ('craft', 'CraftingTable.png', 32, 16),
            ('yard', 'ConstructionYard.png', 64, 32), ('camp', 'Camp.png', 64, 40),
            ('forge', 'StoneForge.png', 24, 24), ('rig', 'MiningRig.png', 32, 56),
            ('sandbag', 'Sandbag.png', 32, 32), ('door', 'SteelDoor.png', 16, 16),
            ('banner', 'TeamBanner.png', 24, 36), ('lamp', 'MercuryLamp.png', 16, 8),
            ('conveyor', 'AdvancedConveyor.png', 24, 8), ('meganuka', 'MegaNuka.png', 40, 112),
            ('bigbomb', 'BigBomb.png', 16, 24), ('knightshield', 'KagKnightShield.png', 24, 24),
            ('riotshield', 'RiotShield.png', 24, 24)):
        save('o_' + name, trim(frame(src, w, h, 1 if 'shield' in name else 0)))

    # SteelCrusher: pillar (z -2, offset 0,-25) and head (z -1) behind the body
    pillar, head, body = (frame(f, 24, 56) for f in ('CrusherPillar.png', 'CrusherHead.png', 'SteelCrusher.png'))
    save('o_crusher', trim(canvas(24, 81, [(pillar, 0, 0), (head, 0, 25), (body, 0, 25)])))

    tank()

    # High MG on its tripod: GUNPOINT (5,-3) plus the gun's SPRITE_TRANSLATION (8,0), gun in front (offsetZ 2.3)
    bx, by = 24, 20
    save('o_tripod', trim(put([(frame('Tripod.png', 40, 16, 0), bx - 20, by - 8),
                               (frame('high_mg.png', 42, 14), bx + 13 - 21, by - 3 - 7)], (72, 40))))
    mortar()


def turned(layer, angle, bx, by, w, h):
    """A sprite centred on (bx, by) and rotated counter-clockwise, as (image, left, top)."""
    im = layer.rotate(angle, Image.NEAREST, expand=True)
    return im, bx - im.width // 2, by - im.height // 2


def mortar():
    """Mortar.as and MortarCarriage.as: back (z -45), barrel (-5), cap (-4), carriage (-2, turned
    45 degrees), plank (-1). The barrel rests at -50 degrees."""
    bx, by = 48, 48
    back, body, cap = (frame('Mortar.png', 48, 16, n) for n in (1, 0, 2))
    layers = [turned(back, 50, bx - 1, by - 11, 48, 16), turned(body, 50, bx - 1, by - 11, 48, 16),
              turned(cap, 50, bx - 1, by - 11, 48, 16),
              turned(frame('MortarCarriage.png', 24, 24, 0), -45, bx, by + 5, 24, 24),
              (frame('MortarCarriage.png', 32, 8, 3), bx - 16, by + 3)]
    save('o_mortar', trim(put(layers, (96, 72))))


def seated(team, x, y):
    """A crew member in the crouch pose; (x, y) is the soldier's blob centre."""
    fx, fy = x - 16, y - 20
    body = [(part(5, team), fx, fy), (part(25, team), fx, fy), (part(15, team), fx, fy)]
    return body + head_layers(fx, fy, 'sit', team, helmet(team))


def tank():
    """FirstTank.as. Points are (forward, down) from the hull's centre. Cannon -31, gunner seat -21,
    crew -10 (behind the hull), hull, tracks and front plate -1. For the crew itself the hull
    switches to frame 1, the cut-away, and the driver is drawn inside it."""
    w, h, bx, by = 100, 76, 46, 58

    def at(im, forward, down):
        return (im, bx + forward - im.width // 2, by + down - im.height // 2)
    cannon = at(frame('FirstTankCannon.png', 38, 10, 0, CLETTA), 11, -20)
    seat = at(frame('FirstTankTurret.png', 40, 20, 0, CLETTA), -6, -22)
    plate = at(frame('FirstTankTurret.png', 40, 20, 1, CLETTA), -6, -22)
    tracks = at(frame('FirstTankTracks.png', 64, 32, 0, CLETTA), 0, -6)
    hull = at(frame('FirstTank.png', 64, 32, 0, CLETTA), 0, -6)
    cutaway = at(frame('FirstTank.png', 64, 32, 1, CLETTA), 0, -6)
    # seat socket minus the soldier's plug (-4,2)
    gunner = seated(CLETTA, bx - 7, by - 27)
    driver = seated(CLETTA, bx + 4, by - 9)
    # the cannon draws the gunner's arm itself (StandardFire2.as, layer +50)
    arm = (frame('right_arm.png', 16, 16, 0, CLETTA), bx + 5 - 8, by - 20 - 8)

    empty = [cannon, seat, hull, tracks, plate]
    crew = [cannon, seat] + gunner + driver + [hull, tracks, plate, arm]
    inside = [cannon, seat] + gunner + [cutaway] + driver + [tracks, plate, arm]
    for name, layers in (('o_tank', empty), ('o_tank_crew', crew), ('o_tank_inside', inside)):
        save(name, put(layers, (w, h)))

    # the two steelplate hit boxes (6x18, invisible in game) over the hull
    over = put(empty, (w, h))
    for forward, down, angle in ((15, -10, 55), (5, -20, 15)):
        box = Image.new('RGBA', (6, 18), (255, 70, 70, 120))
        ImageDraw.Draw(box).rectangle((0, 0, 5, 17), outline=(255, 90, 90, 255))
        im, left, top = turned(box, angle, bx + forward, by + down, 6, 18)
        over.alpha_composite(im, (left, top))
    save('o_tank_plates', over)


# --- bullets: texture and size as BulletClass.as draws them -------------------------------
def bullets():
    def bullet(name, texture, speed, heavy=False, big=1.0):
        width = 8 * (1.5 if heavy and speed >= 30 else 1.0)
        length = 16 * 1.25 if speed < 30 else min(max(16 * speed / 13, 20), 48)
        im = MOD.sheet(texture).resize((round(length * big), round(width * big)), Image.BILINEAR)
        save('u_' + name, im)
    bullet('slow', 'f2456f00.png', 12)
    bullet('fast', 'f2456f00.png', 40)
    bullet('heavy', 'f2456f00.png', 60, heavy=True)
    bullet('purple', 'bullet_ruhm.png', 50)
    bullet('tank', '3a6d9c40.png', 40, big=1.3)


os.makedirs(OUT, exist_ok=True)
for step in (guns, soldiers, hands, items):
    step()
save('i_froggy_shop', icon('w_froggy'))          # shops use the cfg icon, not the script's one
for step in (menus, addon_menu, ranks, emblems, blocks, structures, bullets):
    step()
save('ammo', center(24, 24, trim(icon('i_highpow'))))   # square page icon
print('done')

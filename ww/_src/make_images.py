#!/usr/bin/env python3
"""Cut the wiki pictures out of the mod's sprites.

    python -I make_images.py <mod> "<KAG>/Base"
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sprites import Mod, canvas, trim, save, square
from PIL import Image

mod = Mod(sys.argv[1], sys.argv[2])
IMG = os.path.join(HERE, 'img')
spells = json.load(open(os.path.join(HERE, 'spells.json'), encoding='utf-8'))


def out(name, im, scale=2):
    save(im, os.path.join(IMG, name + '.png'), scale)


# spell icons: 16x16 frames of SpellIcons.png
frames = sorted({s['frame'] for c in spells.values() for s in c['spells'] if s['id']})
for f in frames:
    out('sp_%d' % f, mod.frame('SpellIcons.png', 16, 16, f))

# class cards of the class menu: ClassIcons.png for the ten casters, MenuItems.png for the two others
CASTERS = ['wizard', 'necromancer', 'druid', 'swordcaster', 'entropist', 'priest', 'shaman', 'paladin', 'jester', 'warlock']
for i, name in enumerate(CASTERS):
    out('ci_' + name, mod.frame('ClassIcons.png', 32, 32, i))
for name, n in (('knight', 12), ('builder', 8)):
    out('ci_' + name, mod.frame('MenuItems.png', 32, 32, n))


def anchor(im):
    """The magenta pixel of a body frame marks where the head sits."""
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = im.getpixel((x, y))
            if a and (r, g, b) == (255, 0, 255):
                return x, y
    return None


def character(sheet, head=30):
    body = mod.frame(sheet, 32, 32, 0)
    at = anchor(body) or (16, 14)
    px = body.load()
    for y in range(body.height):
        for x in range(body.width):
            if px[x, y][3] and px[x, y][:3] == (255, 0, 255):
                px[x, y] = (0, 0, 0, 0)
    # heads: 32 frames per row, 4 per head, male heads first
    h = mod.frame('Heads.png', 16, 16, ((head - 15) * 2) * 4)
    return trim(canvas(48, 48, [(body, 8, 8), (h, 8 + at[0] - 8, 8 + at[1] - 11)]))


HEADS = dict(wizard=30, necromancer=34, druid=36, swordcaster=38, entropist=40, priest=42,
             shaman=44, paladin=46, jester=48, warlock=50, knight=32, builder=33)
for name in CASTERS + ['knight', 'builder']:
    sheet = next(n for n in (name + 'male.png',) if n in mod.png)
    out('c_' + name, character(sheet, HEADS[name]), 3)

# world objects
out('obelisk', trim(mod.frame('ManaObelisk.png', 32, 64, 8)))
out('ruins', trim(mod.sheet('TDM_Ruins.png').crop((0, 0, 64, 64))))


def first(name, w, h, n=0):
    return trim(mod.frame(name, w, h, n))


def cfg_frame(blob, n=0):
    name = mod.value(blob, 'sprite_texture')
    w = int(mod.value(blob, 'sprite_frame_width') or 0)
    h = int(mod.value(blob, 'sprite_frame_height') or 0)
    im = mod.sheet(os.path.basename(name))
    return trim(mod.frame(os.path.basename(name), w or im.width, h or im.height, n))


for blob in ('damage_buff', 'gravestone', 'zombie', 'zombieknight', 'wraith', 'demon', 'tent',
             'firetotem', 'watertotem', 'earthtotem', 'corruptionshard', 'mossygolem', 'fury'):
    try:
        im = cfg_frame(blob)
        if not im.getbbox():
            raise ValueError('empty frame')
        out('o_' + blob, im, 2)
    except Exception as e:
        print('no picture for', blob, e)

# square page icons
out('p_obelisk', square(trim(mod.frame('ManaObelisk.png', 32, 64, 8))), 1)
out('p_ruins', square(trim(mod.sheet('TDM_Ruins.png').crop((0, 0, 64, 64)))), 1)
print(len(frames), 'spell icons')

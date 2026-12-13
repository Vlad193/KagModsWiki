#!/usr/bin/env python3
"""Helpers for building wiki pictures out of a KAG mod's sprites (needs Pillow).

As a module: copy this file next to <src>/make_images.py, then

    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from sprites import Mod, canvas, trim

    mod = Mod(sys.argv[1])
    body = mod.frame('Tank.png', 64, 32, 0)

As a command:

    sprites.py icons <mod> <out_dir> name [name ...]   inventory icons of blobs, by $name
    sprites.py sheet <out.png> image [image ...]       contact sheet, to check pictures by eye
    sprites.py view  <out.png> <scale> image [...]     enlarged sprite sheets, to find frames
"""
import glob
import os
import re
import sys

from PIL import Image, ImageDraw


class Mod:
    """A mod folder. Files are found by name, the way KAG resolves them.

    base: optional <KAG>/Base folder, searched for whatever the mod does not ship.
    """

    def __init__(self, path, base=None):
        self.png, self.cfg = {}, {}
        for root in [path] + ([base] if base else []):
            for folder, dirs, files in os.walk(root):
                dirs[:] = [d for d in dirs if d != '.git']
                for f in files:
                    full = os.path.join(folder, f)
                    if f.lower().endswith('.png'):
                        self.png.setdefault(f.lower(), full)
                    elif f.lower().endswith('.cfg'):
                        text = open(full, encoding='utf-8-sig', errors='replace').read()
                        m = re.search(r'^\$name[ \t]*=[ \t]*(\S+)', text, re.M)
                        if m:
                            self.cfg.setdefault(m.group(1), text)

    def sheet(self, name):
        return Image.open(self.png[name.lower()]).convert('RGBA')

    def frame(self, name, w=None, h=None, n=0):
        """Frame n of a sheet, counted left to right, then top to bottom."""
        im = self.sheet(name)
        w, h = w or im.width, h or im.height
        cols = max(1, im.width // w)
        x, y = (n % cols) * w, (n // cols) * h
        return im.crop((x, y, x + w, y + h))

    def value(self, blob, key):
        """A value from the blob's .cfg: '$key', 'u8 key', 's32_key' and '@$key' all match."""
        m = re.search(r'^[ \t]*[$@]*(?:[a-z0-9]+[_ \t]+)?' + key + r'[ \t]*=[ \t]*([^\r\n#]*)',
                      self.cfg.get(blob, ''), re.M)
        return m.group(1).strip() if m else ''

    def icon(self, blob):
        """The picture the game shows in menus for this blob, or None if it cannot be found."""
        if blob not in self.cfg:
            return None
        name = self.value(blob, 'inventory_icon')
        if not name.lower().endswith('.png'):
            name = self.value(blob, 'sprite_texture')
        if name.lower() not in self.png:
            return None

        def number(*keys):
            for key in keys:
                v = self.value(blob, key)
                if v.isdigit() and int(v):
                    return int(v)
            return 0
        im = self.sheet(name)
        w = number('inventory_icon_frame_width', 'sprite_frame_width') or im.width
        h = number('inventory_icon_frame_height', 'sprite_frame_height') or im.height
        n = number('inventory_icon_frame')
        if n >= max(1, im.width // w) * max(1, im.height // h):
            n = 0                                   # the config points past the sheet
        return trim(self.frame(name, w, h, n))

    def recolour(self, im, team, palette='TeamPalette.png'):
        """The engine's team swap: colours of palette column 0 become column <team>."""
        if team == 0 or palette.lower() not in self.png:
            return im
        pal = self.sheet(palette)
        swap = {pal.getpixel((0, y))[:3]: pal.getpixel((team, y))[:3] for y in range(pal.height)}
        out = im.copy()
        px = out.load()
        for x in range(out.width):
            for y in range(out.height):
                r, g, b, a = px[x, y]
                if a and (r, g, b) in swap:
                    px[x, y] = swap[r, g, b] + (a,)
        return out


def trim(im):
    box = im.getbbox()
    return im.crop(box) if box else im


def canvas(w, h, layers):
    """layers: (image, x, y) listed from back to front."""
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    for im, x, y in layers:
        c.alpha_composite(im, (x, y))
    return c


def save(im, path, scale=1):
    """Scale without smoothing, so that pages can show the file at its natural size."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    im.resize((im.width * scale, im.height * scale), Image.NEAREST).save(path)


def square(im, pad=2):
    """For page icons in site.json, which the design stretches to a square."""
    side = max(im.size) + pad
    return canvas(side, side, [(im, (side - im.width) // 2, (side - im.height) // 2)])


def contact_sheet(out, files, cell=(200, 190), columns=6):
    w, h = cell
    page = Image.new('RGBA', (w * columns, h * ((len(files) + columns - 1) // columns)), (40, 36, 60, 255))
    draw = ImageDraw.Draw(page)
    for i, f in enumerate(files):
        im = Image.open(f).convert('RGBA')
        im.thumbnail((w - 8, h - 18), Image.NEAREST)
        x, y = (i % columns) * w, (i // columns) * h
        page.alpha_composite(im, (x + 4, y + 14))
        draw.text((x + 4, y + 2), os.path.basename(f), fill=(255, 255, 255))
    page.save(out)


def view(out, scale, files):
    images = [Image.open(f).convert('RGBA') for f in files]
    page = Image.new('RGBA', (max(300, max(i.width for i in images) * scale),
                              sum(i.height * scale + 14 for i in images)), (90, 90, 110, 255))
    draw = ImageDraw.Draw(page)
    y = 0
    for f, im in zip(files, images):
        draw.text((2, y + 1), '%s %dx%d' % (os.path.basename(f), *im.size), fill=(255, 255, 255))
        big = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
        page.alpha_composite(big, (0, y + 12))
        y += big.height + 14
    page.save(out)


def main(argv):
    if len(argv) >= 4 and argv[0] == 'icons':
        mod, out, missing = Mod(argv[1]), argv[2], []
        for name in argv[3:]:
            im = mod.icon(name)
            if im is None:
                missing.append(name)
            else:
                save(im, os.path.join(out, 'i_%s.png' % name), 2)
        print('%d icons, not found: %s' % (len(argv) - 3 - len(missing), ', '.join(missing) or 'none'))
    elif len(argv) >= 3 and argv[0] in ('sheet', 'view'):
        rest = argv[2:] if argv[0] == 'sheet' else argv[3:]
        files = [f for a in rest for f in (sorted(glob.glob(a)) or [a])]
        if argv[0] == 'sheet':
            contact_sheet(argv[1], files)
        else:
            view(argv[1], int(argv[2]), files)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])

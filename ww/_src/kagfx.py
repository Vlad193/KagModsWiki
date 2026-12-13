"""A small stand-in for the parts of the KAG renderer that spell effects use.

World units are game pixels, y points down, angles are clockwise degrees
(what CBlob.setAngleDegrees takes). One tick is 1/30 s. A frame is drawn at
S screen pixels per world pixel, so rotated sprites look as they do when the
game camera is zoomed in.
"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw

BG = np.array((40, 36, 58), np.float32) / 255      # a plain dark tile, not the game map
TEAM = (44, 175, 222)                              # blue team


class Textures:
    def __init__(self, *roots):
        self.path = {}
        for root in roots:
            for folder, dirs, files in os.walk(root):
                dirs[:] = [d for d in dirs if d != '.git']
                for f in files:
                    if f.lower().endswith('.png'):
                        self.path.setdefault(f.lower(), os.path.join(folder, f))
        self.cache = {}

    def sheet(self, name):
        key = name.lower()
        if key not in self.cache:
            a = np.asarray(Image.open(self.path[key]).convert('RGBA'), np.float32) / 255
            a = a.copy()
            magenta = (a[..., 0] > .99) & (a[..., 1] < .01) & (a[..., 2] > .99)
            a[magenta, 3] = 0
            self.cache[key] = a
        return self.cache[key]

    def frame(self, name, w=None, h=None, n=0):
        """Frame n, counted left to right then top to bottom (default: square frames)."""
        s = self.sheet(name)
        w = w or s.shape[1]
        h = h or w
        cols = max(1, s.shape[1] // w)
        rows = max(1, s.shape[0] // h)
        n = int(n) % (cols * rows)
        x, y = (n % cols) * w, (n // cols) * h
        return s[y:y + h, x:x + w]

    def count(self, name, w=None, h=None):
        s = self.sheet(name)
        w = w or s.shape[1]
        h = h or w
        return max(1, s.shape[1] // w) * max(1, s.shape[0] // h)


def rgb(c):
    return np.array(c[:3], np.float32) / 255


class Fx:
    def __init__(self, tex, w, h, S, seed=1):
        self.tex, self.w, self.h, self.S = tex, w, h, S
        self.W, self.H = int(round(w * S)), int(round(h * S))
        self.rnd = random.Random(seed)
        self.cam = np.zeros(2)
        self.bg = BG
        self.parts = []
        self.calls = []

    # ------------------------------------------------------------ helpers
    def r(self, a, b):
        return self.rnd.uniform(a, b)

    def ri(self, n):
        return self.rnd.randrange(max(1, int(n)))

    def screen(self, p):
        return (np.asarray(p, float) - self.cam) * self.S + np.array((self.W / 2, self.H / 2))

    def on_screen(self, p, margin=4):
        q = self.screen(p)
        return -margin * self.S < q[0] < self.W + margin * self.S and -margin * self.S < q[1] < self.H + margin * self.S

    # ------------------------------------------------------------ drawing
    def sprite(self, im, pos, deg=0, sx=1, sy=None, off=(0, 0), flip=False, mode='n', alpha=1.0,
               tint=None, z=0, about=(0, 0)):
        """CSprite / CSpriteLayer: scaled, then moved by the layer offset, then turned with the blob.

        off is the layer offset in the sprite's own space, already mirrored to screen
        direction (positive x = forward). about turns the frame around its own centre first.
        """
        if sy is None:
            sy = sx
        self.calls.append((z, len(self.calls), 'sprite', (im, np.asarray(pos, float).copy(), deg, sx, sy,
                                                         off, flip, mode, alpha, tint, about)))

    def quad(self, im, p0, p1, p3, mode='n', alpha=1.0, tint=None, z=0):
        """Render::Quads: texture mapped on the parallelogram p0 (uv 0,0), p1 (1,0), p3 (0,1)."""
        self.calls.append((z, len(self.calls), 'quad', (im, self.screen(p0), self.screen(p1), self.screen(p3),
                                                        mode, alpha, tint)))

    def dot(self, pos, color, mode='n', alpha=1.0, z=100):
        self.calls.append((z, len(self.calls), 'dot', (np.asarray(pos, float).copy(), color, mode, alpha)))

    def px(self, pos, vel=(0, 0), color=(255, 255, 255), timeout=15, damping=1.0, grav=(0, 0), add=False, z=100):
        """ParticlePixelUnlimited."""
        self.parts.append(dict(kind='px', pos=np.array(pos, float), vel=np.array(vel, float), color=color,
                               timeout=timeout, damping=damping, grav=np.array(grav, float), add=add, z=z, age=0))

    def anim(self, name, pos, vel=(0, 0), angle=0, scale=1.0, speed=3, add=False, tint=None, timeout=None,
             damping=1.0, grav=(0, 0), frame=None, fw=None, fh=None, z=100):
        """ParticleAnimated: plays the sheet once (speed = ticks per frame), or lives for timeout ticks."""
        n = self.tex.count(name, fw, fh)
        if timeout is None:
            timeout = n * max(1, speed)
        self.parts.append(dict(kind='anim', name=name, pos=np.array(pos, float), vel=np.array(vel, float),
                               angle=angle, scale=scale, speed=speed, add=add, tint=tint, timeout=timeout,
                               damping=damping, grav=np.array(grav, float), frame=frame, fw=fw, fh=fh, n=n,
                               z=z, age=0))

    def step(self):
        alive = []
        for p in self.parts:
            p['age'] += 1
            if p['age'] >= p['timeout']:
                continue
            p['vel'] = (p['vel'] + p['grav']) * p['damping']
            p['pos'] = p['pos'] + p['vel']
            alive.append(p)
        self.parts = alive

    def _emit_parts(self):
        for p in self.parts:
            if p['kind'] == 'px':
                self.dot(p['pos'], p['color'], 'add' if p['add'] else 'n', z=p['z'])
            else:
                if p['frame'] is not None:
                    n = p['frame']
                elif p['speed'] <= 0:
                    n = 0
                else:
                    n = min(p['age'] // p['speed'], p['n'] - 1)
                im = self.tex.frame(p['name'], p['fw'], p['fh'], n)
                self.sprite(im, p['pos'], p['angle'], p['scale'], mode='add' if p['add'] else 'n',
                            tint=p['tint'], z=p['z'])

    @staticmethod
    def _blend(dst, src, a, mode):
        a = a[..., None]
        if mode == 'add':
            return np.minimum(1, dst + src * a)
        if mode == 'light':
            return 1 - (1 - dst) * (1 - src * a)
        if mode == 'sub':
            return np.maximum(0, dst - src * a)
        if mode == 'shadow':
            return dst * (1 - a * (1 - src * .5))
        return dst * (1 - a) + src * a

    def _paint(self, canvas, im, o, ex, ey, mode, alpha, tint):
        """Draw im so that texel (u, v) lands on o + u*ex + v*ey (screen pixels)."""
        h, w = im.shape[:2]
        corners = np.array([o, o + ex * w, o + ey * h, o + ex * w + ey * h])
        x0, y0 = np.floor(corners.min(0)).astype(int)
        x1, y1 = np.ceil(corners.max(0)).astype(int)
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(self.W, x1), min(self.H, y1)
        det = ex[0] * ey[1] - ex[1] * ey[0]
        if x0 >= x1 or y0 >= y1 or abs(det) < 1e-9:
            return
        ys, xs = np.mgrid[y0:y1, x0:x1]
        dx, dy = xs + .5 - o[0], ys + .5 - o[1]
        u = (dx * ey[1] - dy * ey[0]) / det
        v = (dy * ex[0] - dx * ex[1]) / det
        inside = (u >= 0) & (u < w) & (v >= 0) & (v < h)
        ui = np.clip(u.astype(int), 0, w - 1)
        vi = np.clip(v.astype(int), 0, h - 1)
        s = im[vi, ui]
        colour = s[..., :3]
        a = s[..., 3] * inside * alpha
        if tint is not None:
            colour = colour * rgb(tint)
        region = canvas[y0:y1, x0:x1]
        canvas[y0:y1, x0:x1] = self._blend(region, colour, a, mode)

    def render(self):
        self._emit_parts()
        canvas = np.empty((self.H, self.W, 3), np.float32)
        canvas[:] = self.bg
        S = self.S
        for z, _, kind, a in sorted(self.calls, key=lambda c: (c[0], c[1])):
            if kind == 'sprite':
                im, pos, deg, sx, sy, off, flip, mode, alpha, tint, about = a
                t = math.radians(deg)
                R = np.array(((math.cos(t), -math.sin(t)), (math.sin(t), math.cos(t))))
                k = math.radians(about[0]) if isinstance(about, tuple) else math.radians(about)
                K = np.array(((math.cos(k), -math.sin(k)), (math.sin(k), math.cos(k))))
                F = np.diag((-sx if flip else sx, sy))
                M = R @ K @ F * S
                h, w = im.shape[:2]
                centre = self.screen(pos) + R @ np.asarray(off, float) * S
                o = centre - M @ np.array((w / 2, h / 2))
                self._paint(canvas, im, o, M[:, 0], M[:, 1], mode, alpha, tint)
            elif kind == 'quad':
                im, p0, p1, p3, mode, alpha, tint = a
                h, w = im.shape[:2]
                self._paint(canvas, im, p0, (p1 - p0) / w, (p3 - p0) / h, mode, alpha, tint)
            else:
                pos, color, mode, alpha = a
                x, y = np.floor(self.screen(pos)).astype(int)
                n = max(1, int(round(S)))
                x0, y0, x1, y1 = max(0, x), max(0, y), min(self.W, x + n), min(self.H, y + n)
                if x0 < x1 and y0 < y1:
                    al = (color[3] / 255 if len(color) > 3 else 1) * alpha
                    region = canvas[y0:y1, x0:x1]
                    src = np.broadcast_to(rgb(color), region.shape)
                    canvas[y0:y1, x0:x1] = self._blend(region, src, np.full(region.shape[:2], al), mode)
        self.calls = []
        return Image.fromarray((np.clip(canvas, 0, 1) * 255 + .5).astype(np.uint8), 'RGB')


def rounded(im, radius=8):
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius, fill=255)
    out = im.convert('RGBA')
    out.putalpha(mask)
    return out


def record(tex, path, scene, w, h, S, ticks=48, warm=0, every=2, seed=1):
    """scene(fx, t) is called once per tick and issues that tick's draw calls."""
    fx = Fx(tex, w, h, S, seed)
    state = {}
    fx.state = state
    frames = []
    for t in range(-warm, ticks):
        fx.calls = []
        scene(fx, t)
        if t >= 0 and t % every == 0:
            frames.append(rounded(fx.render()))
        fx.step()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    frames[0].save(path, 'WEBP', save_all=True, append_images=frames[1:], duration=int(1000 * every / 30),
                   loop=0, lossless=True, quality=80, method=4)
    return frames

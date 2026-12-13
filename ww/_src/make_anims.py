#!/usr/bin/env python3
"""Animate every spell's projectile the way the mod's scripts draw it.

    python -I make_anims.py <mod> "<KAG>/Base" [spell_id ...]

Each scene follows the sprite setup in the blob's .cfg and the drawing code in
its .as file: sprite layers, render styles, rotation, trails, particles and
Render::Quads beams. Randomness, particle physics and engine lighting are
approximations. Writes img/a_<spell id>.webp.
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from kagfx import Textures, record, TEAM

tex = Textures(sys.argv[1], sys.argv[2])
IMG = os.path.join(HERE, 'img')
SCENES = {}
LIGHT = np.array((112, 106, 136), np.float32) / 255      # for sprites that are black themselves


def scene(sid, w=64, h=36, S=2, ticks=48, warm=20):
    def add(fn):
        SCENES[sid] = (fn, w, h, S, ticks, warm)
        return fn
    return add


def V(x, y):
    return np.array((x, y), float)


def rot(v, deg):
    t = math.radians(deg)
    return V(v[0] * math.cos(t) - v[1] * math.sin(t), v[0] * math.sin(t) + v[1] * math.cos(t))


def cyc(seq, t, time):
    return seq[(max(0, t) // max(1, time)) % len(seq)]


def fly(fx, t, speed, lead=12):
    """The blob moves right at speed px/tick; the camera keeps it lead px right of centre."""
    pos = V(speed * t, 0)
    fx.cam = pos - V(lead, 0)
    return pos


F = tex.frame


def sparks(fx, pos, n, colour, speed=1.0, timeout=(10, 30), damping=.95, add=False, grav=(0, 0)):
    for _ in range(n):
        v = rot((fx.r(0, speed), 0), fx.r(0, 360))
        c = colour(fx) if callable(colour) else colour
        fx.px(pos, v, c, int(fx.r(*timeout)), damping, grav, add)


def warm_spark(fx):
    return (255, 128 + fx.ri(128), fx.ri(128))


def smoke_blob(fx, name, pos, rad=2.0, scale=1.0, speed=2, add=False, tint=None, fw=None, fh=None, z=50):
    off = V(fx.r(-rad, rad), fx.r(-rad, rad))
    fx.anim(name, pos + off, angle=fx.r(0, 360), scale=scale, speed=speed, add=add, tint=tint, fw=fw, fh=fh, z=z)


# ====================================================================== orbs with trails
def trail_offset(v, initial, factor, biggest):
    scale = min(biggest, initial + v * factor)
    return scale + 2.0, (factor if initial + v * factor < biggest else 1.0)


def orb_with_trail(fx, t, speed, orb, frames, trail, initial=1.0, factor=.5, biggest=4, time=4, add=False):
    pos = fly(fx, t, speed)
    dist, scale = trail_offset(speed, initial, factor, biggest)
    fx.sprite(F(trail, 11, 7, cyc((0, 1, 2), t, 3) if trail == 'FlameOrbTrail.png' else 0), pos - V(dist, 0),
              sx=scale, z=-1)
    fx.sprite(F(orb, 8 if orb != 'FlameOrb.png' else 16, 8 if orb != 'FlameOrb.png' else 16, cyc(frames, t, time)),
              pos, mode='add' if add else 'n')


@scene('orb', ticks=16)
def _(fx, t):
    orb_with_trail(fx, t, 8, 'MagicOrb.png', (1, 0), 'OrbTrail.png')


@scene('spikeorb', ticks=40)
def _(fx, t):
    orb_with_trail(fx, t, 8 / 1.5, 'SpikeOrb.png', (1, 0), 'SpikeOrbTrail.png')


@scene('sporeshot', ticks=16)
def _(fx, t):
    orb_with_trail(fx, t, 4, 'SporeShot.png', (1, 0), 'SporeShotTrail.png', 3.4, .9, 400)


@scene('flameorb', ticks=32)
def _(fx, t):
    orb_with_trail(fx, t, 8 / 1.5, 'FlameOrb.png', range(8), 'FlameOrbTrail.png', 1.0, .5, 12)


# ====================================================================== simple flyers
@scene('frost_ball', h=48, ticks=48)
def _(fx, t):
    pos = fly(fx, t, 6 * .5)
    fx.sprite(F('FrostBall.png', 8, 8, 1), pos)
    fx.anim('Sparkle%d.png' % (1 + fx.ri(3)), pos + V(fx.r(-4, 4), fx.r(-4, 4)), angle=fx.r(0, 360),
            scale=1.0, speed=2 + fx.ri(3), z=50)


@scene('firebomb', h=48, ticks=40)
def _(fx, t):
    pos = fly(fx, t, 6)
    fx.sprite(F('fire_bolt2.png', 16, 16, cyc((0, 1, 2, 3), t, 4)), pos, mode='add')
    smoke_blob(fx, 'RocketFire1.png', pos, rad=4, speed=2 + fx.ri(3))


@scene('fire_sprite', ticks=48)
def _(fx, t):
    pos = fly(fx, t, 2, lead=10)
    fx.sprite(F('fire_bolt4.png', 16, 18, cyc((0, 1, 2, 3), t, 2)), pos, mode='add')
    for i in range(2):
        d = rot(rot((0, 4 if i % 2 == 0 else -4), 0), (t * 10) % 360)
        fx.px(pos + d, d * .08, (155 + fx.ri(55), 125 + fx.ri(55), 125 + fx.ri(55) if i else 0),
              8 + fx.ri(8), .8 + fx.r(0, .1), add=True)


@scene('meteor_strike', h=64, ticks=32)
def _(fx, t):
    pos = V(1.4 * t, 4 * t + .06 * t * t)
    fx.cam = pos - V(8, 12)
    fx.sprite(F('Meteorite.png', 16, 16, 0), pos, deg=t * 9, z=60)
    smoke_blob(fx, 'GenericBlast6.png', pos, rad=2, speed=2 + fx.ri(3))


@scene('meteor_rain', h=64, ticks=32)
def _(fx, t):
    pos = V(2 * t, 3 * t + .08 * t * t)
    fx.cam = pos - V(8, 10)
    fx.sprite(F('VolcanoShard.png', 32, 32, cyc((1, 2, 3, 4, 5), t, 4)), pos,
              deg=math.degrees(math.atan2(3 + .16 * t, 2)), z=60)
    smoke_blob(fx, 'GenericBlast6.png', pos, rad=2, speed=2 + fx.ri(3))


@scene('lavashot', h=56, ticks=44)
def _(fx, t):
    vy = -1.5 + .12 * (t % 44)
    pos = V(5 * t, 0)
    fx.cam = pos - V(10, -4)
    deg = math.degrees(math.atan2(vy, 5))
    fx.sprite(F('LavaShot.png', 24, 12, cyc(range(4), t, 3)), pos, deg=deg, sx=1.15)
    for _i in range(2):
        v = rot((fx.r(.5, 2), 0), deg + fx.r(-75, 75) + 180)
        fx.px(pos, v, (255, 75 + fx.ri(76), fx.ri(51)), 20 + fx.ri(11), .95)
    if t % 3 == 0:
        smoke_blob(fx, 'RocketFire1.png', pos - V(5, vy), rad=2, speed=3)
    if t % 10 == 0:
        fx.anim('LavaDrop.png', pos + V(0, 2), vel=(2, 1), speed=4, timeout=20, grav=(0, .25), fw=8, fh=8)


@scene('plasma_shot', ticks=48)
def _(fx, t):
    pos = fly(fx, t, 2.2, lead=10)
    fx.sprite(F('MagicMissile.png', 16, 16, 0), pos)
    fx.anim('MissileFire%d.png' % (1 + fx.ri(2)), pos, vel=rot((fx.r(0, .4), 0), fx.r(0, 360)),
            angle=fx.r(0, 360), scale=.5, speed=6, z=50)


@scene('waterbolt', ticks=32)
def _(fx, t):
    pos = fly(fx, t, 4)
    n = cyc(range(4), t, 3)
    fx.sprite(F('WaterBolt.png', 18, 18, n), pos, sx=.9)
    fx.sprite(F('WaterBolt.png', 18, 18, n), pos, sx=.855, mode='add', z=101)
    sparks(fx, pos - V(4, 0), 2, lambda f: (125 + f.ri(40), 125 + f.ri(40), 255), .7, add=True)


@scene('poisonsurge', ticks=40)
def _(fx, t):
    pos = fly(fx, t, 5.5)
    n = cyc(range(4), t, 4)
    fx.sprite(F('PoisonSurge.png', 24, 16, n), pos + V(0, .5))
    fx.sprite(F('PoisonSurge.png', 24, 16, n), pos + V(0, .5), sx=.95, mode='add', z=-.5)
    fx.anim('PoisonSurgeParticle.png', pos, speed=5, add=True, fw=24, fh=16, timeout=30, z=-1)


@scene('hook', w=80, ticks=40, warm=0)
def _(fx, t):
    owner = V(0, 0)
    d = min(t * 5, 62) if t < 30 else max(0, 62 - (t - 30) * 7)
    pos = owner + V(d, 0)
    fx.cam = V(32, 0)
    # the rope quad between the hook and its owner
    line = np.zeros((2, 8, 4), np.float32)
    line[:] = (100 / 255, 100 / 255, 175 / 255, 175 / 255) if False else (.72, .52, .34, 1)
    chain = F('Hook.png', 8, 14, 0)
    if d > 1:
        for x in range(0, int(d), 4):
            fx.quad(line, owner + V(x, -.5), owner + V(min(x + 3, d), -.5), owner + V(x, .5), z=-50)
    fx.sprite(F('Hook.png', 16, 12, 0) if tex.sheet('Hook.png').shape[1] >= 16 else chain, pos, deg=0)


def arrow_like(fx, t, sheet, speed, streak):
    pos = fly(fx, t, speed, lead=16)
    fx.sprite(F(sheet, 48, 16, 0), pos, sx=.33, z=1)
    fx.sprite(F(sheet, 48, 16, 0), pos, sx=.5, mode='add', z=751)
    for i in range(8):
        off = rot((8, 0), 45 * i)
        if t % 8 == 0:
            fx.px(pos + off, -off * .08, streak(fx), 5, .9, add=True)
    for i in range(3):
        d = V(0, 4 if i % 2 == 0 else -4)
        fx.px(pos + d * fx.r(0, .5), -d * .04, streak(fx), 8 + fx.ri(8), .8 + fx.r(0, .1), add=True)


@scene('poisonarrow_rain', ticks=24)
def _(fx, t):
    arrow_like(fx, t, 'PoisonArrow.png', 7, lambda f: (10 + f.ri(25), 125 + f.ri(100), f.ri(60)))


def bolt(fx, t, speed=6):
    pos = fly(fx, t, speed, lead=16)
    fx.sprite(F('BloodBolt.png', 16, 16, 0), pos, mode='add', z=751)
    col = (255, 15 + fx.ri(25), 15 + fx.ri(55))
    for i in range(3):
        fx.anim('BloodBolt.png', pos - V(4 + i * 5, 0), speed=5, add=True, tint=(225 + fx.ri(25), col[2], col[1]),
                fw=16, fh=16, timeout=6 + i, z=10)
    for i in range(2):
        d = V(0, 4 if i else -4)
        fx.px(pos + d * fx.r(0, .6), (0, 0), (180, 20 + fx.ri(30), 30), 5 + fx.ri(5), .9, add=True)


@scene('bloodbolt_rain', ticks=24)
def _(fx, t):
    bolt(fx, t)


@scene('tomeblood', ticks=24)
def _(fx, t):
    bolt(fx, t, 4)


@scene('tomepoison', ticks=24)
def _(fx, t):
    arrow_like(fx, t, 'PoisonArrow.png', 6, lambda f: (10 + f.ri(25), 125 + f.ri(100), f.ri(60)))


@scene('arrow_rain', w=48, h=64, ticks=24)
def _(fx, t):
    im = tex.frame('Arrow.png', 16, 8, 0) if 'arrow.png' in tex.path else F('Impaler.png', 31, 10, 0)
    fx.cam = V(0, 0)
    for x, phase, kind in ((-14, 0, 0), (-2, 9, 1), (10, 4, 2), (18, 15, 3)):
        y = -44 + ((t + phase) % 12) * 8
        fx.sprite(tex.frame('Arrow.png', 16, 8, kind * 2) if 'arrow.png' in tex.path else im, V(x, y), deg=90)


@scene('impaler', ticks=24)
def _(fx, t):
    pos = fly(fx, t, 8.8, lead=14)
    fx.sprite(F('Impaler.png', 31, 10, 0), pos)


@scene('executioner', ticks=48, warm=0)
def _(fx, t):
    pos = V(min(t, 30) * 8 * .6, 0)
    fx.cam = pos + V(max(0, 24 - t) * .4, 0)
    fx.sprite(F('Executioner.png', 48, 24, 0), pos)


@scene('noblelance', ticks=24)
def _(fx, t):
    pos = fly(fx, t, 9, lead=14)
    fx.sprite(F('NobleLance.png', 40, 16, 0), pos, mode='add')
    for i in range(3):
        d = V(-4, 4 * (-1 if i % 2 == 0 else 1))
        fx.px(pos + d * fx.r(0, 1), d * .1, TEAM, 15 + fx.ri(11), .85 + fx.r(0, .1), add=True)


@scene('templarhammer', ticks=40)
def _(fx, t):
    pos = fly(fx, t, 6, lead=12)
    fx.sprite(F('TemplarHammer.png', 32, 16, cyc(range(5), t, 3)), pos)
    for _i in range(2):
        v = rot((fx.r(.3, 1.5), 0), 180 + fx.r(-75, 75))
        fx.px(pos + V(fx.r(0, 8), fx.r(-8, 8)), v, (100 + fx.ri(155), 255, 255), 20 + fx.ri(11), .95)


@scene('smite', w=56, h=64, ticks=32, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    for x, phase in ((-16, 0), (2, 8), (18, 16)):
        a = (t - phase) % 32
        pos = V(x, -44 + a * 5)
        if a < 17:
            fx.sprite(F('TemplarHammer.png', 32, 16, cyc(range(5), t, 3)), pos, deg=90)
            fx.px(pos + V(fx.r(-6, 6), -6), (fx.r(-.5, .5), -1), (100 + fx.ri(155), 255, 255), 20, .95)


@scene('expunger_dummy', ticks=1)
def _(fx, t):
    pass


@scene('sword_cast', w=64, h=64, ticks=56, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    im = F('Expunger.png', 16, 8, 0)
    for i in range(10):
        a = 36 * i + 11
        if t < 40:
            d = rot((0, 3), a)
            pos = d * min(t, 14) * .55 * max(.2, 1 - t / 40)
            turn = math.degrees(math.atan2(d[1], d[0])) if t < 14 else \
                math.degrees(math.atan2(d[1], d[0])) * max(0, 1 - (t - 14) / 12)
            fx.sprite(im, pos, deg=turn)
        else:
            pos = rot((0, 3), a) * 14 * .55 * .2 + V((t - 40) * 9, 0)
            fx.sprite(im, pos)


@scene('crusader', w=80, h=80, ticks=56, warm=0)
def _(fx, t):
    fx.cam = V(0, -8)
    im = F('Crusader.png', 56, 16, 0)
    for i, delay in ((0, 14), (1, 20), (2, 17)):
        x = -26 + 26 * i
        y = -36 if t < delay else min(24, -36 + .9 * (t - delay) ** 2)
        fx.sprite(im, V(x, y), deg=90, z=-30)


@scene('holystrike', w=48, h=96, ticks=56, warm=0)
def _(fx, t):
    fx.cam = V(0, -12)
    im = F('HolyStrike.png', 56, 16, 0)
    y = -48 if t < 20 else min(20, -48 + .7 * (t - 20) ** 2)
    fx.sprite(im, V(0, y), deg=90)
    if t > 30:
        for s in (-1, 1):
            fx.sprite(im, V(s * (6 + (t - 30) * .1), 20), deg=90 - s * 30, sx=.85)
    for _i in range(2):
        fx.px(V(0, y) + V(fx.r(-3, 3), fx.r(-16, 16)), rot((fx.r(.2, 1.2), 0), fx.r(0, 360)), (255, 255, 0), 30, .95)


@scene('celestialcrush', w=80, h=56, ticks=40, warm=0)
def _(fx, t):
    fx.cam = V(0, -4)
    deg = 165 + min(1.0, t / 14) ** 2 * 100
    pivot = V(-4, 6)
    pos = pivot + rot((0, 18), deg)
    fx.sprite(F('CelestialCrush.png', 48, 24, 0), pos, deg=deg + 90 if t < 14 else 0)
    if t == 14:
        for x in range(-12, 13, 4):
            fx.anim('dust.png', pos + V(x, 8), scale=.3 + fx.r(0, .3), speed=2 + fx.ri(3))


@scene('bunker_buster', ticks=40)
def _(fx, t):
    fx.bg = LIGHT
    pos = fly(fx, t, 2.4)
    fx.sprite(F('BunkerBuster.png', 15, 15, cyc(range(14), t, 1)), pos)
    fx.px(pos, rot((fx.r(.1, .8), 0), fx.r(0, 360)), (10, 5, 5), 60, .95)


@scene('boulder_throw', h=40, ticks=48)
def _(fx, t):
    pos = fly(fx, t, 3)
    name = 'Boulder.png' if 'boulder.png' in tex.path else 'Meteorite.png'
    fx.sprite(F(name, 16, 16, 0), pos, deg=t * 12)


@scene('nova', w=80, h=64, ticks=48)
def _(fx, t):
    pos = fly(fx, t, 2)
    fx.sprite(F('nova_shine.png', 150, 150, 0), pos, deg=t, sx=.22, mode='add', z=-100)
    fx.sprite(F('nova_star.png', 128, 128, 1 + (max(0, t) % 14)), pos, sx=.2)


@scene('dmine_dummy', ticks=1)
def _(fx, t):
    pass


@scene('polarity', w=64, h=48, ticks=48, warm=10)
def _(fx, t):
    fx.cam = V(0, 0)
    shard = F('Shard.png', 7, 12, 0)
    for i in range(5):
        p = V(-30 + ((t * 2.5 + i * 13) % 68), (i - 2) * 7 + 2 * math.sin(t * .2 + i))
        fx.sprite(shard, p, deg=90, mode='add')
        fx.px(p - V(4, 0), (-.4, 0), TEAM, 10, .97)


@scene('crystallize', w=48, h=48, ticks=60)
def _(fx, t):
    fx.cam = V(0, 0)
    shard = F('Shard.png', 7, 12, 0)
    for i in range(6):
        a = t * 6 + i * 60
        p = rot((16, 0), a)
        fx.sprite(shard, p, mode='add', z=-1)
        if (t + i) % 6 == 0:
            fx.px(p, (0, -.2), TEAM, 14, .97)


@scene('dmine', w=64, h=40, ticks=48, warm=0)
def _(fx, t):
    fx.cam = V(0, -4)
    fx.sprite(F('dmine.png', 12, 8, 0), V(0, 6), off=(0, -3), sx=.75, mode='add')
    if t % 9 == 6:
        fx.anim('small_boom.png', V(0, 0), angle=fx.r(0, 360), speed=1, z=150)
    if t % 9 == 6:
        for _i in range(3):
            fx.anim('caster_disruption.png', V(fx.r(-20, 20), fx.r(-18, 8)), angle=fx.r(0, 360), scale=.8, speed=1)


@scene('spikenut_dummy', ticks=1)
def _(fx, t):
    pass


@scene('stone_spikes', w=80, h=32, ticks=56, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    for i in range(9):
        born = i * 3
        if t >= born:
            age = t - born
            x = -34 + i * 8.5
            fx.sprite(F('StoneSpike.png', 8, 8, (i * 3) % 4), V(x, 8), off=(0, 5 - min(5, age)), flip=i % 2 == 0)
            if age == 1:
                for _k in range(5):
                    fx.px(V(x, 8), (fx.r(-1.5, 1.5), fx.r(-2.5, -.5)), (140 + fx.ri(30),) * 3, 18, .97, (0, .2))


@scene('vinewaver', w=72, h=40, ticks=48)
def _(fx, t):
    def at(k):
        return V(k * 4, 7 * math.sin(k * .45))
    pos = at(t)
    fx.cam = V(pos[0] - 14, 0)
    slope = math.degrees(math.atan2(7 * .45 * math.cos(t * .45), 4))
    n = cyc(range(3), t, 3)
    fx.sprite(F('VineWaver.png', 8, 8, n), pos, deg=slope, z=501)
    if t % 2 == 0:
        fx.anim('VineWaver.png', pos, angle=slope, frame=n, fw=8, fh=8, timeout=30, z=2)
    for _i in range(2):
        fx.px(pos, rot((fx.r(0, .5), 0), fx.r(0, 360)), (0, 75 + fx.ri(125), 0), 30 + fx.ri(10), .95)


@scene('foresttunerain', w=64, h=56, ticks=48)
def _(fx, t):
    fx.cam = V(0, 0)
    for i in range(5):
        a = (t + i * 9) % 45
        p = V(-28 + i * 13 + 8 * math.sin(a * .2 + i), -34 + a * 1.6)
        fx.sprite(F('Leaf.png', 8, 8, cyc(range(6), t + i * 3, 4)), p, flip=i % 2 == 0)
        if a % 3 == 0:
            fx.anim('Leaf.png', p - V(0, 2), angle=180, scale=.5, speed=2, add=True, fw=8, fh=8, z=1)


@scene('iciclerain', w=64, h=48, ticks=48)
def _(fx, t):
    fx.cam = V(0, 0)
    for i in range(3):
        a = (t + i * 16) % 24
        p = V(-34 + a * 4, -12 + i * 12)
        fx.sprite(F('Icicle.png', 12, 36, 0) if tex.sheet('Icicle.png').shape[0] == 36 else F('Icicle.png', 16, 48, 0),
                  p, deg=90, sx=.7, mode='add')
        sparks(fx, p - V(11, 0), 1, lambda f: (75, 100 + f.ri(100), 225 + f.ri(30)), .4, (10, 20), .985, True)


@scene('fiery_star', w=72, h=40, ticks=48)
def _(fx, t):
    k = max(-20, t)
    base = V(5 * k, 0)
    fx.cam = base - V(14, 0)
    pos = base + V(0, 8 * math.sin(k * .25))
    fx.sprite(F('spriteback_alpha.png', 26, 30, 0) if tex.sheet('spriteback_alpha.png').shape[1] == 26
              else F('spriteback_alpha.png'), pos, deg=t * 6, sx=.6, mode='add', z=1)
    fx.sprite(F('FieryStar.png', 13, 15, 0), pos, deg=-t * 6, sx=.75, z=2)
    for i in range(-2, 3):
        fx.px(pos + V(-3, i * 1.6), (-1.0, 0), (255, 225 + fx.ri(30), 50 + fx.ri(50)), 8 + fx.ri(5), .9)


@scene('magicarrows', w=72, h=44, ticks=32)
def _(fx, t):
    k = t
    pos = V(6 * k, 5 * math.sin(k * .2))
    fx.cam = V(6 * k - 14, 0)
    deg = 90 + math.degrees(math.atan2(math.cos(k * .2), 6))
    fx.sprite(F('MagicArrows.png', 8, 8, 0), pos, deg=deg)
    sparks(fx, pos - V(7, 0), 6, (255, 255, 255), .5, (10, 20), .9)


@scene('epicorbmain', w=64, h=48, ticks=48)
def _(fx, t):
    pos = fly(fx, t, 4 * (1.5 - .525), lead=8)
    fx.sprite(F('EpicOrb.png', 8, 8, cyc((1, 0), t, 4)), pos, sx=1)
    for i in range(3):
        fx.sprite(F('EpicOrb.png', 8, 8, cyc((1, 0), t + i, 4)), pos + rot((10, 0), t * 9 + i * 120), sx=.5)


@scene('fireorbs', w=56, h=56, ticks=60, warm=30)
def _(fx, t):
    fx.cam = V(0, 0)
    for i in range(3):
        a = t * 6 + i * 120
        d = 18 + 4 * math.sin(math.radians(t * 6 * 2 + i * 90))
        p = rot((d, 0), a)
        fx.sprite(F('FireOrbs.png', 26, 26, cyc(range(4), t + i, 3)), p, sx=.75)
        for k in range(1, 4):
            fx.px(rot((d, 0), a - k * 5), (0, 0), (180 + fx.ri(40), 180 + fx.ri(50), fx.ri(175)), 1 + k * 2, .95)


@scene('nemesis', w=96, h=64, S=2, ticks=60, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    sword = F('Nemesis.png', 16, 16, cyc((0, 1), t, 15))
    if t > 5:
        for i in range(7):
            born = 6 + i * 3
            if t >= born:
                a = t - born
                x = -36 + i * 12
                p = V(x, -18 + max(0, a - 8) * 4)
                h, w = sword.shape[:2]
                fx.sprite(sword, p, deg=90 if a > 8 else 90 - (8 - a) * 12, alpha=min(1.0, a / 5), z=-6)


@scene('lynch', w=112, h=112, S=1.5, ticks=80, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    n = min(15, t // 3)
    fx.sprite(F('Lynch.png', 64, 64, n), V(0, 0))
    fx.sprite(F('Lynch.png', 64, 64, min(15, n + 1)), V(0, 0), z=-2)
    if t % 2 == 0:
        for i in range(4):
            p = rot((0, -16), i * 90)
            g = 100 + fx.ri(100)
            fx.px(p, rot((fx.r(0, .4), 0), fx.r(0, 360)), (g, g, g), 25, .95 + fx.r(0, .005), add=True)
    if t >= 48:
        for i in range(4):
            born = 48 + i * 3
            if t >= born:
                start = rot((0, -48), i * 90)
                d = -start / 48
                age = t - born
                p = start + d * max(0, age - 8) * 6
                fx.sprite(F('Expunger.png', 16, 8, 0), p, deg=math.degrees(math.atan2(d[1], d[0])))


@scene('bladed_shell', w=64, h=56, ticks=48, warm=20)
def _(fx, t):
    fx.cam = V(0, 0)
    fx.sprite(F('Knife.png', 13, 4, 0), V(0, 0), alpha=0)
    body = os.path.join(IMG, 'c_swordcaster.png')
    knife = F('Knife.png', 13, 4, 0)
    r = (t * 10) % 360
    p = rot((12, 0), r)
    fx.sprite(knife, p, deg=r + 180, flip=True)
    p2 = rot((24, 0), -r)
    fx.sprite(knife, p2, deg=-r + 180)
    for q in (p, p2):
        fx.px(q, (fx.r(-.5, .5), fx.r(-.5, .5)), (255, 225, 225), fx.ri(30), .75, (0, -.1))


@scene('flame_slash', w=112, h=80, S=1.5, ticks=40, warm=0)
def _(fx, t):
    fx.cam = V(14, 0)
    if t < 12:
        a = -60 + t * 10
        fx.sprite(F('floating_flame_sword.png', 32, 32, min(8, t // 2)), rot((18, 0), a), deg=a + 45)
    else:
        n = (t - 12) // 2
        if n < 14:
            fx.sprite(F('fire_slash_effect.png', 100, 45, n), V(24, 0), sx=1.05)
        if t < 18:
            for _k in range(8):
                fx.px(rot((fx.r(10, 50), 0), fx.r(-25, 25)), (fx.r(0, 2), fx.r(-.5, .5)), (255, 255, 0),
                      fx.ri(60), .95)


@scene('faithglaive', w=72, h=56, ticks=40, warm=0)
def _(fx, t):
    fx.cam = V(10, 0)
    a = -15 + min(105, .5 * t * t * .8)
    fx.sprite(F('FaithGlaive.png', 32, 32, 0), rot((20, 0), a - 45), deg=a - 0, sx=1.25, z=510)


@scene('parry', w=80, h=56, ticks=24, warm=0)
def _(fx, t):
    fx.cam = V(10, 0)
    if t == 2:
        fx.anim('Shockwave90deg.png', V(24, 0), angle=45, scale=.25, speed=2, fw=128, fh=128)
        fx.anim('Flash2.png', V(24, 0), angle=fx.r(0, 360), speed=3, fw=32, fh=32)
        fx.anim('Shockwave2.png', V(24, 0), angle=fx.r(0, 360), scale=.25, speed=2, fw=128, fh=128, z=-10)


@scene('counter_spell', w=176, h=128, S=1, ticks=32, warm=0)
def _(fx, t):
    fx.cam = V(20, 0)
    if t == 2:
        fx.anim('Shockwave90deg.png', V(0, 0), angle=45, scale=1.0, speed=2, fw=128, fh=128)


@scene('airhorn', w=160, h=112, S=1, ticks=32, warm=0)
def _(fx, t):
    fx.cam = V(40, 0)
    if t in (2, 6, 10):
        fx.anim('Shockwave90deg.png', V((t - 2) * 3, 0), angle=45, scale=.9, speed=2, fw=128, fh=128)


@scene('emergencyteleport', w=80, h=80, ticks=30, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    if t == 2:
        fx.anim('Flash3.png', V(0, 0), angle=fx.r(0, 360), speed=3, fw=73, fh=73)
        sparks(fx, V(0, 0), 40, (120, 255, 160), 2.5, (15, 35), .93, True)


@scene('teleport', w=96, h=32, ticks=40, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    if t == 4:
        for step in range(0, 80, 8):
            for _k in range(5):
                v = rot((fx.r(0, 1), 0), fx.r(0, 360)) + V(4, 0) * .25
                fx.px(V(-40 + step, 0), v, (180 + fx.ri(40), 0, 255), 10 + fx.ri(20), .95)
        fx.anim('Flash3.png', V(-40, 0), angle=fx.r(0, 360), scale=.5, speed=3, fw=73, fh=73)


# ====================================================================== effect missiles
def effect_missile(sid, frame, trail):
    @scene(sid, ticks=40)
    def _(fx, t, frame=frame, trail=trail):
        pos = fly(fx, t, 4)
        fx.sprite(F('new_EffectMissile.png', 8, 6, frame), pos)
        g = 255 - fx.ri(128)
        colour = {'ally': (g, g, g), 'enemy': (g, g, 0), 'purple': (180, 75, 255)}[trail]
        fx.px(pos, rot((fx.r(0, .5), 0), fx.r(0, 360)), colour, 40 + fx.ri(20), .95, z=200)


for _sid, _frame, _trail in (('haste', 0, 'ally'), ('slow', 1, 'enemy'), ('heal', 2, 'ally'), ('revive', 3, 'ally'),
                             ('mana_transfer', 4, 'ally'), ('airblast_shield', 5, 'ally'), ('fire_ward', 6, 'ally'),
                             ('unholy_resurrection', 7, 'ally'), ('regen', 8, 'ally'), ('manaburn', 9, 'purple'),
                             ('healblocker', 0, 'enemy'), ('sealofwisdom', 11, 'ally'), ('knight_revive', 3, 'ally'),
                             ('silence', 13, 'purple'), ('fear', 12, 'purple'), ('demonicpact', 14, 'ally'),
                             ('dmg_connection', 3, 'ally'), ('majestyglyph', 10, 'ally')):
    effect_missile(_sid, _frame, _trail)


# bee.as: eight of them leave in a fan, 3 degrees apart, at 5 px a tick
@scene("nature's helpers", w=96, h=48, ticks=28, warm=0)
def _(fx, t):
    for i in range(8):
        fly(fx, t, 5)
        fx.sprite(F('bee.png', 8, 4, 0), rot((t * 5, 0), -10 + 3 * i), deg=-10 + 3 * i)


# ====================================================================== wards and auras on a caster
def body(fx, name, z=0):
    from PIL import Image
    im = Image.open(os.path.join(IMG, 'c_%s.png' % name)).convert('RGBA')
    im = im.resize((im.width // 3, im.height // 3), Image.NEAREST)
    fx.sprite(np.asarray(im, np.float32) / 255, V(0, 0), z=z)


@scene('waterbarrier', w=96, h=96, ticks=60)
def _(fx, t):
    fx.cam = V(0, 0)
    body(fx, 'shaman')
    fx.sprite(F('WaterBarrier.png', 64, 64, 0), V(0, 0), deg=t * 2, sx=1.33, mode='light', alpha=.55, z=565)


@scene('sidewind', w=96, h=40, ticks=40, warm=10)
def _(fx, t):
    k = t % 40
    pos = V(5 * t, 0)
    fx.cam = pos - V(22, 0)
    if t % 2 == 0:
        fx.anim('afterimages.png', pos + V(3, -2), frame=(t // 2) % 6, fw=32, fh=32, add=True, timeout=12, z=-10)


@scene('voltage_field', w=64, h=64, ticks=48)
def _(fx, t):
    fx.cam = V(0, 0)
    body(fx, 'entropist')
    fx.sprite(F('active_sphere.png', 128, 128, max(0, t)), V(0, 0), sx=.15 * 2.2, mode='add', z=5)
    for _i in range(3):
        a = fx.r(0, 360)
        fx.px(rot((fx.r(10, 24), 0), a), (fx.r(-.5, .5), fx.r(-.5, .5)), (255, 225, 225), fx.ri(30), .75, (0, -.1))


@scene('damageaura', w=200, h=200, S=1, ticks=48, warm=30)
def _(fx, t):
    fx.cam = V(0, 0)
    body(fx, 'priest')
    for i in range(0, 120):
        a = i * 3 + t * .5
        fx.dot(rot((96, 0), a), (255, 25, 25), alpha=1.0)


def character_particles(sid, name, colour, n=3, up=-.3):
    @scene(sid, w=48, h=48, ticks=48)
    def _(fx, t):
        fx.cam = V(0, 0)
        body(fx, name)
        for _i in range(n):
            fx.px(V(fx.r(-12, 12), fx.r(-10, 10)), (0, up), colour(fx), 12 + fx.ri(10), .97, add=True)


character_particles('darkritual', 'warlock', lambda f: (155 + f.ri(100), f.ri(27), f.ri(55)), 6)


@scene('plague', w=80, h=64, ticks=48, warm=30)
def _(fx, t):
    fx.cam = V(0, 0)
    body(fx, 'warlock')
    if t % 2 == 0:
        fx.anim('GenericSmoke%d.png' % (1 + fx.ri(2)) if 'genericsmoke1.png' in tex.path else 'GenericSmoke2.png',
                V(fx.r(-20, 20), fx.r(-14, 14)), vel=rot((fx.r(0, .5), 0), fx.r(0, 360)), angle=fx.r(0, 360),
                speed=4, add=True, tint=(80, 255, 90), damping=.925, z=20)


# ====================================================================== circles
def circle_scene(sid, w, S, draw):
    @scene(sid, w=w, h=w, S=S, ticks=60, warm=40)
    def _(fx, t):
        fx.cam = V(0, 0)
        draw(fx, t)


def arcane(fx, t, sheet='arcane_circle.png'):
    fx.sprite(F('team_color_circle.png', 100, 100, 0), V(0, 0), sx=1.562 * 1.4, mode='light', alpha=.5, z=-2)
    fx.sprite(F('Arcane_Scythes.png', 124, 124, 11), V(0, 0), deg=-t * 1, sx=1.4, z=-1)
    fx.sprite(F(sheet, 124, 124, 11), V(0, 0), deg=t * 1, sx=1.4, z=0)


circle_scene('arcane_circle', 176, 1, arcane)


def bless(fx, t):
    fx.sprite(F('team_color_circle.png', 100, 100, 0), V(0, 0), sx=1.562 * 1.165, mode='light', alpha=.5, z=-3)
    for i, deg in enumerate((t * 1.0, -t * .5, t * .25, t * .25)):
        fx.sprite(F('BlessCircleEdge.png', 124, 124, i), V(0, 0), deg=deg, sx=1.15, z=-1 + i * .01)
    if t % 10 == 0:
        for _i in range(6):
            fx.px(rot((fx.r(0, 80), 0), fx.r(0, 360)), (0, -.15), (200 + fx.ri(55), fx.ri(80), 255), 75, .99)


circle_scene('blesscircle', 176, 1, bless)


def drain(fx, t):
    fx.sprite(F('team_color_circle.png', 100, 100, 0), V(0, 0), sx=1.45, mode='light', alpha=.5, z=-1)
    fx.sprite(F('mana_drain_circle1.png', 153, 153, 3), V(0, 0), deg=t, z=0)
    fx.sprite(F('mana_drain_circle2.png', 153, 153, 3), V(0, 0), deg=-2 * t, z=1)
    for _i in range(3):
        p = rot((fx.r(0, 70), 0), fx.r(0, 360))
        fx.px(p, -p * .008, (100 + fx.ri(85), fx.ri(80), 200 + fx.ri(55)), 60, .99)


circle_scene('mana_drain_circle', 168, 1, drain)


def flame(fx, t):
    fx.sprite(F('FlameCircle.png', 200, 200, 11), V(0, 0), deg=t * 3, mode='add', sx=1.0)
    for i in range(2):
        fx.sprite(F('flameCircleLayers.png', 200, 200, i), V(0, 0), deg=t * (3 - i * 2) + i * 97, mode='add', z=55 + i)
    gt = t + 100
    origin = rot((math.sin(gt * .1) * 8, 0), (gt * 2.0) % 360)
    for _i in range(20):
        v = rot((2.5 * (1 + fx.r(0, 1)), 0), fx.r(0, 360))
        fx.px(origin, v, (5 + fx.ri(75), 25 + fx.ri(55), 200 + fx.ri(55)), 30 + fx.ri(10), .95, add=True, z=205)


circle_scene('flamecircle', 208, 1, flame)


@scene('divineshield', w=200, h=200, S=1, ticks=60, warm=20)
def _(fx, t):
    fx.cam = V(0, 0)
    fx.sprite(F('divine_shield.png', 128, 128, 0), V(0, 0), deg=t * .25, sx=1.4, mode='add', z=888)
    for _i in range(4):
        a = fx.r(0, 360)
        p = rot((80, 0), a)
        fx.px(p, rot((-.6, 0), a), (255, 200 + fx.ri(55), fx.ri(128)), 30 + fx.ri(20), .9 + fx.r(0, .033))


@scene('warp_field', w=176, h=176, S=1, ticks=60, warm=30)
def _(fx, t):
    fx.cam = V(0, 0)
    n = 8 + (max(0, t) // 6) % 2
    scale = 1.25
    fx.sprite(F('WarpFieldInner.png', 128, 128, n), V(0, 0), sx=scale, mode='shadow', z=-5)
    fx.sprite(F('WarpField.png', 128, 128, n), V(0, 0), sx=scale, mode='add')
    radius = 64 * scale
    for i in range(25):
        a = 360 / 25 * i
        fx.sprite(F('WarpSymbols.png', 8, 8, i % 10), rot((0, -radius + 7), a), deg=a, sx=1.5, z=-1)
    if t % 3 == 0:
        fx.px(rot((radius - 6, 0), fx.r(0, 360)), (fx.r(-.3, .3), fx.r(-.3, .3)), (200, fx.ri(60), 255),
              60 + fx.ri(30), .99)


@scene('polarityfield', w=112, h=112, S=1.5, ticks=60, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    fx.sprite(F('PolarityField.png', 38, 38, cyc(range(6), t, 3)), V(0, 0), deg=t * 2)
    orb = F('PolarityProjectile.png', 8, 8, cyc(range(16), t, 2))
    for i in range(3):
        born = i * 10
        if t >= born:
            n = 4 + i * 2
            dist = min(14 + i * 14, (t - born) * 2)
            clock = 1 if i % 2 == 0 else -1
            for k in range(n):
                p = rot((dist, 0), clock * (360 / n * k + t * 2))
                fx.sprite(orb, p, sx=1.25)
    if t % 30 == 0:
        fx.anim('Implosion2.png', V(0, 0), angle=fx.r(0, 360), speed=2, add=True, tint=(155, 55, 155),
                fw=80, fh=80)


# ====================================================================== fields, walls, platforms
def wall(sid, sheet, fw, additive, vertical=True, w=48, h=80):
    @scene(sid, w=w, h=h, ticks=48)
    def _(fx, t):
        fx.cam = V(0, 0)
        fx.sprite(F(sheet, fw, 8, 0), V(0, 0), deg=90 if vertical else 0, mode='add' if additive else 'n')
        for side in (1, -1):
            if fx.ri(2) == 0:
                p = V(0, fx.r(-fw / 2, fw / 2))
                fx.px(p, rot((fx.r(.2, 1), 0), (0 if side > 0 else 180) + fx.r(-45, 45)), TEAM, 10 + fx.ri(30), .97,
                      add=side > 0)


wall('magic_barrier', 'MagicBarrier.png', 64, True)
wall('no_teleport_barrier', 'TeleBarrier.png', 64, True)
wall('rock_wall', 'RockWall.png', 28, False, h=48)


@scene('magicplatform', w=128, h=64, S=1.5, ticks=48, warm=20)
def _(fx, t):
    fx.cam = V(0, 0)
    y = 3 * math.sin(t * 2 * math.pi / 48)
    pos = V(0, y)
    fx.sprite(F('MagicPlatform.png', 112, 112, 0), pos + V(0, -2), z=5)
    if t % 4 == 0:
        fx.anim('MagicPlatform.png', pos + V(0, -2), frame=0, fw=112, fh=112, add=True, timeout=15, z=1)


def standing(sid, sheet, fw, fh, frames, time, w=48, h=48, off=(0, 0), extra=None):
    @scene(sid, w=w, h=h, ticks=60, warm=30)
    def _(fx, t):
        fx.cam = V(0, 0)
        fx.sprite(F(sheet, fw, fh, cyc(frames, t, time)), V(0, 0) + V(*off))
        if extra:
            extra(fx, t)


def fire_totem_fx(fx, t):
    if t % 5 == 0:
        for _i in range(2):
            fx.px(V(fx.r(-2, 2), -14), (fx.r(-.3, .3), fx.r(-.6, 0)), (255, 75 + fx.ri(125), fx.ri(55)),
                  15 + fx.ri(20), .95, (0, .01))
    k = t % 40
    p = V(4 + k * 3, -14 - 12 * math.sin(k / 40 * math.pi))
    fx.sprite(F('fire_bolt2.png', 16, 16, cyc(range(4), t, 4)), p, mode='add')


standing('firetotem', 'firetotem.png', 16, 32, range(6), 4, w=96, h=56, extra=fire_totem_fx)


def water_totem_fx(fx, t):
    for i in range(5):
        a = t * 5 + i * 72
        p = V(14 * math.cos(math.radians(a)), -12 + 4 * math.sin(math.radians(a)))
        fx.sprite(F('watertotem.png', 4, 4, 0) * np.array((1, 1, 1, 0), np.float32), p)
        fx.dot(p, (170, 200, 255), z=1 if math.sin(math.radians(a)) > 0 else -1)
        fx.dot(p + V(1, 0), (120, 160, 255), z=1 if math.sin(math.radians(a)) > 0 else -1)
        fx.dot(p + V(0, 1), (120, 160, 255), z=1 if math.sin(math.radians(a)) > 0 else -1)
    if t % 4 == 0:
        fx.px(V(fx.r(-3, 3), -16), (fx.r(-.3, .3), fx.r(-.3, .3)), (170 + fx.ri(30), 200 + fx.ri(30), 255),
              20 + fx.ri(15), .99, (0, .01))


standing('watertotem', 'watertotem.png', 16, 32, (0,), 4, extra=water_totem_fx)


@scene('earthtotem', w=64, h=56, ticks=60, warm=10)
def _(fx, t):
    fx.cam = V(0, -4)
    gems = []
    for i in range(3):
        r = rot((0, -8), i * 120) + V(0, -2)
        fin = rot(r - V(0, -20), t * 2) + V(0, -20)
        gems.append((V(fin[0] * 1.25, fin[1] * .33 - 11), 20 if fin[1] > -16 else -5, i))
    for p, z, i in gems:
        fx.sprite(F('gems.png', 10, 8, i), p, z=z)
    fx.sprite(F('earthtotem.png', 24, 32, 0), V(0, 0))
    for i in range(1, 4):
        for s in (-1, 1):
            if t > i * 6:
                fx.sprite(F('earthsegment.png', 8, 8, 1 if i < 3 else 2), V(s * i * 8, 12), flip=s < 0, z=-15)


@scene('flowerpad', w=64, h=48, ticks=60, warm=0)
def _(fx, t):
    fx.cam = V(0, -4)
    n = 0
    if 30 <= t < 42:
        n = (2, 1, 0)[(t - 30) // 4]
    fx.sprite(F('FlowerPad.png', 48, 32, n), V(0, 0), off=(0, -7 + max(0, min(16, 16 * (1 - t / 10)))))
    if t == 30:
        for _i in range(30):
            fx.px(V(fx.r(-3, 3), -8), (fx.r(-1.5, 1.5), fx.r(-3, -.5)),
                  (200 + fx.ri(55), 25 + fx.ri(55), 155 + fx.ri(100)), 30 + fx.ri(30), .93, (0, .02))


@scene('mushroom', w=48, h=40, ticks=48)
def _(fx, t):
    fx.cam = V(0, -5)
    fx.sprite(F('mushroom.png', 16, 22, cyc(range(6), t, 3)), V(0, 0), off=(0, -7), sx=1)


@scene('vinetrap', w=56, h=40, ticks=48, warm=10)
def _(fx, t):
    fx.cam = V(0, -8)
    fx.sprite(F('VineTrapBack.png', 32, 16, min(4, max(0, t) // 6)), V(0, 0), off=(0, -8), z=-5)
    fx.sprite(F('VineTrap.png', 32, 16, min(4, max(0, t) // 6)), V(0, 0), off=(0, -8))
    fx.px(V(fx.r(-14, 14), -8 + fx.r(-6, 6)), (fx.r(-.5, .5), -.25 - fx.r(0, .5)), (65 + fx.ri(65), 175, 0), 15, 1)


@scene('moss', w=64, h=40, ticks=60, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    for i in range(7):
        born = abs(i - 3) * 8
        if t >= born:
            a = t - born
            n = min(3, a // 4) + (0 if i % 2 else 8)
            if i in (1, 4) and a > 24:
                n = 4 + i % 4
            fx.sprite(F('Moss.png', 10, 8, n), V(-24 + i * 8, 6), sx=1.05, flip=i % 3 == 0)
    if t % 8 == 0 and t > 20:
        fx.anim('MossParticle.png', V(fx.r(-22, 22), 2), vel=(fx.r(-.3, .3), -1), speed=8 + fx.ri(3),
                grav=(0, .04), damping=.95, fw=4, fh=4, timeout=60)


def plant(fx, t):
    n = min(38, t)
    for i in range(6):
        fx.sprite(F('plant_aura2.png', 10, 18, n), V(-20 + i * 8, 0),
                  z=i)
        if i % 2 == 0:
            fx.sprite(F('Flowers.png', 16, 16, 4 + i % 3), V(-20 + i * 8, 7), z=-1)
    if t % 3 == 0:
        a = fx.r(0, 360)
        fx.px(rot((30, 0), a) * V(1, .5), (0, -.3), (fx.ri(191), 255, fx.ri(191)), 30, .97)


@scene('healing_plant', w=80, h=56, ticks=80, warm=0)
def _(fx, t):
    fx.cam = V(0, -6)
    if t < 20:
        pos = V(-34 + t * 1.7, -20 + t)
        fx.sprite(F('heal_particle_animated.png', 32, 32, cyc(range(7), t, 4)), pos, deg=30)
        fx.anim('MissileFire%d.png' % (1 + fx.ri(2)), pos, angle=fx.r(0, 360), scale=.5, speed=4)
    else:
        plant(fx, t - 20)


@scene('tophat', w=80, h=56, ticks=60, warm=20)
def _(fx, t):
    fx.cam = V(0, 0)
    k = t * .075 * 2
    pos = V(14 * math.sin(k), -8 + 3 * math.cos(k * 2))
    shooting = t % 15 < 8
    fx.sprite(F('Tophat.png', 48, 32, (3, 4, 0)[(t % 15) // 3 % 3] if shooting else cyc((0, 1, 2, 1), t, 4)), pos,
              deg=180, flip=True)
    if t % 3 == 0:
        fx.anim('TophatParticle.png', pos - V(0, 8), angle=180, scale=.75, speed=2, add=True, fw=48, fh=48, z=-1)
    for i in range(2):
        a = (t + i * 17) % 34
        fx.sprite(F('heal_orb_particle.png', 32, 32, cyc(range(7), t, 3)),
                  pos + V((i * 2 - 1) * a * .8, a * .5), mode='add', sx=.8)


@scene('corruptionshard', w=64, h=48, ticks=60, warm=20)
def _(fx, t):
    fx.cam = V(0, 0)
    n = cyc(range(7), t, 4)
    pos = V(0, 2 * math.sin(t * .2))
    fx.sprite(F('CorruptionShard.png', 32, 32, n), pos)
    if n == 2:
        for i in range(20):
            a = fx.r(0, 360)
            fx.px(pos + rot((4 + fx.ri(12), 0), a), rot((fx.r(.1, .6), 0), a),
                  (255, 200 + fx.ri(55), 80 + fx.ri(120), fx.ri(55))[1:], 20 + fx.ri(15), .95, (0, .01))


@scene('black_hole', w=128, h=96, S=1.5, ticks=60, warm=40)
def _(fx, t):
    fx.cam = V(0, 0)
    fx.bg = LIGHT
    fx.sprite(F('BlackHole.png', 96, 96, 0), V(0, 0), deg=t * 8, sx=.5, mode='sub')
    if t % 6 == 0:
        a = fx.ri(360)
        p = rot((44, 0), a)
        v = rot((-1, 0), a + 60) * 1.6
        fx.anim('BlackStreak1.png', p, vel=v, angle=math.degrees(math.atan2(v[1], v[0])), speed=4, fw=16, fh=16,
                timeout=32)
    for _i in range(2):
        a = fx.r(0, 360)
        g = 150 + fx.ri(100)
        fx.px(rot((fx.r(20, 48), 0), a), rot((-.8, 0), a), (g, g, g), 40 + fx.ri(20), .95)


@scene('singularity', w=112, h=112, S=1.5, ticks=72, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    if t < 56:
        scale = .25 * (1.15 ** min(10, t)) * (.99875 ** max(0, t - 10))
        speed = 1 + t / 20
        for i, (n, k, z) in enumerate(((4, 3.0, 0), (5, 2.0, -99.95), (6, 1.25, -99.75), (7, .75, -99.5))):
            fx.sprite(F('Singularity.png', 64, 64, n), V(0, 0), deg=t * k * speed, sx=min(1.0, scale), z=z)
        if t % 3 == 0:
            smoke_blob(fx, 'GenericBlast6.png', V(fx.r(-16, 16), fx.r(-16, 16)), rad=2, speed=3)
    else:
        fx.sprite(F('Singularity.png', 64, 64, min(3, (t - 56) // 3)), V(0, 0), sx=1.75)
        if t == 56:
            for _i in range(14):
                smoke_blob(fx, 'GenericBlast5.png', V(fx.r(-40, 40), fx.r(-40, 40)), rad=4, speed=3, add=True,
                           fw=32, fh=32)


@scene('negatisphere', w=64, h=64, ticks=60, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    n = 1 + max(0, t) % 20
    for i in range(2):
        p = rot((0, -16), i * 180 + t * 5)
        fx.sprite(F('Sprite-0001.png', 32, 32, n), p)


@scene('balllightning', w=96, h=72, ticks=60, warm=20)
def _(fx, t):
    pos = V(1.6 * t, 0)
    fx.cam = pos - V(6, 0)
    n = cyc(range(4), t, 3)
    fx.sprite(F('BallLightning.png', 54, 54, n), pos, deg=37 - 3 * t, sx=.5)
    fx.sprite(F('BallLightning.png', 54, 54, n), pos, deg=191 + 3 * t, sx=.5, mode='add', z=1)
    if t % 3 == 0:
        fx.anim('ElectricBlob.png', pos + rot((fx.r(8, 24), 0), fx.r(0, 360)), angle=fx.r(0, 360), speed=1, add=True,
                timeout=8, fw=16, fh=16, z=1.03)
    sparks(fx, pos, 1, lambda f: (155 + f.ri(100), 155 + f.ri(100), 255), 1.2, add=True)


@scene('force_of_nature', w=80, h=56, ticks=56, warm=20)
def _(fx, t):
    pos = V(3 * t, 0)
    fx.cam = pos - V(10, 0)
    fx.sprite(F('ForceOfNature.png', 24, 24, cyc((0, 1), t, 2)), pos)
    for _i in range(6):
        p = pos + rot((fx.r(0, 14), 0), fx.r(0, 360))
        fx.px(p, (p - pos) * -.03, (0, 255, 0), 30, .95)
    if t % 4 == 0:
        fx.anim('GreenBlob.png', pos + rot((fx.r(10, 24), 0), fx.r(0, 360)), angle=fx.r(0, 360), scale=.5, speed=3,
                fw=16, fh=16)


@scene('disruption_wave', w=112, h=80, S=1.5, ticks=56, warm=0)
def _(fx, t):
    fx.cam = V(16, 0)
    if t < 26:
        if t % 8 == 0:
            for _i in range(2):
                fx.anim('caster_disruption.png', V(fx.r(-14, 14), fx.r(-14, 14)), angle=fx.r(0, 360), speed=1)
    elif t < 44 and t % 2 == 0:
        x = (t - 26) * 4
        for _i in range(3):
            p = V(x + fx.r(-12, 12), fx.r(-22, 22))
            fx.anim('caster_disruption.png', p, angle=fx.r(0, 360), scale=.8, speed=1)
        fx.anim('small_boom.png', V(x, fx.r(-14, 14)), angle=fx.r(0, 360), speed=1)


@scene('massfreeze', w=64, h=56, ticks=60, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    body(fx, 'knight')
    if t > 6:
        s = (8 + 12) / 16 * .5 * 2.4
        fx.sprite(F('IcePrison.png', 16, 16, 0), V(0, 0), sx=s, mode='light', alpha=.8, z=200)
    if t < 30 and t % 2 == 0:
        fx.anim('Sparkle%d.png' % (1 + fx.ri(3)), V(fx.r(-16, 16), fx.r(-16, 16)), angle=fx.r(0, 360), speed=3, z=500)


@scene('frost_spirit', w=72, h=56, ticks=48)
def _(fx, t):
    pos = V(3.5 * t, 5 * math.sin(t * .18))
    fx.cam = V(3.5 * t - 10, 0)
    fx.sprite(F('FrostSpirit.png', 20, 28, cyc(range(4), t, 4)), pos, deg=90 + math.degrees(math.atan2(
        .9 * math.cos(t * .18), 3.5)), mode='light', z=550)
    fx.anim('IceBlast%d.png' % (1 + fx.ri(3)), pos - V(14, 0), angle=fx.r(0, 360), scale=.8, speed=2 + fx.ri(2),
            add=True, z=3)


# ====================================================================== beams and lightning
def beam_quads(fx, name, points, half, tint=None, alpha=1.0, mode='n', z=0, tex_h=None, row=0):
    s = tex.sheet(name)
    im = s[row * tex_h:(row + 1) * tex_h] if tex_h else s
    for a, b in zip(points, points[1:]):
        d = b - a
        L = np.linalg.norm(d)
        if L < 1e-3:
            continue
        nrm = V(-d[1], d[0]) / L * half
        fx.quad(im, a - nrm, b - nrm, a + nrm, mode=mode, alpha=alpha, tint=tint, z=z)


def jagged(fx, a, b, n, sway):
    pts = [a]
    for i in range(1, n):
        p = a + (b - a) * (i / n)
        pts.append(p + V(fx.r(-sway, sway), fx.r(-sway, sway)) * math.sin(math.pi * i / n))
    pts.append(b)
    return pts


@scene('chainlightning', w=112, h=56, S=1.5, ticks=36, warm=10)
def _(fx, t):
    fx.cam = V(0, 0)
    a, b, c = V(-50, 8), V(6, -10), V(48, 14)
    colours = ((155, 155, 255), (190, 220, 245), (255, 245, 255), (195, 195, 255))
    for p, q in ((a, b), (b, c)):
        beam_quads(fx, 'ChainLightning.png', jagged(fx, p, q, 14, 5), 1.0, tint=colours[fx.ri(4)])
    for _i in range(3):
        sparks(fx, b if _i % 2 else c, 1, lambda f: (f.ri(100), 128 + f.ri(100), 255, 155), 1.0, (20, 40), .95)


@scene('arclightning', w=96, h=56, S=1.5, ticks=48, warm=10)
def _(fx, t):
    fx.cam = V(0, 0)
    orb, caster = V(32, -6), V(-40, 8)
    n = cyc(range(7), t, 3)
    fx.sprite(F('ArcLightning.png', 16, 16, n), orb, deg=3 * t, sx=1.5)
    fx.sprite(F('ArcLightning.png', 16, 16, n), orb, deg=-3 * t, sx=1.5, mode='add', z=1)
    colours = ((175, 175, 255), (210, 240, 255), (255, 255, 255), (215, 215, 255))
    s = tex.sheet('ArcLightningTrail.png')
    pts = [caster, caster * .66 + orb * .34 + V(0, 6 * math.sin(t * .3)),
           caster * .33 + orb * .67 - V(0, 6 * math.sin(t * .3)), orb]
    beam_quads(fx, 'ArcLightningTrail.png', pts, 8, tint=colours[fx.ri(4)], alpha=175 / 255, z=-1,
               tex_h=16, row=fx.ri(s.shape[0] // 16))


@scene('lightning', w=64, h=112, S=1.5, ticks=48, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    if t < 40:
        if t % 2 == 0 or 'pts' not in fx.state:
            fx.state['pts'] = jagged(fx, V(0, -62), V(0, 44), 12, 7)
        im = F('LightningLaser.png', 16, 16, 15 - (t % 15)) if tex.count('LightningLaser.png', 16, 16) > 1 \
            else tex.sheet('LightningLaser.png')
        for a, b in zip(fx.state['pts'], fx.state['pts'][1:]):
            d = b - a
            nrm = V(-d[1], d[0]) / np.linalg.norm(d) * 8
            fx.quad(im, a - nrm, b - nrm, a + nrm, mode='add', z=1)
    if t % 3 == 0 and t < 40:
        sparks(fx, V(0, 44), 3, lambda f: (200 + f.ri(55), 200 + f.ri(55), 255), 1.5, (20, 40), .95, grav=(0, .1))
    if t == 2:
        fx.anim('GenericBlast6.png', V(0, 44), speed=3, z=200)


def leech_beam(sid, colour):
    @scene(sid, w=112, h=48, S=1.5, ticks=36, warm=10)
    def _(fx, t):
        fx.cam = V(0, 0)
        a, b = V(-48, 6), V(46, -6)
        beam_quads(fx, 'LeechLaser.png', jagged(fx, a, b, 14, 3), 1.7, tint=colour[:3], alpha=220 / 255)
        sparks(fx, b, 1, warm_spark, 1.0, (20, 40))
        fx.sprite(F('Leech.png', 8, 8, 0), a + (b - a) * ((36 - t) % 36) / 36)


leech_beam('leech', (237, 20, 20))
leech_beam('leech_g', (60, 235, 85))


@scene('beam', w=128, h=40, S=1.5, ticks=36, warm=10)
def _(fx, t):
    fx.cam = V(0, 0)
    a, b = V(-56, 0), V(56, 0)
    im = F('BeamLaser.png', 16, 16, cyc(range(4), t, 3))
    for x in range(0, 112, 32):
        w = min(32, 112 - x)
        fx.quad(im, a + V(x, -8), a + V(x + w, -8), a + V(x, 8), mode='add')
    fx.sprite(F('Beam.png', 8, 8, 0), b, sx=1, sy=1.5, mode='add', z=100)
    sparks(fx, b, 2, lambda f: (200 + f.ri(55), 128 + f.ri(128), 0), 1.2, (20, 40))


@scene('stellarcollapse', w=96, h=112, S=1.5, ticks=60, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    for x, phase in ((-24, 0), (4, 14), (26, 7)):
        a = t - phase
        if a < 0:
            continue
        if a < 30:
            pos = V(x, -60 + a * 2.6 + .03 * a * a)
            n = (a // 3) % 10
            col = (n % 2) * 24
            row = (0, 32, 64, 128, 160)[n // 2]
            s = tex.sheet('StellarCollapse.png')
            if row + 32 <= s.shape[0]:
                im = s[row:row + 32, col:col + 24]
                fx.sprite(im, pos + V(0, -10), alpha=200 / 255)
        elif a == 30:
            pos = V(x, -60 + 30 * 2.6 + .03 * 900)
            fx.anim('StellarCollapseExplosion.png', pos, speed=2, fw=80, fh=80, z=200)
            for _i in range(5):
                smoke_blob(fx, 'GenericBlast6.png', pos, rad=14, speed=3, add=True, tint=(185, 55, 255))


@scene('shadowburst', w=72, h=40, ticks=40)
def _(fx, t):
    pos = V(7 * t, 3 * math.sin(t * .35))
    fx.cam = V(7 * t - 14, 0)
    s = tex.sheet('ShadowBurstOrb.png')
    n = (0, 1, 2, 1)[(max(0, t) // 2) % 4]
    fx.sprite(s[n * 32:(n + 1) * 32], pos, z=1)
    fx.anim('ShadowBurstOrb.png', pos, scale=.5, speed=3, add=True, fw=32, fh=32, timeout=12, z=0)


@scene('shadowspear', w=96, h=64, S=1.5, ticks=40, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    start = V(-52, -34)
    k = min(1.0, (t / 22) ** 2)
    pos = start * (1 - k)
    deg = math.degrees(math.atan2(34, 52))
    if t < 26:
        n = (t // 3) % 11
        s = tex.sheet('ShadowSpear.png')
        im = s[(n // 6) * 48:(n // 6 + 1) * 48, (n % 6) * 48:(n % 6 + 1) * 48]
        fx.sprite(im, pos, deg=deg + 45, mode='add')
    if t >= 22 and t < 30:
        for _i in range(3):
            fx.anim('ShadowSpearManaOrb.png', V(0, 0), vel=rot((1 + fx.r(0, 2.5), 0), fx.r(0, 360)), scale=.75,
                    speed=3, add=True, fw=16, fh=16, timeout=20)


@scene('bashster', w=96, h=48, ticks=60, warm=30)
def _(fx, t):
    fx.cam = V(14, 0)
    pos = V(0, 0)
    n = cyc((3, 2, 1, 0), t, 3)
    fx.sprite(F('Bashster.png', 32, 32, n), pos, z=500)
    k = (t % 45) / 45
    fx.sprite(F('BashsterMuzzle.png', 16, 16, 0), pos + V(16, -3), deg=t * 12, sx=.3 + 1.2 * k, mode='add', z=502)
    fx.anim('BashsterParticle.png', pos + V(16, -3) + rot((4 + fx.ri(16), 0), fx.r(0, 360)), angle=fx.r(0, 360),
            speed=1 + fx.ri(2), add=True, fw=8, fh=8)
    b = V(18 + (t % 30) * 3, -3)
    fx.sprite(F('PlasmaBullet.png', 16, 16, cyc((0, 1, 2, 3, 2, 1), t, 2)), b, mode='add', z=503)


@scene('mitten', w=112, h=56, S=1.5, ticks=48, warm=20)
def _(fx, t):
    fx.cam = V(24, 0)
    recoil = V(-(2 - (t % 12) / 6) * 2, 0)
    n = (2, 0)[min(1, (t % 12) // 3)]
    fx.sprite(F('Mitten.png', 64, 32, n), recoil, mode='add')
    for i in range(3):
        a = (t + i * 12) % 36
        p = V(22 + a * 6, math.sin(i * 7) * 2)
        fx.sprite(F('Bullet.png', 32, 32, cyc(range(4), t, 3)), p, sx=.5)
    if t % 12 == 0:
        fx.anim('GenericBlast5.png', V(24, 0), speed=1, add=True, scale=.5, fw=32, fh=32, timeout=10)


@scene('baseballbat', w=112, h=144, S=1, ticks=60, warm=0)
def _(fx, t):
    fx.cam = V(0, -20)
    pos = V(0, 30 - min(1.0, t / 20) * 50)
    bat = F('BaseballBat.png', 32, 128, 0)
    speed = min(30.0, 30.0 * max(0, t - 16) / 30)
    deg = 180 if t < 16 else 180 + sum(min(30, 30 * max(0, k - 16) / 30) for k in range(16, t + 1))
    centre = pos + rot((0, -32), deg)
    fx.sprite(bat, pos, deg=deg % 360, z=501)


@scene('carddeck', w=96, h=64, ticks=72, warm=0)
def _(fx, t):
    fx.cam = V(0, 8)
    for i in range(6):
        born = i * 4
        if t < born:
            continue
        k = min(1.0, (t - born) / 12)
        p = V((i - 2.5) * 14 * k, -abs(i - 2.5) * -3 * k)
        if t > 48 + i * 3:
            p = p + V((t - 48 - i * 3) * 9, -(t - 48 - i * 3) * .5 * (i - 2.5))
        sheet_frame = 3 + i if t > 34 else i % 3
        fx.sprite(F('Card.png', 11, 17, sheet_frame), p, sx=.75, deg=(i - 2.5) * 8 * k, z=510)
        if t % 2 == 0:
            for _k in range(2):
                edge = V(fx.r(-4, 4), -6.5 if fx.ri(2) else 6.5)
                fx.px(p + edge, (0, 0), (230, 70, 230), 2, add=True, z=511)


# ====================================================================== bombs, creatures
@scene('bouncybomb', w=64, h=56, ticks=48)
def _(fx, t):
    k = t % 24
    pos = V(2.5 * t, 12 - 1.0 * k * (24 - k) / 4.5)
    fx.cam = V(2.5 * t - 6, -4)
    fx.sprite(F('BouncyBomb.png', 32, 32, (1, 2, 2, 1, 0)[min(4, k // 2)] if k < 10 else 0), pos, deg=t * 8)
    fx.px(pos + rot((0, -8), t * 8), (fx.r(-1, 1), fx.r(-1, 1)), warm_spark(fx), 10 + fx.ri(10), .85, (0, -.5))


@scene('bobomb', w=64, h=40, ticks=48, warm=16)
def _(fx, t):
    pos = V(1.5 * t, 0)
    fx.cam = pos - V(4, 6)
    fx.sprite(F('Bobomb.png', 32, 32, cyc(range(8), t, 3)), pos, off=(0, -8))
    fx.sprite(F('BobombDecal.png', 16, 16, cyc(range(tex.count('BobombDecal.png', 16, 16)), t, 3)), pos,
              off=(-10, -12.5), z=-1)
    if (t % 3) == 0:
        fx.anim('dust.png', pos + V(-2, 3), speed=3, z=-2)
    fx.px(pos + V(-10, -16), (fx.r(-1, 1), fx.r(-1, 1)), warm_spark(fx), 10 + fx.ri(10), .85, (0, -.5))


def walker(sid, sheet, fw, fh, frames, time, speed=1.0, w=56, h=40):
    @scene(sid, w=w, h=h, ticks=48)
    def _(fx, t):
        fx.cam = V(0, 0)
        fx.sprite(F(sheet, fw, fh, cyc(frames, t, time)), V(0, 0))


def creature(sid, blob, frames, time):
    from sprites import Mod
    m = MOD
    sheet = os.path.basename(m.value(blob, 'sprite_texture'))
    fw = int(m.value(blob, 'sprite_frame_width') or 32)
    fh = int(m.value(blob, 'sprite_frame_height') or 32)
    walker(sid, sheet, fw, fh, frames, time)


from sprites import Mod
MOD = Mod(sys.argv[1], sys.argv[2])
creature('zombie', 'zombie', (0, 1, 2, 1), 5)
creature('skeleton_rain', 'skeleton', (0, 1, 2, 1), 4)
creature('zombieknight', 'zombieknight', (0, 1, 2, 3), 5)


@scene('fury', w=64, h=56, ticks=48, warm=20)
def _(fx, t):
    fx.cam = V(0, 0)
    pos = V(0, 2 * math.sin(t * .2))
    n = cyc(range(5), t, 4)
    fx.sprite(F('Angel.png', 32, 32, n), pos, z=11)
    fx.sprite(F('Angel.png', 32, 32, n), pos, sx=1.1, mode='light', alpha=.5, z=12)
    fx.sprite(F('AngelBook.png', 16, 16, cyc(range(tex.count('AngelBook.png', 16, 16)), t, 4)), pos + V(10, 2), z=13)
    for i in range(2):
        p = pos + rot((10 if i else -10, 0), (t * 8) % 360)
        fx.px(p, rot((.8, 0), (t * 8) + 90 + i * 180), (255, 75 + fx.ri(155), fx.ri(85)), 15, .9 + fx.r(0, .06))
    if t % 10 == 0:
        a = fx.r(0, 360)
        fx.anim('FuryProjectile.png', pos + rot((12, 0), a), vel=rot((3, 0), a), angle=a - 135, add=True, frame=0,
                fw=8, fh=8, timeout=14)


@scene('shapeshift', w=64, h=56, ticks=48, warm=0)
def _(fx, t):
    fx.cam = V(0, 0)
    body(fx, 'jester' if t < 10 else 'wizard')
    if t == 10:
        for _i in range(9):
            v = rot((1 + fx.r(0, 2), 0), fx.r(0, 360))
            fx.anim('GenericSmoke2.png', V(0, 0), vel=v, angle=fx.r(0, 360), speed=4 + fx.ri(8), add=True,
                    damping=.925, timeout=40, z=200)


@scene('jestergas', w=64, h=48, ticks=48)
def _(fx, t):
    pos = V(2.5 * t, 0)
    fx.cam = pos - V(6, 0)
    fx.sprite(F('RejoicingGas.png', 32, 32, cyc((0, 1, 2, 3, 4, 5, 7), t, 3)), pos, mode='add', z=33)


def main():
    done, failed = 0, []
    wanted = set(sys.argv[3:])
    for sid, (fn, w, h, S, ticks, warm) in SCENES.items():
        if sid.endswith('_dummy') or (wanted and sid not in wanted):
            continue
        try:
            record(tex, os.path.join(IMG, 'a_%s.webp' % sid.replace("'", '').replace(' ', '_')), fn, w, h, S, ticks, warm)
            done += 1
        except Exception as e:
            failed.append('%s: %s: %s' % (sid, type(e).__name__, e))
    ids = {s['id'] for c in json.load(open(os.path.join(HERE, 'spells.json'), encoding='utf-8')).values()
           for s in c['spells'] if s['id']}
    print(done, 'animations;', len(failed), 'failed')
    print('\n'.join(failed))
    print('spells without one:', ' '.join(sorted(ids - set(SCENES))))


main()

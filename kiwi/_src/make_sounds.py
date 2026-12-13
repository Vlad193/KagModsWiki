#!/usr/bin/env python3
"""Build the gunshot previews from the mod's own sounds, timed as the scripts fire them.

usage: python -I make_sounds.py <path to kag-kiwi>      (needs numpy and ffmpeg; writes ../assets/snd)

GunsRework/*.as give the sound, pitch and intervals. StandardFire2.as and HandleBulletCreation.as:
one shot per FIRE_INTERVAL ticks (30 a second), rounds of a burst BURST_INTERVAL+1 ticks apart,
each played at FIRE_PITCH -0.10..+0.09; the CYCLE_SOUND follows 9 ticks after the shot.
"""
import os
import random
import re
import subprocess
import sys

import numpy as np

MOD = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'snd')
RATE, TICK = 44100, 1 / 30
CYCLE_DELAY = 9                      # ticks, for every gun that has a cycle sound
AUTO_TICKS = 15                      # half a second of held trigger

# wiki name -> gun script
GUNS = {
    'revolver': 'revolver', 'semipistol': 'semi_auto_pistol', 'drumsmg': 'drum_smg', 'pocketsmg': 'pocket_smg',
    'semirifle': 'semi_auto_rifle', 'assault': 'assault_rifle', 'sniper': 'sniper_rifle', 'atr': 'anti_tank_rifle',
    'pumpshotgun': 'pump_shotgun', 'autoshotgun': 'auto_shotgun', 'nader': 'single_shot_nader',
    'bazooka': 'bazooka', 'multibazooka': 'multi_shot_bazooka', 'flamer': 'flamethrower', 'highmg': 'high_mg',
}

FILES = {}
for folder, _, names in os.walk(MOD):
    for name in names:
        if name.lower().endswith(('.ogg', '.as')):
            FILES.setdefault(name.lower(), os.path.join(folder, name))


def script(name):
    path = os.path.join(MOD, 'Entities', 'Weaponry', 'Firearms', 'GunsRework', name + '.as')
    text = open(path, encoding='utf-8-sig', errors='replace').read()
    return text, dict(re.findall(r'^\s*vars\.(\w+)\s*=\s*([^;]+);', text, re.M))


def number(value, values):
    value = value.strip().rstrip('f')
    if value.startswith('vars.'):
        return number(values[value[5:]], values)
    if '*getTicksASecond()' in value:
        return float(value.split('*')[0]) * 30
    return float(value)


def load(name):
    """A mod sound as mono floats."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', FILES[name.lower()], '-ac', '1', '-ar', str(RATE),
                          '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def pitched(sound, pitch):
    """The engine's pitch is a playback speed."""
    return np.interp(np.arange(0, len(sound) - 1, pitch), np.arange(len(sound)), sound)


def mix(events):
    """events: (start tick, samples)."""
    length = max(int(t * TICK * RATE) + len(x) for t, x in events)
    track = np.zeros(length)
    for t, x in events:
        start = int(t * TICK * RATE)
        track[start:start + len(x)] += x
    peak = np.abs(track).max()
    return track / peak * 0.97 if peak > 0.97 else track


def save(name, track):
    path = os.path.join(OUT, name + '.mp3')
    loud = np.nonzero(np.abs(track) > 0.003)[0]
    track = track[:loud[-1] + RATE // 20]                 # drop the silent tail
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(RATE), '-ac', '1', '-i', '-',
                    '-codec:a', 'libmp3lame', '-b:a', '96k', path], input=track.astype(np.float32).tobytes(), check=True)


def build(name, gun):
    text, v = script(gun)
    rng = random.Random(name)                     # the same file on every run
    sound = v['FIRE_SOUND'].strip().strip('"')
    pitch = number(v['FIRE_PITCH'], v)

    def shot(file, base):
        return pitched(load(file), base + rng.randrange(20) / 100 - 0.10)

    if re.search(r'^\s*this\.Tag\("looped_sound"\)', text, re.M):     # one loop, held for half a second
        loop = pitched(load(sound), pitch)
        clip = np.resize(loop, RATE // 2).copy()
        clip[-1000:] *= np.linspace(1, 0, 1000)
        save(name, clip)
        return 'loop'

    interval = int(number(v['FIRE_INTERVAL'], v))
    burst = int(number(v['BURST'], v))
    clip_size = int(number(v['CLIP'], v))
    if burst > 1:
        gap = int(number(v['BURST_INTERVAL'], v)) + 1
        ticks = [i * gap for i in range(burst)]
    elif v['FIRE_AUTOMATIC'].strip() == 'true':
        ticks = list(range(0, AUTO_TICKS + 1, interval))[:clip_size]
    else:
        ticks = [0]
    events = [(t, shot(sound, pitch)) for t in ticks]
    cycle = v['CYCLE_SOUND'].strip().strip('"')
    if cycle:
        events.append((ticks[-1] + CYCLE_DELAY, shot(cycle, number(v['CYCLE_PITCH'], v))))
    save(name, mix(events))
    return '%s at ticks %s%s' % (sound, ticks, ' + ' + cycle if cycle else '')


os.makedirs(OUT, exist_ok=True)
for name, gun in GUNS.items():
    print(name, '-', build(name, gun))

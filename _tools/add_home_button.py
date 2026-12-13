#!/usr/bin/env python3
"""Add the "All mods" button to every page of every wiki in this repository.

Run again after rebuilding a wiki (the builder writes fresh pages without it).
Safe to run repeatedly.
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKIS = ('ros3', 'kiwi', 'tcr', 'ww')
LABELS = {'uk': 'Всі моди', 'ru': 'Все моды', 'en': 'All mods'}


def icon(path):
    """Inline Material Symbols icon (Google, Apache 2.0), coloured like the text around it."""
    return '<svg class="mi" viewBox="0 -960 960 960" aria-hidden="true"><path d="%s"/></svg>' % path


BROWSE = icon('M120-440v-320q0-33 23.5-56.5T200-840h240v400H120Zm240-80Zm160-320h240q33 0 56.5 23.5T840-760v160H520v-240Zm0 720v-400h320v320q0 33-23.5 56.5T760-120H520ZM120-360h320v240H200q-33 0-56.5-23.5T120-200v-160Zm240 80Zm240-400Zm0 240Zm-400-80h160v-240H200v240Zm400-160h160v-80H600v80Zm0 240v240h160v-240H600ZM200-280v80h160v-80H200Z')
HOME = icon('M240-200h120v-240h240v240h120v-360L480-740 240-560v360Zm-80 80v-480l320-240 320 240v480H520v-240h-80v240H160Zm320-350Z')


def patch(path):
    with open(path, encoding='utf-8', newline='') as f:
        old_text = f.read()
    # the "Home" entry of the site tree gets the Home icon
    text = re.sub(r'(<a class="home[^"]*" href="[^"]*">)\u2302 ', lambda m: m.group(1) + HOME, old_text)
    if 'class="allmods"' not in text:
        lang = re.search(r'<html lang="(\w+)"', text).group(1)
        up = os.path.relpath(ROOT, os.path.dirname(path)).replace(os.sep, '/') + '/'
        label = LABELS[lang]
        button = '<a class="allmods" href="%sindex.html" title="%s">%s<span>%s</span></a>' % (up, label, BROWSE, label)
        for old, new in (('</head>', '<link rel="stylesheet" href="%sassets/mods.css"></head>' % up),
                         ('<a class="brand"', button + '<a class="brand"'),
                         ('</body>', '<script src="%sassets/mods.js"></script></body>' % up)):
            if old not in text:
                raise SystemExit('%s: no %s' % (path, old))
            text = text.replace(old, new, 1)
    if text == old_text:
        return False
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(text)
    return True


for wiki in WIKIS:
    changed = 0
    for folder, dirs, files in os.walk(os.path.join(ROOT, wiki)):
        dirs[:] = [d for d in dirs if d not in ('_src', 'assets')]
        changed += sum(patch(os.path.join(folder, n)) for n in files if n.endswith('.html'))
    print('%s: %d pages updated' % (wiki, changed))

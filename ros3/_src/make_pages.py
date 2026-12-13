#!/usr/bin/env python3
"""Write pages/<lang>/<id>.html and site.json from content/*.py.

    python -I make_pages.py

Every text is a (ua, ru, en) tuple; a plain string is the same in all three.
Inside a text:  {name} - picture img/name.png,  {=name} - 24px spell icon,
@page or @page.text are links to another page.
"""
import importlib.util
import json
import os
import re
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
LANGS = ('ua', 'ru', 'en')
PAGES = {}


def L(x, i):
    return x[i] if isinstance(x, tuple) else str(x)


class Blocks:
    """One page body. Each method takes texts and remembers how to render them."""

    def __init__(self):
        self.items = []

    def h(self, t):
        self.items.append(lambda i: '<h3>%s</h3>' % L(t, i))

    def p(self, t):
        self.items.append(lambda i: '<p>%s</p>' % L(t, i))

    def note(self, t):
        self.items.append(lambda i: '<p class="note">%s</p>' % L(t, i))

    def warn(self, t):
        self.items.append(lambda i: '<p class="warn">%s</p>' % L(t, i))

    def ul(self, *rows, tag='ul'):
        self.items.append(lambda i: '<%s>%s</%s>' % (tag, ''.join('<li>%s</li>' % L(r, i) for r in rows), tag))

    def ol(self, *rows):
        self.ul(*rows, tag='ol')

    def table(self, head, rows):
        def render(i):
            out = ['<tr>%s</tr>' % ''.join('<th>%s</th>' % L(c, i) for c in head)]
            for r in rows:
                cells = [L(c, i) for c in r]
                if cells[0].startswith('{') and len(cells[0]) < 48:      # keep a picture with its name
                    cells[0] = '<span style="white-space:nowrap">%s</span>' % cells[0]
                out.append('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in cells))
            return '<div class="scroll"><table>%s</table></div>' % ''.join(out)
        self.items.append(render)

    def figs(self, *pairs):
        def render(i):
            cells = ''.join('<figure style="margin:0;text-align:center">{%s}<figcaption style="color:var(--dim);'
                            'font-size:13px">%s</figcaption></figure>' % (img, L(cap, i)) for img, cap in pairs)
            return '<div style="display:flex;flex-wrap:wrap;gap:26px;align-items:flex-end">%s</div>' % cells
        self.items.append(render)


def page(pid, title, blurb, short=None):
    """Decorator: the function fills the Blocks of one page."""
    def wrap(fn):
        b = Blocks()
        fn(b)
        PAGES[pid] = (title, blurb, short, b)
        return fn
    return wrap


def picture(name):
    path = os.path.join(HERE, 'img', name + '.png')
    if not os.path.exists(path):
        raise SystemExit('no picture: %s' % name)
    w, h = Image.open(path).size
    return ('<img src="../assets/img/%s.png" width="%d" height="%d" alt="" '
            'style="image-rendering:pixelated;vertical-align:middle">' % (name, w, h))


def expand(html, i, meta):
    html = re.sub(r'\{=([A-Za-z0-9_]+)\}', lambda m:
                  '<span class="ic" style="background-image:url(../assets/img/%s.png)"></span>' % m.group(1), html)
    html = re.sub(r'\{([A-Za-z0-9_]+)\}', lambda m: picture(m.group(1)), html)

    def link(m):
        pid, text = m.group(1), m.group(2)
        if pid not in PAGES:
            raise SystemExit('link to unknown page @%s' % pid)
        title, _, short, _ = PAGES[pid]
        label = text[1:-1] if text else L(short or title, i).split(' — ')[0]
        colour = meta.get(pid, {}).get('color')
        if colour:
            return '<a class="school" style="--c:%s" href="%s.html">%s</a>' % (colour, pid, label)
        return '<a href="%s.html">%s</a>' % (pid, label)
    return re.sub(r'@([a-z_]+)(\[[^\]]*\])?', link, html)


def main():
    content = os.path.join(HERE, 'content')
    for name in sorted(os.listdir(content)):
        if name.endswith('.py'):
            spec = importlib.util.spec_from_file_location(name[:-3], os.path.join(content, name))
            mod = importlib.util.module_from_spec(spec)
            mod.page = page
            mod.HERE = HERE
            spec.loader.exec_module(mod)
            if hasattr(mod, 'SITE'):
                site = mod.SITE
    listed = [p for g in site['groups'] for p in g['pages']]
    if sorted(listed) != sorted(PAGES):
        raise SystemExit('groups and pages differ: %s' % sorted(set(listed) ^ set(PAGES)))
    meta = site.get('pages', {})
    for i, lang in enumerate(LANGS):
        folder = os.path.join(HERE, 'pages', lang)
        os.makedirs(folder, exist_ok=True)
        for old in os.listdir(folder):
            os.remove(os.path.join(folder, old))
        for pid, (title, blurb, short, blocks) in PAGES.items():
            head = '<!-- title: %s | blurb: %s%s -->' % (
                L(title, i), L(blurb, i), ' | short: ' + L(short, i) if short else '')
            body = expand('\n'.join(item(i) for item in blocks.items), i, meta)
            with open(os.path.join(folder, pid + '.html'), 'w', encoding='utf-8', newline='\n') as f:
                f.write(head + '\n' + body + '\n')
    with open(os.path.join(HERE, 'site.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(site, f, ensure_ascii=False, indent=1)
    print('%d pages x %d languages' % (len(PAGES), len(LANGS)))


if __name__ == '__main__':
    sys.dont_write_bytecode = True
    main()

"""Page building helpers. A text is a tuple (ua, ru, en); a plain str is the same in all languages."""
import html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, 'data.json'), encoding='utf-8'))
guns = json.load(open(os.path.join(HERE, 'guns.json'), encoding='utf-8'))
BLOBS = data['blobs']
LANGS = ('ua', 'ru', 'en')
PAGES = []          # (id, title, blurb, short, blocks)


def t(v, lang):
    if callable(v):
        return v(lang)
    if isinstance(v, tuple):
        return v[LANGS.index(lang)]
    return str(v)


def page(pid, title, blurb, blocks, short=None):
    PAGES.append((pid, title, blurb, short, blocks))


# ---- pictures and names ----
def has(img_name):
    return os.path.exists(os.path.join(HERE, 'img', img_name))


def img(name, alt=''):
    if not has(name):
        return ''
    return '<img src="../assets/img/%s" alt="%s" style="image-rendering:pixelated;vertical-align:middle">' % (name, html.escape(alt))


def pic(blob, token=''):
    tok = token.strip('$')
    for f in ('k_%s.png' % blob, 's_%s.png' % tok, 'b_%s.png' % blob.replace('+', 'p')):
        if has(f):
            return img(f)
    if tok and has('b_%s.png' % tok.replace('icon_', '')):
        return img('b_%s.png' % tok.replace('icon_', ''))
    return ''


FIXNAMES = {'food': 'Burger', 'chargedrill': 'Charge Drill', 'incendiarymortar': 'Incendiary Mortar', 'builder': 'Builder', 'peasant': 'Peasant', 'bandit': 'Bandit', 'knight': 'Knight', 'slave': 'Slave', 'archer': 'Archer',
            'engineer': 'Engineer', 'catapult': 'Catapult', 'ballista': 'Ballista', 'mortar': 'Mortar', 'howitzer': 'Howitzer', 'car': 'Car',
            'gatlinggun': 'Machine Gun', 'rocketlauncher': 'Rocket Launcher', 'steamtank': 'Steam Tank', 'armoredcar': 'Armored Car',
            'bomber': 'Bomber', 'armoredbomber': 'Armored Bomber', 'mat_wood': 'Wood', 'mat_stone': 'Stone', 'mat_gold': 'Gold', 'mat_meat': 'Mystery Meat'}


def name_of(blob):
    n = FIXNAMES.get(blob) or (BLOBS.get(blob) or {}).get('inv') or blob
    return n.replace('\\n', ' ')


def item(blob, label=None):
    """Picture + in-game name."""
    p = pic(blob)
    return '%s%s<b>%s</b>' % (p, ' ' if p else '', html.escape(label or name_of(blob)))


def items(*blobs):
    return lambda lang: ', '.join(item(b) for b in blobs)


COIN = ('монет', 'монет', 'coins')


def coins(n):
    return lambda lang: '%s <span style="color:#e6b85c">●</span> %s' % (n, t(COIN, lang))


def cost(reqs, lang):
    out = []
    for r in reqs:
        kind, what = r[0], r[1] if len(r) > 1 else ''
        last = r[-1].split(',')[-1].strip().rstrip(')') if r else ''
        if kind == 'coin':
            expr = ','.join(r[2:]) if len(r) > 3 else r[-1]
            m = re.search(r'(\d+) \+ (?:rand\.NextRanged|XORRandom)\((\d+)\)', expr)
            if m:
                last = '%d–%d' % (int(m.group(1)), int(m.group(1)) + int(m.group(2)))
            elif not re.fullmatch(r'\d+', last):
                last = {'cost_beer': '5', 'cost_meal': '10', 'cost_burger': '20'}.get(last, '?')
            out.append(t(coins(last), lang))
        elif kind == 'coins' or what == 'coins':
            out.append(t(coins(last), lang))
        elif kind == 'blob' and last != '0':
            out.append('<span style="white-space:nowrap">%s %s × %s</span>' % (pic(what), last, html.escape(name_of(what))))
        elif kind == 'blob':
            out.append('<span style="white-space:nowrap">%s %s</span>' % (pic(what), html.escape(name_of(what))))
    return '<br>'.join(out)


# ---- blocks ----
def h(s):
    return lambda lang: '<h3>%s</h3>' % t(s, lang)


def p(s):
    return lambda lang: '<p>%s</p>' % t(s, lang)


def note(s):
    return lambda lang: '<p class="note">%s</p>' % t(s, lang)


def warn(s):
    return lambda lang: '<p class="warn">%s</p>' % t(s, lang)


def ul(*xs, tag='ul'):
    return lambda lang: '<%s>%s</%s>' % (tag, ''.join('<li>%s</li>' % t(x, lang) for x in xs), tag)


def ol(*xs):
    return ul(*xs, tag='ol')


def table(head, rows):
    def draw(lang):
        out = ['<div class="scroll"><table><tr>%s</tr>' % ''.join('<th>%s</th>' % t(c, lang) for c in head)]
        for row in rows:
            out.append('<tr>%s</tr>' % ''.join('<td>%s</td>' % t(c, lang) for c in row))
        out.append('</table></div>')
        return ''.join(out)
    return draw


def figures(*pairs):
    """(image file, caption) side by side."""
    def draw(lang):
        return '<div style="display:flex;flex-wrap:wrap;gap:26px;align-items:flex-end">%s</div>' % ''.join(
            '<figure style="margin:0;text-align:center">%s<figcaption style="color:var(--dim);font-size:13px">%s</figcaption></figure>'
            % (img('o_' + f[2:] if f.startswith('b_') and has('o_' + f[2:]) else f), t(c, lang)) for f, c in pairs)
    return draw


def gallery(*blobs):
    return figures(*[('b_%s.png' % b, name_of(b)) for b in blobs])


def link(pid, label):
    return lambda lang: '<a href="%s.html">%s</a>' % (pid, t(label, lang))


ITEM, COST, WHAT = ('Предмет', 'Предмет', 'Item'), ('Ціна', 'Цена', 'Cost'), ('Що це', 'Что это', 'What it is')


def shop_table(script, notes, skip=(), only=None):
    """Every entry of one shop script, taken from the code."""
    key = [k for k in data['shops'] if k.endswith('/' + script)]
    assert len(key) == 1, (script, key)
    rows, seen = [], set()
    for it in data['shops'][key[0]]:
        blob = it['blob']
        base = blob.split('-')[0]
        if base in skip or blob in skip or (only and base not in only):
            continue
        req = it['req']
        if not it['name'] or '[i' in it['name'] or (req and req[0][0] == 'name'):
            continue
        sig = (it['name'], blob, json.dumps(req))
        if sig in seen:
            continue
        seen.add(sig)
        label = it['name'].split('\\n')[0]

        def name_cell(lang, it=it, base=base, label=label):
            return '%s <b>%s</b>' % (pic(base, it['icon']), html.escape(label))

        def cost_cell(lang, req=req):
            return cost(req, lang)

        def note_cell(lang, blob=blob, base=base):
            if base == 'coin':
                return t(('Ви продаєте й отримуєте монети', 'Вы продаёте и получаете монеты', 'You sell and get coins'), lang)
            n = notes.get(blob) or notes.get(base) or (notes.get('mat') if base.startswith('mat_') else None)
            return t(n, lang) if n else ''

        rows.append([name_cell, cost_cell, note_cell])
    return table([ITEM, COST, WHAT], rows)


def sell_cost(script):
    pass

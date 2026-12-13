#!/usr/bin/env python3
"""The in-game help book (F1) as a wiki page. Layout and texts follow
Rules/CommonScripts/GameHelp.as, GUI/WWPlayerClassButton.as and
GUI/WWPlayerClassesCommon.as of the mod.

    python -I make_book.py <mod>     copies the book's art and fonts into img/ and
                                     writes book.json from the mod's scripts
make_pages.py then calls body(L) to lay the pages out (book.js and book.css in
img/ make them work).
"""
import html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
IMG = os.path.join(HERE, 'img')
CLASSES = ['Wizard', 'Necromancer', 'Druid', 'SwordCaster', 'Entropist', 'Priest', 'Shaman', 'Paladin', 'Jester',
           'Warlock']
LANG = ('en', 'ua', 'ru')   # only used to pick from triples; make_pages passes its own index


# ------------------------------------------------------------------ extraction
def read(mod, rel):
    return open(os.path.join(mod, rel), encoding='utf-8', errors='replace').read()


def strings(mod, name):
    text = read(mod, 'GUI/WWPlayerClassesCommon.as')
    block = text[text.index('%s = {' % name):]
    block = block[:block.index('};')]
    return [s.replace('\\n', '\n').replace('\\"', '"').strip() for s in re.findall(r'"((?:[^"\\]|\\.)*)"', block)]


def attributes(mod):
    """Per class: the attribute numbers of every spell, looked up the way the game does it."""
    common = read(mod, 'Entities/Spells/AttributeCommon.as')
    common = re.sub(r'(?m)//.*$', '', common)
    numbers = {n: int(v) for n, v in re.findall(r'(SPELL_\w+)\s*=\s*(\d+)', common)}
    enums = {}
    for body in re.findall(r'enum\s+\w+\s*\{([^}]*)\}', common):
        names = [n.split('=')[0].strip() for n in body.split(',') if n.strip()]
        for i, n in enumerate(names):
            enums.setdefault(n, i)
    tables = {}
    for name, body in re.findall(r'(\w+SpellAttributesCollection)\s*=\s*\{(.*?)\n\};', common, re.S):
        tables[name] = [[numbers[a] for a in re.findall(r'SpellAttribute::(\w+)', row)]
                        for row in re.findall(r'\{([^{}]*)\}', body)]
    out = {}
    for c in CLASSES:
        text = read(mod, 'Entities/Characters/%s/%sCommon.as' % (c, c))
        text = re.sub(r'/\*.*?\*/', '', text, flags=re.S)
        text = re.sub(r'(?m)^\s*//.*$', '', text)
        rows = []
        for call in re.split(r'\bSpell\s*\(\s*"', text[text.find('spells ='):])[1:]:
            m = re.search(r'(\w+SpellAttributesCollection)\s*\[\s*\w+::(\w+)', call)
            table = tables.get(m[1], []) if m else []
            i = enums.get(m[2], 999) if m else 999
            rows.append(table[i] if i < len(table) else [])
        out[c] = rows
    return out


def copy_art(mod):
    where = {}
    for folder, dirs, files in os.walk(mod):
        for f in files:
            where.setdefault(f.lower(), os.path.join(folder, f))
    names = ('MenuCanvas GameHelp MenuCanvasBookmarkLayerTop0 MenuCanvasBookmarkLayerBottom0 '
             'MenuCanvasBookmarkLayerBottom1 MenuCanvasBookmarkLayerBottom2 BookMarks BookButtons ClassButtons '
             'ClassButtonsHud ClassIconsLarge ClassIconsLargeHud PaperButton Paper0 Paper1 Paper4 Paper5 Paper6 '
             'Paper7 OrnamentMid OrnamentStraightWide Ornaments48x48 OrnamentLine0 OrnamentLine1 OrnamentCurvyWide '
             'OrnamentPageLight OrnamentSun OrnamentMoon SpellSketch6 SpellIcons SpellIconsHud SpellAttributeIcons '
             'SpellAttributeIconsHud SpellHelp SpellAssignHelp StatusSlotHud').split()
    for n in names:
        shutil.copyfile(where[n.lower() + '.png'], os.path.join(IMG, 'bk_%s.png' % n))
    for target, source in (('dragon', 'DragonFire_24.ttf'), ('petrock', 'KingthingsPetrockLight_22.ttf'),
                           ('wizardry', 'Wizardry_18.ttf')):
        shutil.copyfile(where[source.lower()], os.path.join(IMG, 'bk_%s.ttf' % target))


def extract(mod):
    copy_art(mod)
    from PIL import Image
    sheet = Image.open(os.path.join(IMG, 'bk_SpellIcons.png')).convert('RGBA')
    sheet.crop((0, 176, 16, 192)).resize((32, 32), Image.NEAREST).save(os.path.join(IMG, 'p_book.png'))
    data = {'subtitles': strings(mod, 'classSubtitles'), 'descriptions': strings(mod, 'classDescriptions'),
            'tips': strings(mod, 'classTips'), 'attributes': attributes(mod)}
    json.dump(data, open(os.path.join(HERE, 'book.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


# ------------------------------------------------------------------ layout
def body(L):
    """The book in language L: 0 Ukrainian, 1 Russian, 2 English (make_pages' order)."""
    import book_text as TR
    D = json.load(open(os.path.join(HERE, 'book.json'), encoding='utf-8'))
    SPELLS = json.load(open(os.path.join(HERE, 'spells.json'), encoding='utf-8'))
    known = [line.split('|') for line in TR.SPELLS.strip().split('\n')]

    def t(ua, ru, en):
        return (ua, ru, en)[L]

    def e(s):
        return html.escape(s, quote=True)

    def wrap(s, width):
        """KGUI's Label::textWrap: a line holds width // 9 letters, spaces not counted."""
        letters, out_, n = width // 9, '', 0
        for token in s.replace('\\n', '\n').split(' '):
            pieces = token.split('\n')
            for j, piece in enumerate(pieces):
                if n + len(piece) > letters:
                    out_ += '\n'
                    n = 0
                out_ += piece
                n += len(piece)
                if j < len(pieces) - 1:
                    out_ += '\n'
                    n = 0
            out_ += ' '
        return out_

    def par(s):
        return e(s).replace('\\n', '<br>').replace('\n', '<br>')

    def spell_text(en):
        if L == 2:
            return en
        for start, ua, ru in known:
            if en.startswith(start):
                return (ua, ru)[L]
        raise KeyError('no translation for: ' + en)

    icon_pos = lambda f: ((f % 16) * 32, (f // 16) * 32)

    def at(x, y, w=None, h=None):
        style = 'left:%gpx;top:%gpx' % (x, y)
        if w is not None:
            style += ';width:%gpx;height:%gpx' % (w, h)
        return style

    def pic(name, x, y, w, h, cls='', z=None, frame=(0, 0), sheet=None):
        """An Icon: the sheet (or one frame of it) drawn w x h at x, y."""
        sw, sh = sheet or (w, h)
        style = at(x, y, w, h) + ';background-image:url(../assets/img/bk_%s.png);background-size:%gpx %gpx;background-position:%gpx %gpx' % (
            name, sw, sh, -frame[0], -frame[1])
        if z is not None:
            style += ';z-index:%d' % z
        return '<div class="a %s" style="%s"></div>' % (cls, style)

    def label(x, y, s, cls, centred=True, width=None, extra=''):
        """A Label: centred on the point, or with its top left corner there."""
        style = at(x, y) + (';width:%gpx' % width if width else '')
        return '<div class="a tx %s%s" style="%s" %s>%s</div>' % (cls, ' mid' if centred else '', style, extra, s)

    def button(cls, x, y, w, h, extra, inner='', style=''):
        return '<button type="button" class="a %s" style="%s%s" %s>%s</button>' % (cls, at(x, y, w, h), style, extra, inner)

    def msg(s):
        return 'data-msg="%s"' % e(s)

    def page(pid, z, inner, hidden=True):
        return '<div class="pg z%d" data-pg="%s"%s>%s</div>' % (z, pid, ' hidden' if hidden else '', inner)

    def spell_icon(frame, x, y, size=32, extra=''):
        k = size / 32
        fx, fy = icon_pos(frame)
        return '<div class="a icons" style="%s;background-position:%gpx %gpx;background-size:%gpx %gpx" data-frame="%d" %s></div>' % (
            at(x, y, size, size), -fx * k, -fy * k, 512 * k, 384 * k, frame, extra)

    out = []
    # z order follows the order the game adds its children in
    out.append(page('home', 1, pic('GameHelp', 0, 0, 800, 538), hidden=False))
    out.append(pic('MenuCanvas', 0, 0, 800, 538, cls='canvas', z=1).replace('<div ', '<div hidden ', 1))

    # ---------------- options (KAG's own grey buttons, black captions)
    def toggle(x, y, name, explain_on, explain_off, extra=''):
        on = t(name[0], name[1], name[2]) + t(' — УВІМК', ' — ВКЛ', ' - ON')
        off = t(name[0], name[1], name[2]) + t(' — ВИМК', ' — ВЫКЛ', ' - OFF')
        return button('opt', x, y, 250, 30, 'data-toggle data-on="%s" data-off="%s" data-msg-on="%s" data-msg-off="%s" %s'
                      % (e(on), e(off), e(t(*explain_on)), e(t(*explain_off)), extra), e(off))

    ingame = lambda ua, ru, en: ('У грі: ' + ua, 'В игре: ' + ru, 'In game: ' + en)

    def slider(y, caption, low, high, value, template, zero=''):
        return (label(65, y, '%s <b></b>' % caption, 'hud black', centred=False)
                + '<input class="a rng" type="range" min="%d" max="%d" value="%d" style="%s" data-msg="%s" data-zero="%s" aria-label="%s">'
                % (low, high, value, at(65, y + 20, 160, 20), e(template), e(zero), e(caption)))

    options = [
        toggle(65, 30, ('Панель заклинань', 'Панель заклинаний', 'Spell Bar'),
               ingame('заклинання вибираються цифрами 1–5 з панелі під персонажем; повторне натискання переходить на другий ряд.',
                      'заклинания выбираются цифрами 1–5 с панели под персонажем; повторное нажатие переходит на второй ряд.',
                      'spells are picked with the number keys 1–5 from the bar under your character; press again for the second row.'),
               ingame('вибір заклинань цифрами вимкнеться.', 'выбор заклинаний цифрами отключится.', 'picking spells with number keys turns off.')),
        toggle(65, 70, ('Емоції', 'Эмоции', 'Emotes'),
               ingame('увімкнуться емоції на гарячих клавішах.', 'включатся эмоции на горячих клавишах.', 'emote hotkeys turn on.'),
               ingame('емоції на гарячих клавішах вимкнуться.', 'эмоции на горячих клавишах отключатся.', 'emote hotkeys turn off.')),
        toggle(65, 110, ('Колесо заклинань', 'Колесо заклинаний', 'Spell Wheel'),
               ingame('з’явиться кругове меню заклинань: тримаєш клавішу й наводиш на потрібне.',
                      'появится круговое меню заклинаний: держишь клавишу и наводишь на нужное.',
                      'a radial spell menu appears: hold the key and point at a spell.'),
               ingame('кругове меню заклинань вимкнеться.', 'круговое меню заклинаний отключится.', 'the radial spell menu turns off.')),
        slider(150, t('Радіус колеса:', 'Радиус колеса:', 'Wheel radius:'), 0, 10, 6,
               t('У грі: іконки колеса стануть на відстані ×{m} від стандартної.', 'В игре: иконки колеса встанут на расстоянии ×{m} от стандартного.',
                 'In game: the wheel icons sit at ×{m} of the default distance.')),
        slider(200, t('Радіус скасування колеса:', 'Радиус отмены колеса:', 'Wheel deselect radius:'), 0, 10, 6,
               t('У грі: зона в центрі колеса, де вибір скасовується, — ×{m} від стандартної.', 'В игре: зона в центре колеса, где выбор отменяется, — ×{m} от стандартной.',
                 'In game: the dead zone in the middle of the wheel becomes ×{m} of the default.')),
        toggle(65, 250, ('Спливні числа', 'Всплывающие числа', 'Hover Messages'),
               ingame('над полем бою спливатимуть повідомлення про шкоду й лікування.', 'над полем боя будут всплывать сообщения об уроне и лечении.',
                      'floating damage and healing messages appear.'),
               ingame('спливні повідомлення зникнуть.', 'всплывающие сообщения исчезнут.', 'floating messages disappear.')),
        toggle(65, 290, ('Панель в 1 ряд', 'Панель в 1 ряд', 'Spell bar in 1 row'),
               ingame('панель заклинань малюватиметься одним рядом.', 'панель заклинаний будет рисоваться одним рядом.', 'the spell bar is drawn in a single row.'),
               ingame('панель заклинань повернеться до кількох рядів.', 'панель заклинаний вернётся к нескольким рядам.', 'the spell bar goes back to several rows.')),
        slider(330, t('Вибір після перезапуску:', 'Выбор после перезапуска:', 'Reset spell on restart:'), 0, 16, 0,
               t('У грі: після перезапуску буде вибрана комірка {v} хотбара.', 'В игре: после перезапуска будет выбрана ячейка {v} хотбара.',
                 'In game: after a restart hotbar slot {v} is selected.'),
               t('У грі: після перезапуску вибір не змінюється.', 'В игре: после перезапуска выбор не меняется.', 'In game: the selection is left alone after a restart.')),
        toggle(65, 380, ('Червоний спалах від витрати HP', 'Красная вспышка от траты HP', 'HP consume red flash'),
               ingame('екран спалахуватиме червоним, коли заклинання забирає здоров’я.', 'экран будет вспыхивать красным, когда заклинание забирает здоровье.',
                      'the screen flashes red when a spell costs you health.'),
               ingame('червоного спалаху не буде.', 'красной вспышки не будет.', 'no red flash.')),
        button('opt', 65, 420, 250, 30, msg(t(
            'У грі: поради класів показуватимуться знову (тут вони не зникають).',
            'В игре: советы классов будут показываться снова (здесь они не исчезают).',
            'In game: class tips are shown again (here they never go away).')),
               e(t('Скинути поради класів', 'Сбросить советы классов', 'Reset Class Descriptions'))),
        toggle(445, 30, ('Малоконтрастні іконки', 'Малоконтрастные иконки', 'Low contrast spell icons'),
               ingame('книга й інтерфейс перейдуть на приглушені іконки (тут вони теж змінилися).',
                      'книга и интерфейс перейдут на приглушённые иконки (здесь они тоже изменились).',
                      'the book and HUD switch to muted icons (they changed here too).'),
               ingame('повернуться яскраві іконки.', 'вернутся яркие иконки.', 'the bright icons come back.'), extra='data-hud'),
    ]
    out.append(page('options', 11, ''.join(options)))

    # ---------------- classes (classesFrame at 20,10: drawn above the top layer)
    def left_class(cid, inner):
        return '<div data-sub="%s"%s>%s</div>' % (cid, ' hidden' if cid != 'intro' else '', inner)

    fit = '' if L == 2 else ' fit'
    intro = (pic('OrnamentLine0', 52, 132, 128, 16) + pic('OrnamentLine1', 239, 132, 128, 16)
             + label(202, 60, 'Wizard Wars', 'dragon s40') + label(204, 100, t('Бестіарій', 'Бестиарий', 'Bestiary'), 'dragon s32')
             + label(50, 160, e(wrap(t(
                 ' Тут можна дізнатися про класи.\nОбери клас і натисни «Вибрати» на правій сторінці.\n\n Можливо, захочеш переназначити заклинання хотбара — загляни в розділ «Заклинання» й дій за підказками там.\n\n Для новачків є дуже корисний розділ «Гайди», тож про всяк випадок раджу перейти в глядачі й почитати — це дуже допоможе!\n(натисни ESC -> Change Team)',
                 ' Здесь можно узнать о классах.\nВыбери класс и нажми «Выбрать» на правой странице.\n\n Возможно, захочешь переназначить заклинания хотбара — загляни в раздел «Заклинания» и следуй подсказкам там.\n\n Для новичков есть очень полезный раздел «Гайды», поэтому на всякий случай советую перейти в зрители и почитать — это очень поможет!\n(нажми ESC -> Change Team)',
                 ' This is the place where you can see info about the classes.\nSelect one and press the "Select" button on the right page.\n\n You might also want to rebind your hotbar spells - check out the "Spells" section and follow the tips there.\n\n There is also a very useful "Guides" section for new players, so just in case, i would advise you to join the spectator team and read, that will help a lot!\n                     (press ESC -> Change Team)'), 300)),
                 'petrock s22 wrap' + fit, centred=False, width=300, extra='data-h="330" data-w="310"')
             + pic('Ornaments48x48', 184.5, 112, 48, 48, sheet=(144, 144)))
    lefts = [left_class('intro', intro)]
    hp = [75, 100, 70, 90, 75, 85, 80, 100, 80, 80]
    mana = [150, 100, 150, 100, 200, 150, 125, 250, 150, 100]
    regen = [3, 4, 4, 3, 2, 4, 4, 3, 3, 0]
    for i, c in enumerate(CLASSES):
        second = t('Відновлення: %d / с' % regen[i], 'Восстановление: %d / с' % regen[i], 'Regen: %d / second' % regen[i])
        extra = ''
        if c == 'Warlock':
            second = t('Крадіжка мани: 3.5 / 1 шкоди', 'Кража маны: 3.5 / 1 урона', 'Mana steal: 3.5 / 1 DMG')
            extra = t('Каст життям: 0.5 HP / 5 мани', 'Каст жизнью: 0.5 HP / 5 маны', 'Life cast: 0.5 HP / 5 Mana')
        desc = D['descriptions'][i] if L == 2 else TR.CLASS_DESCRIPTIONS[i][L]
        sub = D['subtitles'][i] if L == 2 else TR.CLASS_SUBTITLES[i][L]
        lefts.append(left_class(c,
            label(202, 60, c, 'dragon s56') + label(204, 100, e(sub), 'dragon s24')
            + label(50, 188, e(wrap(desc, 300)), 'petrock s22 wrap' + fit, centred=False, extra='data-h="204" data-w="320"')
            + label(116, 402, e(t('Здоров’я: %d' % hp[i], 'Здоровье: %d' % hp[i], 'Health: %d' % hp[i])), 'petrock s18')
            + label(116, 426, e(t('Мана: %d' % mana[i], 'Мана: %d' % mana[i], 'Mana: %d' % mana[i])), 'petrock s18')
            + label(296, 402, e(extra), 'petrock s18') + label(296, 426, e(second), 'petrock s18')
            + pic('OrnamentMid', 134, 130, 128, 48) + pic('OrnamentStraightWide', 44, 444, 336, 32)
            + pic('Ornaments48x48', 140.5 if c == 'Warlock' else 156.5, 370, 96, 96, frame=(192, 192), sheet=(288, 288))))
    symbols = 'ᚠᚢᚦᚨᚱᚲ ᚷᚹᚺᚾ ᛁᛃᛇ ᛈᛉᛊ ᛏᛒᛖᛗ ᛚᛜᛞᛟ'
    lefts.append(left_class('empty', label(202, 60, t('Гей!', 'Эй!', 'Hey!'), 'dragon s32')
                            + label(204, 100, e(t('Це ще не зробили. . .', 'Это ещё не сделали. . .', "This hasn' t been made yet. . .")), 'dragon s18')
                            + label(50, 130, symbols, 'dragon s12 wrap', centred=False, width=300)))
    cells = []
    for i in range(16):
        x, y = 460 + (i % 4) * 70, 50 + (i // 4) * 99.5
        if i < 10:
            cells.append(button('cls', x, y, 64, 64, 'data-pick="%s" title="%s" aria-label="%s"' % (CLASSES[i], CLASSES[i], CLASSES[i]),
                                pic('ClassIconsLarge', 0, 0, 64, 64, cls='classicon', frame=((i % 3) * 64, (i // 3) * 64), sheet=(192, 256))
                                + '<div class="a over" style="left:0;top:0;width:64px;height:64px"></div>'))
        else:
            cells.append(button('cls', x, y, 64, 64, 'data-pick="empty" aria-label="?"',
                                '<img src="../assets/img/bk_Paper%d.png" alt="">' % (4 + i % 4)))

    def book_button(x, caption, attrs):
        return button('red', x, 418, 112, 62, attrs, '<span%s>%s</span>' % (' class="long"' if len(caption) > 8 else '', e(caption)))

    actions = ''.join('<span data-select="%s" hidden>%s</span>' % (c, e(t(
        'У грі: ти станеш класом %s з наступної появи або воскресіння. Під час розминки персонаж одразу загине й переродиться вже ним.' % c,
        'В игре: ты станешь классом %s со следующего появления или воскрешения. Во время разминки персонаж сразу умрёт и переродится уже им.' % c,
        'In game: your class will be %s the next time you respawn or get revived. In warm-up your character dies and respawns as it at once.' % c)))
        for c in CLASSES)
    buttons = (book_button(429, t('Вибрати', 'Выбрать', 'Select'), 'data-selectbtn') + actions
               + book_button(541, t('Заклинання', 'Заклинания', 'Spells'), 'data-spells')
               + book_button(653, t('Гайд', 'Гайд', 'Guide'), 'data-go="guide"'))
    out.append(page('classes', 13, ''.join(lefts) + ''.join(cells) + buttons))

    # ---------------- guide: empty in game; here it carries the mod's two help sheets
    notes = (label(62, 328, e(t('Заклинання вибирають двома способами: панеллю (клавіші 1–5, повторне натискання піднімає вибір на ряд вище) або колесом (тримати клавішу й навести).',
                               'Заклинания выбирают двумя способами: панелью (клавиши 1–5, повторное нажатие поднимает выбор на ряд выше) или колесом (держать клавишу и навести).', '')), 'petrock s15 wrap flow', centred=False, width=310)
             + label(430, 328, e(t('Вибери заклинання вгорі й клацни по аркушу хотбара внизу. Зелене — телепорт (краще на клавішу), жовте — Counter Spell, червоне — заклинання з ефектом (на себе з перезарядом), синє — особлива функція, читай опис. Не всі заклинання є на стандартних аркушах.',
                                  'Выбери заклинание сверху и щёлкни по листу хотбара внизу. Зелёное — телепорт (лучше на клавишу), жёлтое — Counter Spell, красное — заклинание с эффектом (на себя с перезарядом), синее — особая функция, читай описание. Не все заклинания есть на стандартных листах.', '')), 'petrock s15 wrap flow', centred=False, width=310)
             if L != 2 else '')
    sheet = lambda name, x, w, h, alt: '<img class="a sheet" src="../assets/img/bk_%s.png" alt="%s" style="%s">' % (
        name, e(alt), at(x, 44 if L != 2 else 80, w, h))
    out.append(page('guide', 11, sheet('SpellHelp', 56 if L != 2 else 46, 321 if L != 2 else 343, 270 if L != 2 else 320, t('Два способи вибору заклинань', 'Два способа выбора заклинаний', 'Two ways of selecting spells'))
                    + sheet('SpellAssignHelp', 420 if L != 2 else 408, 349 if L != 2 else 372, 270 if L != 2 else 320, t('Як призначати заклинання на хотбар', 'Как назначать заклинания на хотбар', 'How to bind spells to the hotbar'))
                    + notes))

    # ---------------- spells, one spread per class (classFrame at 0,-32)
    groups = (('offensive', 'summoning', 'debuff'), ('special', 'heal', 'support', 'defensive', 'utility'))
    for ci, c in enumerate(CLASSES):
        rows = SPELLS[c]['spells']
        parts = [pic('OrnamentPageLight', 6, 4, 800, 538)]
        parts.append(label(89, 428, e(t('Вибери заклинання й клацни по хотбару. ПКМ — очистити.',
                                        'Выбери заклинание и щёлкни по хотбару. ПКМ — очистить.',
                                        'Select a spell and click on the hotbar. Right click to clear.')), 'dragon s12', centred=False))
        parts.append(label(215, 56, e(t('Заклинання: %s' % c, 'Заклинания: %s' % c, '%s Spells' % c)), 'petrock s32'))
        parts.append(pic('OrnamentLine0', 89, 74, 272, 32))
        parts.append(label(215, 286, t('Хотбар', 'Хотбар', 'Hotbar'), 'petrock s32'))
        parts.append(pic('OrnamentLine1', 89, 300, 272, 32))
        top = 98
        for cats in groups:
            members = [i for cat in cats for i, s in enumerate(rows) if s['id'] and s['args'][0].split('::')[-1] == cat]
            for r in range((len(members) + 5) // 6):
                line = members[r * 6:r * 6 + 6]
                left = 95 + (6 - len(line)) * 21
                for n, i in enumerate(line):
                    parts.append(button('paper', left + n * 42, top + r * 42, 40, 40,
                                        'data-spell="%d" title="%s" aria-label="%s"' % (i, e(rows[i]['name']), e(rows[i]['name'])),
                                        spell_icon(rows[i]['frame'], 4, 4)))
            # the game steps down by the bare button size here, not by the row pitch
            top += ((len(members) + 5) // 6) * 40 + 12
        # right page
        parts.append('<div data-empty>%s%s</div>' % (
            label(587, 56, e(t('Вибери заклинання', 'Выбери заклинание', 'Select a spell')), 'petrock s32'),
            pic('OrnamentSun', 523, 171, 128, 128) if ci in (0, 2, 4, 5, 7) else pic('OrnamentMoon', 495, 151, 184, 184)))
        for i, s in enumerate(rows):
            if not s['id']:
                continue
            a = s['args']
            cost = float(a[2].rstrip('f'))
            line = (t('Ціна здоров’я: ', 'Цена здоровьем: ', 'Health cost: ') if a[1].endswith('healthcost')
                    else t('Мана: ', 'Мана: ', 'Mana cost: ')) + '%g' % cost
            attrs = D['attributes'][c][i] if i < len(D['attributes'][c]) else []
            start = 465 + (244 - (len(attrs) * 32 + max(0, len(attrs) - 1) * 24)) / 2
            tips = ''
            for n, k in enumerate(attrs):
                x = start + n * 56
                tips += (pic('StatusSlotHud', x - 16, 292, 64, 64, frame=(0, 64), sheet=(64, 128))
                         + '<button type="button" class="a attr" style="%s;background-position:%dpx %dpx" data-tip="%s" aria-label="%s"></button>' % (
                             at(x, 308, 32, 32), -(k % 8) * 32, -(k // 8) * 32, e(TR.ATTRIBUTES[k][(1, 2, 0)[L]]), e(TR.ATTRIBUTES[k][(1, 2, 0)[L]])))
            sketch = pic('SpellSketch6', 457, 347, 256, 128) if s['frame'] == 6 else ''
            parts.append('<div data-card="%d" data-frame="%d" data-name="%s" hidden>%s%s%s%s%s%s</div>' % (
                i, s['frame'], e(s['name']),
                pic('OrnamentCurvyWide', 451, 299, 272, 48), sketch, tips,
                spell_icon(s['frame'], 555, 80, 64),
                label(587, 56, e(s['name']), 'petrock s32'),
                label(467, 150, e(wrap(spell_text(s['desc']) + '\n\n' + line, 284)), 'petrock s18 wrap' + fit,
                      centred=False, extra='data-h="150" data-w="296"')))
        out.append(page('spells-' + c, 10, ''.join(parts)))

        # the hotbar is painted after the whole window
        slots = []
        for i in range(18):
            default = i if i < 15 else {15: 1, 16: 2, 17: 3}[i]
            if i < 15 and i >= len(rows):
                default = 0
            if i < 5:
                x, y, key = 136 + 32 * i, 394, str(i + 1)
            elif i < 10:
                x, y, key = 136 + 32 * (i - 5), 362, t('%d, 2-й ряд', '%d, 2-й ряд', '%d, 2nd row') % (i - 4)
            elif i < 15:
                x, y, key = 136 + 32 * (i - 10), 330, t('%d, 3-й ряд', '%d, 3-й ряд', '%d, 3rd row') % (i - 9)
            else:
                x, y, key = ((312, 330), (312, 394), (344, 362))[i - 15] + ('A%d' % (i - 14),)
            frame = rows[default]['frame'] if default < len(rows) and rows[default]['id'] else 0
            slots.append(button('slot', x, y, 32, 32, 'data-slot="%d" data-key="%s" data-idx="%d" title="%s"' % (i, e(key), default, e(key)),
                                spell_icon(frame, 0, 0)))
        slots += [label(144 + 32 * i, 314, str(i + 1), 'hud white', centred=False) for i in range(5)]
        slots += [label(344, 338, 'A1', 'hud white', centred=False), label(344, 402, 'A2', 'hud white', centred=False),
                  label(324, 370, 'A3', 'hud white', centred=False)]
        out.append(page('spells-' + c, 14, ''.join(slots)))

        # the class tip slides out from under the book (it is the window's first child)
        tip = D['tips'][ci] if L == 2 else TR.CLASS_TIPS[ci][L]
        out.append(page('spells-' + c, 0,
                        '<button type="button" class="a tip" style="%s" data-classtip %s><span>%s</span></button>' % (
                            'left:230px;top:536px;width:360px',
                            msg(t('У грі: клік ховає пораду, доки не скинеш описи в налаштуваннях. Тут вона лишається.',
                                  'В игре: клик прячет совет, пока не сбросишь описания в настройках. Здесь он остаётся.',
                                  'In game: a click hides the tip until you reset class descriptions in the options. Here it stays.')), e(wrap(tip, 304) if L == 2 else tip.replace('\\n', '\n')))))

    # ---------------- class tabs: behind the page and the book's top edge
    tabs = ''.join(button('tab', k * 68 + (40 if k < 5 else 88), -72, 64, 96, 'data-tab="%s" title="%s" aria-label="%s"' % (n, n, n),
                          pic('ClassButtons', 0, 0, 64, 96, cls='classbtn', frame=((k % 3) * 64, (k // 3) * 96), sheet=(192, 512)))
                   for k, n in enumerate(CLASSES))
    out.append('<div class="pg z9" data-tabs hidden>%s</div>' % tabs)

    # ---------------- bookmarks, interleaved with the page edges
    def mark(name, x, y, frame, lx, ly, drop, z, caption, attrs):
        return button('mark', x, y, 104, 52, attrs + ' aria-label="%s"' % e(caption),
                      pic('BookMarks', 0, 0, 96, 32, frame=(0, frame * 32), sheet=(96, 160))
                      + '<span style="left:%dpx;top:%dpx">%s</span>' % (lx, ly, e(caption)),
                      style=';z-index:%d;--drop:%dpx' % (z, drop))

    marks = (mark('home', 78, 492, 2, 47, 7, 13, 2, t('Головна', 'Главная', 'Home'), 'data-go="home"')
             + mark('classes', 610, 486, 1, 46, 7, 15, 4, t('Класи', 'Классы', 'Classes'), 'data-go="classes"')
             + mark('options', 215, 488, 3, 47, 6, 7, 6, t('Опції', 'Опции', 'Options'), 'data-go="options"')
             + mark('exit', 661, -12, 4, 46, 18, -10, 8, t('Вихід (F1)', 'Выход (F1)', 'Exit (F1)'), 'data-exit ' + msg(t(
                 'У грі: книга закриється. Відкрити її знову — клавіша F1.', 'В игре: книга закроется. Открыть снова — клавиша F1.',
                 'In game: the book closes. Press F1 to open it again.'))))
    layers = ''.join(pic('MenuCanvasBookmarkLayer' + n, 0, 0, 800, 538, cls='layer', z=z)
                     for n, z in (('Bottom2', 3), ('Bottom1', 5), ('Bottom0', 7), ('Top0', 12)))
    # ---------------- WW_PlayerPrefs.cfg: a tool of this site, not a part of the game's book
    # the order saveHotbarAssignments writes the classes in; frames by the spell's number
    order = ('Wizard', 'Druid', 'Necromancer', 'SwordCaster', 'Entropist', 'Priest', 'Shaman', 'Paladin', 'Jester', 'Warlock')
    frames = {c.lower(): [s['frame'] if s['id'] else 0 for s in SPELLS[c]['spells']] for c in order}
    cfgtab = ('<button type="button" class="a bk-cfgtab" data-cfg hidden>⇅ Import / Export</button>')
    dialog = (
        '<dialog class="bk-cfg" data-classes="%s" data-ok="%s" data-bad="%s" data-copied="%s">' % (
            e(json.dumps(frames, separators=(',', ':'))),
            e(t('Імпортовано: класів {n}. Хотбари в книзі оновлено.', 'Импортировано: классов {n}. Хотбары в книге обновлены.',
                'Imported: {n} classes. The hotbars in the book are updated.')),
            e(t('Це не схоже на WW_PlayerPrefs.cfg: немає жодного рядка виду «wizard hotkey0 = 6».',
                'Это не похоже на WW_PlayerPrefs.cfg: нет ни одной строки вида «wizard hotkey0 = 6».',
                'This does not look like WW_PlayerPrefs.cfg: there is no line like “wizard hotkey0 = 6”.')),
            e(t('Скопійовано.', 'Скопировано.', 'Copied.')))
        + '<h3>%s</h3>' % t('Імпорт / експорт хотбарів', 'Импорт / экспорт хотбаров', 'Import / export hotbars')
        + '<p>%s<br><code>King Arthur’s Gold\\Cache\\WW_PlayerPrefs.cfg</code></p>' % t(
            'Гра тримає хотбари всіх класів в одному файлі в папці гри (у Steam: правою кнопкою по грі → Керування → Переглянути локальні файли):',
            'Игра хранит хотбары всех классов в одном файле в папке игры (в Steam: правой кнопкой по игре → Управление → Просмотреть локальные файлы):',
            'The game keeps every class’s hotbar in one file in its own folder (Steam: right-click the game → Manage → Browse local files):')
        + '<ul><li>%s</li><li>%s</li><li>%s</li></ul>' % (
            t('<b>Імпорт:</b> вибери цей файл — хотбари з нього з’являться в книзі.',
              '<b>Импорт:</b> выбери этот файл — хотбары из него появятся в книге.',
              '<b>Import:</b> pick that file and its hotbars show up in the book.'),
            t('<b>Експорт:</b> закрий гру, збережи копію старого файлу й поклади завантажений у <code>Cache</code> з тією ж назвою. Запишуться всі класи: ті, яких ти не чіпав, отримають стандартну розкладку.',
              '<b>Экспорт:</b> закрой игру, сохрани копию старого файла и положи скачанный в <code>Cache</code> с тем же именем. Запишутся все классы: те, что ты не трогал, получат стандартную раскладку.',
              '<b>Export:</b> close the game, keep a copy of the old file and put the downloaded one into <code>Cache</code> under the same name. All classes are written: the ones you have not touched get the default layout.'),
            t('Гра читає файл під час входу й переписує його щоразу, як ти міняєш хотбар. Інші опції книги зберігаються не тут.',
              'Игра читает файл при входе и переписывает его каждый раз, когда ты меняешь хотбар. Остальные опции книги хранятся не здесь.',
              'The game reads the file when you join and rewrites it every time you change a hotbar. The book’s other options are stored elsewhere.'))
        + '<textarea spellcheck="false" rows="9" aria-label="WW_PlayerPrefs.cfg"></textarea>'
        + '<div class="row"><label class="btn">%s<input type="file" accept=".cfg,.txt" hidden></label>' % t(
            'Імпорт із файлу', 'Импорт из файла', 'Import a file')
        + '<button type="button" class="btn" data-act="apply">%s</button>' % t('Імпорт із поля', 'Импорт из поля', 'Import the text')
        + '<button type="button" class="btn main" data-act="save">%s</button>' % t('Завантажити .cfg', 'Скачать .cfg', 'Download .cfg')
        + '<button type="button" class="btn" data-act="copy">%s</button>' % t('Копіювати', 'Копировать', 'Copy')
        + '<button type="button" class="btn" data-act="close">%s</button></div>' % t('Закрити', 'Закрыть', 'Close')
        + '<p class="status" role="status"></p></dialog>')

    templates = 'data-assign="%s" data-clear="%s"' % (
        e(t('У грі: «{s}» призначається на клавішу {k} і зберігається для класу {c}.',
            'В игре: «{s}» назначается на клавишу {k} и сохраняется для класса {c}.',
            'In game: "{s}" is bound to {k} and saved for the {c}.')),
        e(t('У грі: комірка {k} класу {c} стає порожньою.', 'В игре: ячейка {k} класса {c} становится пустой.',
            'In game: slot {k} of the {c} is emptied.')))
    book = ('<link rel="stylesheet" href="../assets/img/book.css">'
            '<div class="bk-scroll"><div class="bk-stage"><div class="bk" %s>%s%s%s%s</div></div></div>%s'
            '<div class="bk-toast" role="status" hidden><span></span><button type="button" aria-label="OK">✕</button></div>'
            '<div class="bk-tip" hidden></div>') % (
        templates, marks, layers, ''.join(out), cfgtab, dialog)

    note = t(
        '<p>Це ігрова книга (клавіша <b>F1</b>), перенесена з коду мода. Закладки, класи, сторінки заклинань і хотбар працюють; кнопки, що в грі виконують дію, пояснюють, що саме сталося б. Тексти — з гри (переклад наш), тому подекуди розходяться з кодом: точні числа дивись на сторінках класів.</p>',
        '<p>Это игровая книга (клавиша <b>F1</b>), перенесённая из кода мода. Закладки, классы, страницы заклинаний и хотбар работают; кнопки, которые в игре выполняют действие, объясняют, что именно произошло бы. Тексты — из игры (перевод наш), поэтому кое-где расходятся с кодом: точные числа смотри на страницах классов.</p>',
        '<p>This is the in-game book (<b>F1</b>), ported from the mod’s code. Bookmarks, classes, spell pages and the hotbar work; buttons that do something in the game tell you what would happen. The texts are the game’s own, so here and there they differ from the code: see the class pages for exact numbers.</p>')
    foot = '<p class="note" data-guidenote hidden>%s</p>' % t(
        'Сторінка «Guide» у самій грі порожня. Тут на ній два аркуші-підказки з файлів мода, які гра зараз не показує. Кнопки «Achievements» і «How to Play» у грі вимкнені.',
        'Страница «Guide» в самой игре пуста. Здесь на ней два листа-подсказки из файлов мода, которые игра сейчас не показывает. Кнопки «Achievements» и «How to Play» в игре отключены.',
        'The “Guide” page is empty in the game itself. Here it carries two help sheets from the mod’s files that the game does not currently show. The “Achievements” and “How to Play” buttons are disabled in game.')
    return note + book + '<script src="../assets/img/book.js"></script>' + foot


if __name__ == '__main__':
    extract(sys.argv[1])
    print('book art and book.json written')

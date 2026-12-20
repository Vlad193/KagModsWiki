#!/usr/bin/env python3
"""Put a spoiler warning in front of the full ros3 wiki.

ros3/index.html becomes a language redirect to <lang>/spoilers.html; the English home moves to
ros3/en/index.html and every link to it follows. Run after building ros3 and after add_home_button.py.
Safe to run repeatedly.
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.join(ROOT, 'ros3')

TEXT = {
    'en': ('en', 'Spoiler warning', 'Spoilers ahead',
           'This wiki describes the whole game: hidden mechanics, secret places, rare items and what happens at night. '
           'Reading it will take away the pleasure of discovering these things yourself.',
           'If you are only starting, the beginner guide gives you everything you need without the secrets.',
           'I agree, show everything', 'Open the beginner guide'),
    'ua': ('uk', 'Попередження про спойлери', 'Спойлери попереду',
           'Ця вікі описує всю гру: приховані механіки, таємні місця, рідкісні предмети й те, що стається вночі. '
           'Прочитавши її, ви втратите радість відкривати це самі.',
           'Якщо ви тільки починаєте, у посібнику для початківців є все потрібне без таємниць.',
           'Згоден, показати все', 'Відкрити посібник для початківців'),
    'ru': ('ru', 'Предупреждение о спойлерах', 'Впереди спойлеры',
           'Эта вики описывает всю игру: скрытые механики, тайные места, редкие предметы и то, что случается ночью. '
           'Прочитав её, вы лишитесь радости открывать это самостоятельно.',
           'Если вы только начинаете, в руководстве для новичков есть всё нужное без секретов.',
           'Согласен, показать всё', 'Открыть руководство для новичков'),
}

GATE = ('<!DOCTYPE html>\n<html lang="{code}"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>'
        '<link rel="stylesheet" href="../assets/style.css"><link rel="stylesheet" href="../../assets/mods.css">'
        '<style>body{{display:flex;min-height:100vh;align-items:center;justify-content:center;margin:0;padding-top:var(--top)}}'
        '.gate{{max-width:760px;margin:24px;padding:32px;border:1px solid var(--line,#444);border-radius:10px;background:var(--panel,#1c1c22)}}'
        '.gate h1{{margin-top:0}}.gate .row{{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}}'
        '.gate a{{padding:10px 18px;border-radius:6px;text-decoration:none;border:1px solid currentColor}}'
        '.gate a.go{{background:#e6b85c;color:#111;border-color:#e6b85c;font-weight:bold}}</style></head>'
        '<body data-gate="1">{header}<div class="gate"><h1>&#9888; {head}</h1><p>{p1}</p><p>{p2}</p>'
        '<div class="row"><a class="go" href="{safe}">{no}</a><a href="index.html">{yes}</a></div></div>'
        '<script src="../../assets/mods.js"></script></body></html>\n')

REDIRECT = ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>Realm of Secrets 3</title>'
            '<meta http-equiv="refresh" content="1;url=en/spoilers.html">'
            '<script>var l="en";try{{l=localStorage.getItem("kagModsLang")||""}}catch(e){{}}'
            'if(!/^(en|ua|ru)$/.test(l)){{var n=(navigator.language||"en").slice(0,2).toLowerCase();'
            'l=n==="uk"?"ua":n==="ru"?"ru":"en"}}'
            'location.replace(l+"/spoilers.html")</script></head>'
            '<body data-gate="1"><p><a href="en/spoilers.html">English</a> · <a href="ua/spoilers.html">Українська</a> · '
            '<a href="ru/spoilers.html">Русский</a></p></body></html>\n')


EYE = ('M480-320q75 0 127.5-52.5T660-500q0-75-52.5-127.5T480-680q-75 0-127.5 52.5T300-500q0 75 52.5 127.5T480-320Zm0-72q-45 0-76.5-31.5T372-500q0-45 31.5-76.5T480-608q45 0 76.5 31.5T588-500q0 45-31.5 76.5T480-392Zm0 192q-146 0-266-81.5T40-500q54-137 174-218.5T480-800q146 0 266 81.5T920-500q-54 137-174 218.5T480-200Zm0-300Zm0 220q113 0 207.5-59.5T832-500q-50-101-144.5-160.5T480-720q-113 0-207.5 59.5T128-500q50 101 144.5 160.5T480-280Z')


def read(path):
    with open(path, encoding='utf-8', newline='') as f:
        return f.read()


def write(path, text):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(text)


# 1. the English home moves into en/ (only right after a fresh build)
root_index = os.path.join(WIKI, 'index.html')
text = read(root_index)
if 'data-gate' not in text:
    text = text.replace('href="../index.html"', 'href="../../index.html"')
    text = re.sub(r'(href|src)="\.\./assets/', r'\1="../../assets/', text)
    text = re.sub(r'(href|src)="assets/', r'\1="../assets/', text)
    text = text.replace('url(assets/', 'url(../assets/')
    text = re.sub(r'(href|src)="en/', r'\1="', text)
    text = re.sub(r'href="(ua|ru)/', r'href="../\1/', text)
    text = text.replace('data-root="en/"', 'data-root=""')
    write(os.path.join(WIKI, 'en', 'index.html'), text)

# (also repairs a home page moved by an earlier version of this script)
home = os.path.join(WIKI, 'en', 'index.html')
fixed = read(home).replace('url(assets/', 'url(../assets/')
write(home, fixed)

# 2. links to the old English home
for lang in ('en', 'ua', 'ru'):
    folder = os.path.join(WIKI, lang)
    target = 'index.html' if lang == 'en' else '../en/index.html'
    for name in os.listdir(folder):
        if not name.endswith('.html') or name == 'spoilers.html':
            continue
        path = os.path.join(folder, name)
        old = read(path)
        new = old.replace('href="../index.html"', 'href="%s"' % target)
        if 'data-spoil' not in new:
            new = re.sub(r'(<nav id="tree"><a class="home[^"]*" href="[^"]*">.*?</a>)', lambda m: m.group(1) + (
                '<a class="home" data-spoil="1" href="spoilers.html"><svg class="mi" viewBox="0 -960 960 960" aria-hidden="true">'
                '<path d="%s"/></svg>%s</a>' % (EYE, TEXT[lang][1])), new, count=1, flags=re.S)
        if new != old:
            write(path, new)

# 2b. a warning block under the banner of each home page
BOX = {
    'en': ('This wiki reveals the whole game: secrets, hidden places and rare items. If you are only starting, use the beginner guide instead.',
           'Go to the beginner guide'),
    'ua': ('Ця вікі розкриває всю гру: таємниці, приховані місця й рідкісні предмети. Якщо ви тільки починаєте, скористайтеся посібником для початківців.',
           'Перейти до посібника для початківців'),
    'ru': ('Эта вики раскрывает всю игру: секреты, скрытые места и редкие предметы. Если вы только начинаете, воспользуйтесь руководством для новичков.',
           'Перейти к руководству для новичков'),
}
for lang, (msg, btn) in BOX.items():
    path = os.path.join(WIKI, lang, 'index.html')
    text = read(path)
    if 'data-spoilbox' not in text:
        box = ('<div class="warn" data-spoilbox="1"><b>%s</b> %s<div class="cta" style="justify-content:flex-start;margin-top:12px">'
               '<a href="../../ros3ns/%sindex.html">%s</a></div></div>' % (TEXT[lang][2], msg, '' if lang == 'en' else lang + '/', btn))
        text = text.replace('<h2>', box + '<h2>', 1)
        write(path, text)

# 3. warning pages (same header as the other pages, minus menu and search) and the redirect
def header(lang):
    page = read(os.path.join(WIKI, lang, 'about.html'))
    allmods = re.search(r'<a class="allmods".*?</a>', page, re.S).group(0)
    brand = re.search(r'<a class="brand" href="[^"]*">(.*?)</a>', page, re.S).group(1)
    langs = ''.join('<a%s href="../%s/spoilers.html">%s</a>' % (' class="on"' if l == lang else '', l, l.upper()) for l in ('en', 'ua', 'ru'))
    return '<header>%s<a class="brand" href="spoilers.html">%s</a><div class="lang">%s</div></header>' % (allmods, brand, langs)


for lang, (code, title, head, p1, p2, yes, no) in TEXT.items():
    write(os.path.join(WIKI, lang, 'spoilers.html'), GATE.format(
        code=code, title=title, head=head, p1=p1, p2=p2, yes=yes, no=no, header=header(lang),
        safe='../../ros3ns/%sindex.html' % ('' if lang == 'en' else lang + '/')))
write(root_index, REDIRECT.format())
print('ros3: spoiler gate in place')

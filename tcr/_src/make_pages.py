#!/usr/bin/env python3
"""Write pages/<lang>/*.html and site.json from the p_*.py modules.

    python make_pages.py          (after extract.py, guns.py and make_images.py)
"""
import io, json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen
import p_start, p_classes, p_industry, p_labs, p_build, p_war, p_world

GROUPS = [
    ('start', ('Початок', 'Начало', 'Getting started'), ['about', 'start']),
    ('factions', ('Фракції та бази', 'Фракции и базы', 'Factions and bases'), ['factions', 'bases', 'spawn', 'coins']),
    ('classes', ('Класи', 'Классы', 'Classes'), list(p_classes.CLASS_COLORS)),
    ('industry', ('Ресурси й виробництво', 'Ресурсы и производство', 'Resources and industry'), ['materials', 'mining', 'smelting', 'automation', 'druglab', 'nuclear']),
    ('building', ('Будівництво', 'Строительство', 'Building'), ['blocks', 'building']),
    ('shops', ('Майстерні', 'Мастерские', 'Workshops'), ['gunsmith', 'advancedws', 'upfshop', 'armory', 'tinkertable', 'bombshop', 'buildershop', 'construction', 'metalyard', 'wardrobe', 'library', 'nursery', 'hatshop', 'tavern', 'giftshop']),
    ('trade', ('Торгівля', 'Торговля', 'Trade'), ['merchants', 'wanderers', 'upfstore', 'ancient']),
    ('weapons', ('Зброя та захист', 'Оружие и защита', 'Weapons and armour'), ['firearms', 'upfguns', 'alien', 'special', 'ammo', 'melee', 'explosives', 'bombs', 'armor']),
    ('vehicles', ('Техніка й оборона', 'Техника и оборона', 'Vehicles and defence'), ['vehicles', 'sentries']),
    ('life', ('Препарати та їжа', 'Препараты и еда', 'Drugs and food'), ['drugs', 'food']),
    ('world', ('Світ', 'Мир', 'The world'), ['altars', 'upf', 'creatures', 'events', 'weather', 'maps']),
    ('extra', ('Додаток', 'Приложение', 'Appendix'), ['unknown']),
]

ICONS = {
    'about': 'b_banner', 'start': 'ci_peasant', 'factions': 'b_banner', 'bases': 'b_camp', 'spawn': 'b_bed', 'coins': 'coin',
    'materials': 'b_mat_ironingot', 'mining': 'b_drill', 'smelting': 'b_forge', 'automation': 'b_storage', 'druglab': 'b_druglab', 'nuclear': 'b_mat_mithrilenriched',
    'blocks': 'b_iron_door', 'building': 'b_buildershop', 'gunsmith': 'b_revolver', 'advancedws': 'b_bnak', 'upfshop': 'b_assaultrifle', 'armory': 'b_militaryhelmet',
    'tinkertable': 'b_wrench', 'bombshop': 'b_mat_fraggrenade', 'buildershop': 'b_chair', 'construction': 'b_steamtank', 'metalyard': 'b_jetfighter', 'wardrobe': 'b_classchange',
    'library': 'b_bp_chemistry', 'nursery': 'b_grain', 'hatshop': 'b_tophat', 'tavern': 'b_beer', 'giftshop': 'b_crown', 'merchants': 'b_merchant', 'wanderers': 'b_hobo',
    'upfstore': 'b_phone', 'ancient': 'b_ancientmanipulator', 'firearms': 'b_rifle', 'upfguns': 'b_carbine', 'alien': 'b_chargerifle', 'special': 'b_bazooka',
    'ammo': 'b_mat_rifleammo', 'melee': 'b_katana', 'explosives': 'b_mine', 'bombs': 'b_mat_mininuke', 'armor': 'b_bulletproofvest', 'vehicles': 'b_bomber',
    'sentries': 'b_gatlinggun', 'drugs': 'b_stim', 'food': 'b_cake', 'altars': 'b_altar', 'upf': 'b_soldierchicken', 'creatures': 'b_badger', 'events': 'b_meteor',
    'weather': 'b_lantern', 'maps': 'b_binoculars', 'unknown': 'b_paper',
}


def build():
    pages = {pid: (title, blurb, short, blocks) for pid, title, blurb, short, blocks in gen.PAGES}
    listed = [pid for _, _, ids in GROUPS for pid in ids]
    assert sorted(listed) == sorted(pages), (set(listed) ^ set(pages))
    for i, lang in enumerate(gen.LANGS):
        folder = os.path.join(HERE, 'pages', lang)
        shutil.rmtree(folder, ignore_errors=True)
        os.makedirs(folder)
        for pid, (title, blurb, short, blocks) in pages.items():
            meta = '<!-- title: %s | blurb: %s%s -->\n' % (gen.t(title, lang), gen.t(blurb, lang), ' | short: ' + gen.t(short, lang) if short else '')
            body = '\n'.join(b(lang) for b in blocks)
            open(os.path.join(folder, pid + '.html'), 'w', encoding='utf-8', newline='\n').write(meta + body + '\n')

    meta = {}
    for pid in pages:
        icon = ICONS.get(pid)
        if pid in p_classes.CLASS_COLORS:
            color, blob = p_classes.CLASS_COLORS[pid]
            meta[pid] = {'color': color, 'icon': 'ci_%s.png' % blob}
        elif icon and gen.has('i_' + icon.replace('b_', '', 1) + '.png'):
            meta[pid] = {'icon': 'i_' + icon.replace('b_', '', 1) + '.png'}
        elif icon and gen.has(icon + '.png'):
            meta[pid] = {'icon': icon + '.png'}
        else:
            print('no icon for', pid)

    def three(ua, ru, en):
        return {'ua': ua, 'ru': ru, 'en': en}

    heroes = ''.join('<img src="%sassets/img/c_%s.png" alt="" style="image-rendering:pixelated;vertical-align:bottom;margin:0 6px">' % ('{up}', c)
                     for c in ('builder', 'knight', 'engineer', 'royalguard', 'juggernaut', 'hazmat', 'ninja', 'exosuit'))
    text = three('Вікі моду Territory Control: Reforged для King Arthur’s Gold: фракції, виробництво, зброя, техніка, препарати й боги.',
                 'Вики мода Territory Control: Reforged для King Arthur’s Gold: фракции, производство, оружие, техника, препараты и боги.',
                 'Wiki of the Territory Control: Reforged mod for King Arthur’s Gold: factions, industry, weapons, vehicles, drugs and gods.')
    site = {
        'name': 'Territory Control', 'badge': 'Reforged', 'short': 'TC: Reforged',
        'tagline': {l: text[l] + '<br><br>' + heroes.replace('{up}', '' if l == 'ua' else '../') for l in text},
        'footer': three('Складено з коду та конфігів мода Territory Control: Reforged (автор оригіналу — TFlippy та спільнота). У грі не перевірено. Спрайти належать мод­у та King Arthur’s Gold.',
                        'Составлено по коду и конфигам мода Territory Control: Reforged (автор оригинала — TFlippy и сообщество). В игре не проверено. Спрайты принадлежат моду и King Arthur’s Gold.',
                        'Compiled from the code and configs of Territory Control: Reforged (originally by TFlippy and the community). Not tested in game. Sprites belong to the mod and King Arthur’s Gold.'),
        'cta': [{'page': 'start', 'label': three('Почати грати', 'Начать играть', 'Start playing')},
                {'page': 'firearms', 'label': three('Зброя', 'Оружие', 'Weapons')}],
        'featured': 'classes', 'featured_title': three('Класи', 'Классы', 'Classes'),
        'groups': [{'id': g, 'title': three(*title), 'pages': ids} for g, title, ids in GROUPS],
        'pages': meta,
    }
    json.dump(site, open(os.path.join(HERE, 'site.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(pages), 'pages')


build()


def prune():
    """Keep only the pictures some page or site.json refers to."""
    import glob, re
    text = open(os.path.join(HERE, 'site.json'), encoding='utf-8').read()
    for f in glob.glob(os.path.join(HERE, 'pages', '*', '*.html')):
        text += open(f, encoding='utf-8').read()
    used = set(re.findall(r'[\w+\-.]+\.png', text))
    gone = 0
    for f in os.listdir(os.path.join(HERE, 'img')):
        if f not in used:
            os.remove(os.path.join(HERE, 'img', f))
            gone += 1
    print('pictures kept:', len(os.listdir(os.path.join(HERE, 'img'))), 'removed:', gone)


prune()

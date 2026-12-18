def tr(ua, ru, en):
    return {'ua': ua, 'ru': ru, 'en': en}


def group(gid, title, pages):
    return {'id': gid, 'title': title, 'pages': pages.split()}


SITE = {
    'name': 'Realm of Secrets', 'badge': '3', 'version': 'v13', 'short': 'RoS3',
    'tagline': tr(
        "Вікі моду для King Arthur's Gold: тіло з окремими частинами, магія, ремесло й таємниці світу."
        '<br><img src="assets/img/home_bodies.png" alt="" style="image-rendering:pixelated;max-width:100%;margin-top:14px">',
        "Вики мода для King Arthur's Gold: тело из отдельных частей, магия, ремесло и тайны мира."
        '<br><img src="assets/img/home_bodies.png" alt="" style="image-rendering:pixelated;max-width:100%;margin-top:14px">',
        "Wiki for a King Arthur's Gold mod: a body made of parts, magic, crafting and the secrets of the world."
        '<br><img src="assets/img/home_bodies.png" alt="" style="image-rendering:pixelated;max-width:100%;margin-top:14px">'),
    'footer': tr('Складено з коду моду ROS_v13. У грі не перевірено.',
                 'Составлено по коду мода ROS_v13. В игре не проверено.',
                 'Compiled from the ROS_v13 mod code. Not tested in game.'),
    'cta': [{'page': 'start', 'label': tr('Почати грати', 'Начать играть', 'Start playing')},
            {'page': 'spells', 'label': tr('Обрати школу магії', 'Выбрать школу магии', 'Choose a magic school')}],
    'featured': 'schools',
    'featured_title': tr('Школи магії', 'Школы магии', 'Schools of magic'),
    'groups': [
        group('begin', tr('Початок', 'Начало', 'Getting started'), 'about start controls'),
        group('body', tr('Тіло', 'Тело', 'Body'), 'bodies damage surgery food'),
        group('magic', tr('Магія', 'Магия', 'Magic'), 'magic spells books'),
        group('schools', tr('Школи', 'Школы', 'Schools'), 'soul spirit blood nature heat light dark'),
        group('gear', tr('Спорядження', 'Снаряжение', 'Equipment'), 'weapons armour staffs ward enchants'),
        group('craft', tr('Ремесло', 'Ремесло', 'Crafting'), 'build recipes metal alchemy anvil blocks'),
        group('secrets', tr('Вівтар і наука', 'Алтарь и наука', 'Altar and research'), 'altar research'),
        group('items', tr('Припаси', 'Припасы', 'Supplies'), 'sources jars'),
        group('world', tr('Світ', 'Мир', 'World'), 'world nights crown plants animals ghosts beings'),
        group('extra', tr('Додаток', 'Приложение', 'Appendix'), 'unknown'),
    ],
    'pages': {pid: {'color': colour, 'icon': 'p_%s.png' % pid} for pid, colour in (
        ('soul', '#6fe6e6'), ('spirit', '#c9f0c9'), ('blood', '#ff6a4d'), ('nature', '#b5e24e'),
        ('heat', '#ffb65c'), ('light', '#ffe98a'), ('dark', '#b183e8'))},
}
for g in SITE['groups']:                        # every other page gets an icon too, without a colour of its own
    for pid in g['pages']:
        SITE['pages'].setdefault(pid, {'icon': 'p_%s.png' % pid})

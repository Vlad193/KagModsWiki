def tr(ua, ru, en):
    return {'ua': ua, 'ru': ru, 'en': en}


def group(gid, title, pages):
    return {'id': gid, 'title': title, 'pages': pages.split()}


IMG = '<br><img src="assets/img/home_bodies.png" alt="" style="image-rendering:pixelated;max-width:100%;margin-top:14px">'

SITE = {
    'name': 'Realm of Secrets', 'badge': '3', 'version': 'v14', 'short': 'RoS3',
    'tagline': tr(
        "Вікі моду для King Arthur's Gold: тіло з окремих частин, виживання й перші кроки в Realm of Secrets 3." + IMG,
        "Вики мода для King Arthur's Gold: тело из отдельных частей, выживание и первые шаги в Realm of Secrets 3." + IMG,
        "Wiki for a King Arthur's Gold mod: a body made of parts, survival and the first steps in Realm of Secrets 3." + IMG),
    'footer': tr('Складено з коду моду ROS_v14. У грі не перевірено.',
                 'Составлено по коду мода ROS_v14. В игре не проверено.',
                 'Compiled from the ROS_v14 mod code. Not tested in game.'),
    'cta': [{'page': 'start', 'label': tr('Почати грати', 'Начать играть', 'Start playing')},
            {'page': 'craft', 'label': tr('Перший крафт', 'Первый крафт', 'First crafting')}],
    'groups': [
        group('begin', tr('Початок', 'Начало', 'Getting started'), 'about start controls health food craft night'),
    ],
    'pages': {},
}
for g in SITE['groups']:
    for pid in g['pages']:
        SITE['pages'].setdefault(pid, {'icon': 'p_%s.png' % pid})

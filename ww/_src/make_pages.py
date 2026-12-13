#!/usr/bin/env python3
"""Write pages/<lang>/*.html and site.json.

    python -I make_pages.py
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from descriptions import D
import make_book

LANGS = ('ua', 'ru', 'en')
SPELLS = json.load(open(os.path.join(HERE, 'spells.json'), encoding='utf-8'))
PAGES = {}   # id -> (meta per lang, body function)


def t(*v):
    """(ua, ru, en) -> picks the current language."""
    return v[L]


L = 0

CLASSES = [  # page, json key, HP, mana, regen, colour
    ('wizard', 'Wizard', 75, 150, 3, '#5aa9e6'),
    ('necromancer', 'Necromancer', 100, 100, 4, '#a678d6'),
    ('druid', 'Druid', 70, 150, 4, '#7fc25a'),
    ('swordcaster', 'SwordCaster', 90, 100, 3, '#6fe0e6'),
    ('entropist', 'Entropist', 75, 200, 2, '#e6e05a'),
    ('priest', 'Priest', 85, 150, 4, '#f0d9a0'),
    ('shaman', 'Shaman', 80, 125, 4, '#e6884a'),
    ('paladin', 'Paladin', 100, 250, 3, '#e6b85c'),
    ('jester', 'Jester', 80, 150, 3, '#e66fa8'),
    ('warlock', 'Warlock', 80, 100, 0, '#d8503f'),
]
NAMES = {'wizard': 'Wizard', 'necromancer': 'Necromancer', 'druid': 'Druid', 'swordcaster': 'SwordCaster',
         'entropist': 'Entropist', 'priest': 'Priest', 'shaman': 'Shaman', 'paladin': 'Paladin',
         'jester': 'Jester', 'warlock': 'Warlock', 'knight': 'Knight', 'builder': 'Builder'}


def img(name, style='vertical-align:middle'):
    return '<img src="../assets/img/%s.png" alt="" style="image-rendering:pixelated;%s">' % (name, style)


def anim(sid):
    """The spell's projectile, animated by make_anims.py; spells with nothing to see have none."""
    sid = sid.replace("'", '').replace(' ', '_')   # "nature's helpers" is not a safe file name
    path = os.path.join(HERE, 'img', 'a_%s.webp' % sid)
    if not os.path.exists(path):
        return ''
    data = open(path, 'rb').read(30)
    width = 1 + int.from_bytes(data[24:27], 'little')
    style = 'display:block;margin:0 0 6px;' + ('width:176px' if width > 176 else 'image-rendering:pixelated')
    return '<img src="../assets/img/a_%s.webp" alt="" loading="lazy" style="%s">' % (sid, style)


def anim_note():
    return t('<p class="note">Анімації відмальовані з коду мода: спрайти, шари, промені й частинки. Це не запис гри: випадковість, фізика частинок і освітлення рушія передані приблизно, фон умовний, великі поля зменшені. Заклинання без анімації нічого окремого не створюють.</p>',
             '<p class="note">Анимации отрисованы по коду мода: спрайты, слои, лучи и частицы. Это не запись игры: случайность, физика частиц и освещение движка переданы приближённо, фон условный, большие поля уменьшены. Заклинания без анимации ничего отдельного не создают.</p>',
             '<p class="note">The animations are drawn from the mod’s code: sprites, layers, beams and particles. They are not game footage: randomness, particle physics and engine lighting are approximated, the backdrop is neutral and large fields are scaled down. Spells without one create nothing separate to look at.</p>')


def table(head, rows):
    h = ''.join('<th>%s</th>' % c for c in head)
    b = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows)
    return '<div class="scroll"><table><tr>%s</tr>%s</table></div>' % (h, b)


def figures(items):
    out = ''.join('<figure style="margin:0;text-align:center">%s<figcaption style="color:var(--dim);font-size:13px">%s</figcaption></figure>'
                  % (img(i, ''), c) for i, c in items)
    return '<div style="display:flex;flex-wrap:wrap;gap:26px;align-items:flex-end">%s</div>' % out


def link(page, text=None):
    return '<a href="%s.html">%s</a>' % (page, text or NAMES.get(page, page))


def num(x):
    f = float(x.rstrip('f'))
    return ('%g' % f)


def secs(ticks):
    s = '%.1f' % (int(ticks) / 30)
    return s[:-2] if s.endswith('.0') else s


def spell_rows(key):
    rows = []
    for s in SPELLS[key]['spells']:
        if not s['id']:
            continue
        a = s['args']
        health = a[1].endswith('healthcost')
        mana = num(a[2])
        charge, cd, rng = secs(a[3]), int(a[4]), float(a[5].rstrip('f'))
        flags = a[6:]
        full = 'true' in flags
        k = '%s.%s' % (key, s['id'])
        text = t(*(D[k] if k in D else D[s['id']]))
        rows.append([
            anim(s['id']) + img('sp_%d' % s['frame']) + ' <b>%s</b>' % s['name'],
            ('<b>%s HP</b>' % mana) if health else mana,
            charge + ('' if full else '*'),
            ('%d' % cd) if cd else '—',
            ('%g' % round(rng / 8)) if rng >= 16 else '—',
            text,
        ])
    return rows


def spell_table(key):
    head = [t('Заклинання', 'Заклинание', 'Spell'), t('Мана', 'Мана', 'Mana'),
            t('Заряд, с', 'Заряд, с', 'Charge, s'), t('Відкат, с', 'Откат, с', 'Cooldown, s'),
            t('Дальність, блоки', 'Дальность, блоки', 'Range, blocks'), t('Що робить', 'Что делает', 'What it does')]
    note = t('<p class="note">Зірочка: можна відпустити вже з третини заряду (слабший ефект). Решту треба зарядити повністю. Якщо тримати далі, настає перезаряд (утричі довше за звичайний заряд).</p>',
             '<p class="note">Звёздочка: можно отпустить уже с трети заряда (эффект слабее). Остальные надо зарядить полностью. Если держать дальше, наступает перезаряд (втрое дольше обычного заряда).</p>',
             '<p class="note">Asterisk: may be released from a third of the charge (weaker). The rest need a full charge. Keep holding for an overcharge (three times the normal charge).</p>')
    return anim_note() + table(head, spell_rows(key)) + note


def page(pid, title, blurb, body, short=None):
    PAGES[pid] = (title, blurb, body, short)


def class_page(pid, key, hp, mana, regen, role, intro, how, tips):
    def body():
        regen_text = t('не відновлюється сама', 'сама не восстанавливается', 'does not regenerate') if not regen else \
            t('%d/с' % regen, '%d/с' % regen, '%d/s' % regen)
        stats = table([t('Здоров’я', 'Здоровье', 'Health'), t('Мана', 'Мана', 'Mana'), t('Відновлення', 'Восстановление', 'Regen')],
                      [['%d HP' % hp, str(mana), regen_text]])
        return ('<p>%s %s</p><p>%s</p>' % (img('c_' + pid, 'float:right;margin:0 0 8px 16px'), t(*intro), t(*role))
                + stats
                + '<h3>%s</h3><p>%s</p>' % (t('Як грати', 'Как играть', 'How to play'), t(*how))
                + '<h3>%s</h3>' % t('Заклинання', 'Заклинания', 'Spells') + spell_table(key)
                + '<h3>%s</h3><ul>%s</ul>' % (t('Поради', 'Советы', 'Tips'), ''.join('<li>%s</li>' % t(*x) for x in tips)))
    name = NAMES[pid]
    page(pid, ('%s — %s' % (name, role_short[pid][0]), '%s — %s' % (name, role_short[pid][1]), '%s — %s' % (name, role_short[pid][2])),
         role_short[pid], body, name)


role_short = {
    'wizard': ('універсальний маг', 'универсальный маг', 'all-round mage'),
    'necromancer': ('нежить і зони', 'нежить и зоны', 'undead and area'),
    'druid': ('природа й підтримка', 'природа и поддержка', 'nature and support'),
    'swordcaster': ('мечі та мобільність', 'мечи и мобильность', 'swords and mobility'),
    'entropist': ('осколки й нестабільність', 'осколки и нестабильность', 'shards and instability'),
    'priest': ('світло й лікування', 'свет и лечение', 'light and healing'),
    'shaman': ('тотеми та стихії', 'тотемы и стихии', 'totems and elements'),
    'paladin': ('танк і святиня', 'танк и святыня', 'holy tank'),
    'jester': ('хаос і трюки', 'хаос и трюки', 'chaos and tricks'),
    'warlock': ('кров замість мани', 'кровь вместо маны', 'blood for mana'),
}

# ------------------------------------------------------------------ class pages
class_page('wizard', 'Wizard', 75, 150, 3,
    ('Вогонь, лід, блискавка, захист і лікування в одному наборі — 19 заклинань.',
     'Огонь, лёд, молния, защита и лечение в одном наборе — 19 заклинаний.',
     'Fire, ice, lightning, defence and healing in one kit: 19 spells.'),
    ('Це клас, яким ти з’являєшся за замовчуванням.', 'Этот класс выдаётся по умолчанию.', 'This is the class you spawn as by default.'),
    ('Тримай дешеву <b>Orb</b> для тиску, а дороге (Fireball, Meteor, Circle of Flames) — на момент, коли ворог заморожений чи заслаб. <b>Ball of Frost</b> біля урвища вбиває сама: заморожений падає.',
     'Держи дешёвую <b>Orb</b> для давления, а дорогое (Fireball, Meteor, Circle of Flames) — на момент, когда враг заморожен или ослаб. <b>Ball of Frost</b> у обрыва убивает сама: замороженный падает.',
     'Pressure with the cheap <b>Orb</b> and save the big spells (Fireball, Meteor, Circle of Flames) for a frozen or weakened enemy. <b>Ball of Frost</b> near a cliff kills by itself: a frozen player falls.'),
    [('Свого Heal вистачає лише з перезарядом — і він удвічі слабший за союзний.', 'Себя Heal лечит только с перезарядом — и вдвое слабее, чем союзника.', 'Heal reaches yourself only when overcharged, at half strength.'),
     ('Revive коштує 75 мани — половину запасу; тримай запас, коли союзники ризикують.', 'Revive стоит 75 маны — половину запаса; держи запас, когда союзники рискуют.', 'Revive costs 75 mana, half your pool: keep it in reserve when allies take risks.')])

class_page('necromancer', 'Necromancer', 100, 100, 4,
    ('Темний володар: прикликає мерців і заливає проходи зонними заклинаннями.', 'Тёмный властелин: призывает мертвецов и заливает проходы заклинаниями по площади.', 'The dark lord: raises the dead and floods passages with area spells.'),
    ('Найміцніший із «тендітних»: 100 HP і відновлення 4/с.', 'Самый крепкий из «хрупких»: 100 HP и восстановление 4/с.', 'Sturdy for a caster: 100 HP and 4 mana per second.'),
    ('Постав кілька зомбі між собою й ворогом, а коли той зав’язне — накривай <b>Arrow Rain</b> чи <b>Black Hole</b>. <b>Teleport Blocker</b> відрізає втечу.',
     'Поставь несколько зомби между собой и врагом, а когда он увязнет — накрывай <b>Arrow Rain</b> или <b>Black Hole</b>. <b>Teleport Blocker</b> отрезает бегство.',
     'Put zombies between you and the enemy, then drop <b>Arrow Rain</b> or <b>Black Hole</b> once they are stuck. A <b>Teleport Blocker</b> cuts off the escape.'),
    [('Ворожий Counter Spell боляче б’є по нежиті — не скупчуй її.', 'Вражеский Counter Spell больно бьёт по нежити — не скучивай её.', 'An enemy Counter Spell hits undead hard: do not bunch them up.'),
     ('Unholy Resurrection повертає союзника привидом — це не те саме, що Revive.', 'Unholy Resurrection возвращает союзника призраком — это не то же, что Revive.', 'Unholy Resurrection brings an ally back as a wraith, not the same as Revive.')])

class_page('druid', 'Druid', 70, 150, 4,
    ('Охоронець природи: дешеві спори, стіни, гриби, лікувальні паростки.', 'Хранитель природы: дешёвые споры, стены, грибы, лечебные побеги.', 'Nature’s guardian: cheap spores, walls, shrooms and healing sprouts.'),
    ('Найменше здоров’я в грі серед магів — 70 HP.', 'Наименьшее здоровье среди магов — 70 HP.', 'The lowest health of the casters: 70 HP.'),
    ('Шкода невелика, зате все дешеве й швидке: тримай тунелі шипами, пастками й стінами, лікуйся <b>Nature’s Remedy</b>.',
     'Урон невелик, зато всё дешёвое и быстрое: держи тоннели шипами, ловушками и стенами, лечись <b>Nature’s Remedy</b>.',
     'Damage is small but everything is cheap and fast: hold tunnels with spikes, traps and walls, heal with <b>Nature’s Remedy</b>.'),
    [('Mossy Veil + Dancing Shroom можуть дати мохового голема.', 'Mossy Veil + Dancing Shroom могут дать мохового голема.', 'Mossy Veil plus Dancing Shroom can produce a moss golem.'),
     ('Rock Wall годиться й як тимчасова опора в повітрі.', 'Rock Wall годится и как временная опора в воздухе.', 'A Rock Wall also works as a temporary foothold in mid-air.')])

class_page('swordcaster', 'SwordCaster', 90, 100, 3,
    ('Великий дуелянт: прості удари клинками, гак і відбиття.', 'Великий дуэлянт: простые удары клинками, крюк и отражение.', 'The grand duellist: blunt blade spells, a hook and a parry.'),
    ('Дуже рухливий: Vectorial Dash безкоштовний, Hook тягне тебе, куди треба.', 'Очень подвижный: Vectorial Dash бесплатный, Hook тянет тебя куда нужно.', 'Very mobile: Vectorial Dash is free and Hook pulls you where you need.'),
    ('Тисни, а коли ворог відкрився — <b>Executioner</b> або <b>Flame Slash</b> впритул. <b>Parry</b> повертає чужі снаряди власнику.',
     'Дави, а когда враг открылся — <b>Executioner</b> или <b>Flame Slash</b> вплотную. <b>Parry</b> возвращает чужие снаряды хозяину.',
     'Keep pressing, then <b>Executioner</b> or <b>Flame Slash</b> when the enemy is open. <b>Parry</b> sends projectiles back.'),
    [('Bladed Shell ранить і тебе; бар’єри чарівника й друїда її спиняють.', 'Bladed Shell ранит и тебя; барьеры волшебника и друида её останавливают.', 'Bladed Shell hurts you too, and wizard or druid barriers stop it.')])

class_page('entropist', 'Entropist', 75, 200, 2,
    ('Вигнанець-відступник: найбільший запас мани й найповільніше відновлення.', 'Изгнанник-отступник: большой запас маны и самое медленное восстановление.', 'The exiled renegade: a deep mana pool that refills slowly.'),
    ('Єдиний клас з осколками та власними «режимами».', 'Единственный класс с осколками и собственными «режимами».', 'The only class with shards and its own modes.'),
    ('Накопичуй ману перед атакою. <b>Crystallize</b> ставить осколки, <b>Shards Polarity</b> міняє захист на напад, <b>Dematerialize</b> перетворює осколок назад на 20 мани.',
     'Копи ману перед атакой. <b>Crystallize</b> ставит осколки, <b>Shards Polarity</b> меняет защиту на атаку, <b>Dematerialize</b> превращает осколок обратно в 20 маны.',
     'Bank mana before attacking. <b>Crystallize</b> makes shards, <b>Shards Polarity</b> flips them to offence, <b>Dematerialize</b> turns one back into 20 mana.'),
    [('Negentropy (180 мани) варто робити на початку раунду біля обеліска.', 'Negentropy (180 маны) стоит делать в начале раунда у обелиска.', 'Cast Negentropy (180 mana) early in the round by an obelisk.'),
     ('Burn — це вікно шаленого натиску: вмикай із повною шкалою. Обеліск під час нього не живить.', 'Burn — окно бешеного натиска: включай с полной шкалой. Обелиск во время него не питает.', 'Burn is an all-out window: start it with a full bar. An obelisk will not feed you during it.')])

class_page('priest', 'Priest', 85, 150, 4,
    ('Божественний інквізитор: лікує команду й карає світлом.', 'Божественный инквизитор: лечит команду и карает светом.', 'The divine inquisitor: heals the team and smites with light.'),
    ('Повільні, але вагомі заклинання; сила — в союзниках поруч.', 'Медленные, но весомые заклинания; сила — в союзниках рядом.', 'Slow, heavy spells; the strength is in the allies around you.'),
    ('Тримайся з групою: <b>Damage Aura</b> роздає баф шкоди, <b>Regeneration</b> і <b>Emergency Teleport</b> рятують, <b>Divine Shield</b> накриває всіх.',
     'Держись с группой: <b>Damage Aura</b> раздаёт бафф урона, <b>Regeneration</b> и <b>Emergency Teleport</b> спасают, <b>Divine Shield</b> накрывает всех.',
     'Stay with the group: <b>Damage Aura</b> hands out the damage buff, <b>Regeneration</b> and <b>Emergency Teleport</b> save lives, <b>Divine Shield</b> covers everyone.'),
    [('Дорогі заклинання швидко з’їдають ману — обирай: лікувати чи бити.', 'Дорогие заклинания быстро съедают ману — выбирай: лечить или бить.', 'Expensive spells drain you fast: choose between healing and damage.')])

class_page('shaman', 'Shaman', 80, 125, 4,
    ('Оракул предків: тотеми, вода, вогонь і блискавки.', 'Оракул предков: тотемы, вода, огонь и молнии.', 'The ancestors’ oracle: totems, water, fire and lightning.'),
    ('Мішаний набір під будь-який стиль, 18 заклинань.', 'Смешанный набор под любой стиль, 18 заклинаний.', 'A mixed kit for any style: 18 spells.'),
    ('Мокрий ворог отримує на третину більше від блискавки та льоду: спершу <b>Water Bolt</b>, потім струм. Тотеми став там, куди не добіжать миттєво, — ворог піде їх ламати.',
     'Мокрый враг получает на треть больше от молнии и льда: сначала <b>Water Bolt</b>, потом ток. Тотемы ставь там, куда не добегут мгновенно, — враг пойдёт их ломать.',
     'Wet targets take a third more from lightning and ice: <b>Water Bolt</b> first, then shock. Place totems out of easy reach, as enemies will come to break them.'),
    [('Water Barrier вимикає Flame Orb і Lava Shot.', 'Water Barrier отключает Flame Orb и Lava Shot.', 'Water Barrier disables Flame Orb and Lava Shot.'),
     ('Mass Freeze заморожує й тебе — перезаряди або тікай осторонь.', 'Mass Freeze замораживает и тебя — перезаряди или держись в стороне.', 'Mass Freeze catches you too; overcharge it to thaw sooner.')])

class_page('paladin', 'Paladin', 100, 250, 3,
    ('Фатальний тамплієр: найбільше здоров’я й мани, святі удари.', 'Роковой тамплиер: больше всего здоровья и маны, святые удары.', 'The fateful templar: the most health and mana, holy blows.'),
    ('Танк ближнього бою; лікує, благословляє й піднімає союзників Лицарями.', 'Танк ближнего боя; лечит, благословляет и поднимает союзников Рыцарями.', 'A close-range tank that heals, blesses and raises allies as Knights.'),
    ('Підходь під прикриттям, бий <b>Faith Glaive</b> впритул, здалеку — <b>Templar Hammer</b>. <b>Humility</b> не дає ворогу лікуватися.',
     'Подходи под прикрытием, бей <b>Faith Glaive</b> вплотную, издалека — <b>Templar Hammer</b>. <b>Humility</b> не даёт врагу лечиться.',
     'Close in carefully, swing <b>Faith Glaive</b> point-blank and throw <b>Templar Hammer</b> from afar. <b>Humility</b> stops enemy healing.'),
    [('Аур (Tau, Sigma, Omega), про які згадують підказки в грі, у наборі немає — див. ' + link('unknown', 'Невідоме') + '.',
      'Аур (Tau, Sigma, Omega), о которых говорят подсказки в игре, в наборе нет — см. ' + link('unknown', 'Неизвестное') + '.',
      'The auras (Tau, Sigma, Omega) mentioned by in-game tips are not in the kit: see ' + link('unknown', 'Unknown') + '.')])

class_page('jester', 'Jester', 80, 150, 3,
    ('Спритний трюкач: бомби, карти, газ і несподіванки.', 'Ловкий трюкач: бомбы, карты, газ и сюрпризы.', 'The deft trickster: bombs, cards, gas and surprises.'),
    ('Збиває з пантелику й розкидає ворогів.', 'Сбивает с толку и разбрасывает врагов.', 'Confuses and scatters enemies.'),
    ('<b>Air Horn</b> зіштовхує з урвищ і відбиває снаряди, <b>BOB-omb</b> виганяє з укриття, <b>Flower Pad</b> — твій шлях угору.',
     '<b>Air Horn</b> сталкивает с обрывов и отбивает снаряды, <b>BOB-omb</b> выгоняет из укрытия, <b>Flower Pad</b> — твой путь вверх.',
     '<b>Air Horn</b> pushes off ledges and deflects, <b>BOB-omb</b> flushes out cover, <b>Flower Pad</b> is your way up.'),
    [('Shape Shift дає випадковий клас (крім Jester) зі збереженням здоров’я — це рулетка.', 'Shape Shift даёт случайный класс (кроме Jester) с сохранением здоровья — это рулетка.', 'Shape Shift gives a random class (never Jester) with your current health: a gamble.')])

class_page('warlock', 'Warlock', 80, 100, 0,
    ('Посланець забороненого: мана не відновлюється сама, а нестачу ти платиш здоров’ям.', 'Посланник запретного: мана не восстанавливается, а нехватку ты оплачиваешь здоровьем.', 'Emissary of the forbidden: no mana regeneration, shortfalls are paid in health.'),
    ('Клас починає з порожньою маною. Складність у грі позначена як найвища.', 'Класс начинает с пустой маной. Сложность в игре отмечена как высшая.', 'You start with no mana. The game rates this class the hardest.'),
    ('Коли мани бракує, заклинання забирає здоров’я: <b>0,5 HP за кожні 5 мани</b>. Заклинання з ціною в HP завжди платяться здоров’ям. Ману повертає шкода: близько 7 мани за 1 HP (кров’яні болти, Leech, Toxic Bolt, Shadow Burst, Shadow Spear). Якщо HP нижче 5, вони потроху повертаються.',
     'Когда маны не хватает, заклинание забирает здоровье: <b>0,5 HP за каждые 5 маны</b>. Заклинания с ценой в HP всегда оплачиваются здоровьем. Ману возвращает урон: около 7 маны за 1 HP (кровавые болты, Leech, Toxic Bolt, Shadow Burst, Shadow Spear). Если HP меньше 5, они понемногу восстанавливаются.',
     'When mana runs short the spell takes health: <b>0.5 HP per 5 mana</b>. Spells priced in HP are always paid with health. Damage gives mana back, about 7 per 1 HP (blood bolts, Leech, Toxic Bolt, Shadow Burst, Shadow Spear). Below 5 HP you slowly recover up to 5.'),
    [('Червоний курсор із ціною означає, що платиш здоров’ям.', 'Красный курсор с ценой означает, что платишь здоровьем.', 'A red cursor with a price means you are paying with health.'),
     ('Dark Ritual перед атакою перетворює шкоду на лікування.', 'Dark Ritual перед атакой превращает урон в лечение.', 'Dark Ritual before a fight turns damage into healing.')])


# ------------------------------------------------------------------ knight, builder
def knight():
    return ('<p>%s %s</p>' % (img('c_knight', 'float:right;margin:0 0 8px 16px'),
            t('Немагічний клас із ванільної гри: меч і щит. Обрати його можна біля своїх руїн («Change class») — або тебе підніме ним Паладин.',
              'Немагический класс из ванильной игры: меч и щит. Выбрать его можно у своих руин («Change class») — или тебя поднимет им Паладин.',
              'The non-magic class of the base game: sword and shield. Pick it at your ruins (“Change class”), or a Paladin raises you as one.'))
            + table([t('Здоров’я', 'Здоровье', 'Health'), t('Мана', 'Мана', 'Mana')], [['15 HP', '—']])
            + '<h3>%s</h3>' % t('Відмінність мода: таран', 'Отличие мода: таран', 'The mod’s addition: the ram')
            + '<p>%s</p>' % t('Тримай <b>Shift</b> — перед тобою з’явиться великий бар’єр. Він витрачає шкалу заряду щотіку; якщо спалити її повністю, буде штраф. Прибрати бар’єр раніше ніж за секунду не можна.',
                             'Держи <b>Shift</b> — перед тобой появится большой барьер. Он тратит шкалу заряда каждый тик; если сжечь её полностью, будет штраф. Убрать барьер раньше чем через секунду нельзя.',
                             'Hold <b>Shift</b> to raise a large barrier in front of you. It drains a charge bar every tick; emptying it costs a penalty. It cannot be dropped within the first second.')
            + '<p class="note">%s</p>' % t('Бонус шкоди з мапи (червоний кристал) Лицарю не дається.', 'Бонус урона с карты Рыцарю не даётся.', 'Knights cannot pick up the map’s damage buff.'))


def builder():
    return ('<p>%s %s</p>' % (img('c_builder', 'float:right;margin:0 0 8px 16px'),
            t('Будівельник із ванільної гри. Доступний у меню «Change class» біля руїн.',
              'Строитель из ванильной игры. Доступен в меню «Change class» у руин.',
              'The base game’s Builder, available from “Change class” at the ruins.'))
            + table([t('Здоров’я', 'Здоровье', 'Health'), t('Мана', 'Мана', 'Mana')], [['60 HP', '—']])
            + '<p>%s</p>' % t('Копає й будує: стіни, двері, платформи. Для стрімкого TDM без ресурсів це допоміжна роль — перекрити прохід магам або відкрити новий.',
                             'Копает и строит: стены, двери, платформы. Для быстрого TDM без ресурсов это вспомогательная роль — перекрыть проход магам или открыть новый.',
                             'Digs and builds: walls, doors, platforms. In a fast resource-less TDM it is a support role: block a passage from mages or open a new one.')
            + '<p class="warn">%s</p>' % t('Стартових матеріалів у матчі не видається (перевірено за кодом правил, у грі — ні).',
                                         'Стартовых материалов в матче не выдаётся (проверено по коду правил, в игре — нет).',
                                         'The rules hand out no starting materials (read from the code, not tested in game).'))


page('knight', ('Knight — меч і щит', 'Knight — меч и щит', 'Knight — sword and shield'),
     ('меч, щит і таран', 'меч, щит и таран', 'sword, shield and ram'), knight, 'Knight')
page('builder', ('Builder — будівельник', 'Builder — строитель', 'Builder — the builder'),
     ('копати й будувати', 'копать и строить', 'digging and building'), builder, 'Builder')


# ------------------------------------------------------------------ start
def about():
    cards = figures([('c_' + c[0], link(c[0])) for c in CLASSES])
    return (t('<p>Wizard Wars — мод King Arthur’s Gold про командні дуелі магів. Дві команди, одне життя за раунд, десять магічних класів і понад 130 заклинань. Ресурси копати не треба: головний ресурс — <b>мана</b> та твоя реакція.</p>',
              '<p>Wizard Wars — мод King Arthur’s Gold о командных дуэлях магов. Две команды, одна жизнь за раунд, десять магических классов и более 130 заклинаний. Копать ресурсы не нужно: главный ресурс — <b>мана</b> и твоя реакция.</p>',
              '<p>Wizard Wars is a King Arthur’s Gold mod about team wizard duels. Two teams, one life per round, ten magic classes and over 130 spells. There is no resource gathering: what counts is <b>mana</b> and your reactions.</p>')
            + cards
            + '<h3>%s</h3>' % t('Головне за хвилину', 'Главное за минуту', 'The essentials')
            + '<ul>%s</ul>' % ''.join('<li>%s</li>' % x for x in [
                t('Помер під час матчу — чекаєш кінця раунду або воскресіння від союзника.', 'Умер во время матча — ждёшь конца раунда или воскрешения от союзника.', 'Die during a match and you wait for the next round, or for an ally to revive you.'),
                t('Перемагає команда, яка лишилася живою.', 'Побеждает команда, оставшаяся в живых.', 'The last team standing wins.'),
                t('Заклинання заряджаються: тримаєш кнопку, відпускаєш — кастуєш.', 'Заклинания заряжаются: держишь кнопку, отпускаешь — кастуешь.', 'Spells charge: hold the button, release to cast.'),
                t('Мана на старті порожня й відновлюється з часом.', 'Мана на старте пуста и восстанавливается со временем.', 'You start with no mana; it refills over time.')])
            + '<p class="note">%s</p>' % t('Назви заклинань і класів — як у грі (англійською).', 'Названия заклинаний и классов — как в игре (на английском).', 'Spell and class names are as the game shows them.'))


def start():
    return (t('<h3>Перші кроки</h3><ol><li>Натисни <b>F1</b>: меню з вибором класу, описами, розкладкою заклинань і налаштуваннями.</li><li>Обери клас. Під час розминки (10 с) зміна класу одразу переродить тебе; під час матчу — діє з наступної появи.</li><li>Почни з Wizard — він за замовчуванням і вміє все потроху.</li></ol>',
              '<h3>Первые шаги</h3><ol><li>Нажми <b>F1</b>: меню выбора класса, описаний, раскладки заклинаний и настроек.</li><li>Выбери класс. Во время разминки (10 с) смена сразу переродит тебя; во время матча — действует со следующего появления.</li><li>Начни с Wizard — он по умолчанию и умеет всё понемногу.</li></ol>',
              '<h3>First steps</h3><ol><li>Press <b>F1</b>: class choice, descriptions, spell layout and options.</li><li>Pick a class. In warm-up (10 s) changing it respawns you at once; mid-match it applies next time you appear.</li><li>Start with Wizard: it is the default and does a bit of everything.</li></ol>')
            + '<h3>%s</h3>' % t('Керування', 'Управление', 'Controls')
            + table([t('Кнопка', 'Кнопка', 'Key'), t('Що робить', 'Что делает', 'Effect')], [
                [t('ЛКМ (дія 1)', 'ЛКМ (действие 1)', 'Left mouse (action 1)'), t('вибране заклинання', 'выбранное заклинание', 'the selected spell')],
                [t('ПКМ (дія 2)', 'ПКМ (действие 2)', 'Right mouse (action 2)'), t('друге заклинання (за замовчуванням телепорт)', 'второе заклинание (по умолчанию телепорт)', 'second spell (teleport by default)')],
                [t('Дія 3', 'Действие 3', 'Action 3'), t('третє (за замовчуванням Counter Spell)', 'третье (по умолчанию Counter Spell)', 'third (Counter Spell by default)')],
                [t('Кнопка насмішок', 'Кнопка насмешек', 'Taunts key'), t('четверте', 'четвёртое', 'fourth')],
                ['1–5', t('вибір комірки; повторне натискання — другий ряд', 'выбор ячейки; повторное нажатие — второй ряд', 'pick a slot; press again for the second row')],
                [t('Коліщатко (натиснути)', 'Колёсико (нажать)', 'Middle click'), t('скасувати заряд', 'отменить заряд', 'cancel the charge')],
                ['Shift', t('особливі дії деяких заклинань (сфери, меч, осколки, карти, таран Лицаря)', 'особые действия некоторых заклинаний (сферы, меч, осколки, карты, таран Рыцаря)', 'special actions of some spells (spheres, sword, shards, cards, Knight’s ram)')],
            ])
            + '<h3>%s</h3><ul>%s</ul>' % (t('Поради новачку', 'Советы новичку', 'Beginner tips'), ''.join('<li>%s</li>' % x for x in [
                t('Не стій на місці: ривки й стрибки рятують.', 'Не стой на месте: рывки и прыжки спасают.', 'Keep moving: dashes and jumps save lives.'),
                t('Завжди лишай ману на телепорт.', 'Всегда оставляй ману на телепорт.', 'Always keep enough mana to teleport.'),
                t('Власні вибухи й поля можуть зачепити тебе — тримайся осторонь.', 'Свои взрывы и поля могут задеть тебя — держись в стороне.', 'Your own blasts and fields may catch you: stand clear.'),
                t('Ворога біля урвища штовхай або заморожуй.', 'Врага у обрыва толкай или замораживай.', 'Push or freeze enemies next to a drop.')])))


def mana():
    return (t('<h3>Здоров’я й мана</h3><p>Здоров’я показано числом над персонажем. Мана — окрема шкала; на появі вона порожня й додається щосекунди на величину відновлення класу (2–4). Заклинання забирає ману лише в момент касту.</p>',
              '<h3>Здоровье и мана</h3><p>Здоровье показано числом над персонажем. Мана — отдельная шкала; при появлении пуста и каждую секунду растёт на величину восстановления класса (2–4). Заклинание тратит ману только в момент каста.</p>',
              '<h3>Health and mana</h3><p>Health is the number over your character. Mana is a separate bar, empty on spawn, that grows every second by your class’s regeneration (2–4). A spell takes mana only when cast.</p>')
            + table([t('Клас', 'Класс', 'Class'), 'HP', t('Мана', 'Мана', 'Mana'), t('Відновлення/с', 'Восстановление/с', 'Regen/s'), t('Повна шкала, с', 'Полная шкала, с', 'Full bar, s')],
                    [[img('c_' + p) + ' ' + link(p), str(h), str(m), str(r) if r else '—', str((m + r - 1) // r) if r else '—'] for p, k, h, m, r, c in CLASSES])
            + '<h3>%s</h3><p>%s</p>' % (t('Зосередження', 'Сосредоточение', 'Focus'),
                t('Постій нерухомо 5 секунд — відновлення мани стане на 1 більшим, доки не поворухнешся (видно за іскрами). Так само діє коло Паладина Circle of Bless, навіть у русі.',
                  'Постой неподвижно 5 секунд — восстановление маны станет на 1 больше, пока не двинешься (видно по искрам). Так же действует круг Паладина Circle of Bless, даже в движении.',
                  'Stand still for 5 seconds and regeneration rises by 1 until you move (shown by sparks). The Paladin’s Circle of Bless does the same even while you move.'))
            + '<h3>%s</h3><p>%s %s</p>' % (t('Обеліск мани', 'Обелиск маны', 'Mana obelisk'), img('obelisk', 'float:right;margin-left:16px'),
                t('Стоїть на мапі й зберігає 80 мани. Торкнись його: віддає порціями по 12 (ділиться між тими, хто торкається). Відновлюється по 2 за секунду, але після витрати чекає до 10 с. Свічення показує, скільки лишилося. Корисний і ворогу — накрий його зонним заклинанням, щоб не пустити.',
                  'Стоит на карте и хранит 80 маны. Коснись его: отдаёт порциями по 12 (делится между касающимися). Восстанавливается по 2 в секунду, но после расхода ждёт до 10 с. Свечение показывает остаток. Полезен и врагу — накрой его заклинанием по площади, чтобы не пустить.',
                  'It stands on the map holding 80 mana. Touch it: it gives 12 at a time, shared among those touching. It refills 2 per second after a wait of up to 10 s. The glow shows what is left. It serves the enemy too, so deny it with an area spell.'))
            + '<h3>%s</h3><p>%s</p>' % (t('Баланс команд', 'Баланс команд', 'Team balance'),
                t('Якщо команди нерівні, меншій прискорюють відновлення мани (у стільки разів, у скільки суперників більше, ціле число). А гравець, який лишився сам проти двох і більше, при гіршому середньому співвідношенні вбивств і смертей отримує подвійне здоров’я.',
                  'Если команды неравны, меньшей ускоряют восстановление маны (во столько раз, во сколько противников больше, целое число). А игрок, оставшийся один против двух и более, при худшем соотношении убийств и смертей получает двойное здоровье.',
                  'With uneven teams the smaller one regenerates faster (by the whole-number ratio of sizes). A player alone against two or more, with a worse kill/death ratio, spawns with double health.'))
            + '<p class="note">%s</p>' % t(link('warlock') + ' живе за іншими правилами: мана сама не росте.', link('warlock') + ' живёт по другим правилам: мана сама не растёт.', link('warlock') + ' plays by other rules: its mana never grows by itself.'))


def effects():
    rows = [
        ['Haste', t('біг ×1,5, стрибок ×1,1', 'бег ×1,5, прыжок ×1,1', 'run ×1.5, jump ×1.1'), t('знімається Slow', 'снимается Slow', 'removed by Slow')],
        ['Slow', t('повільніше по горизонталі, без телепорту й гака', 'медленнее по горизонтали, без телепорта и крюка', 'slower, no teleport or hook'), t('Haste, Counter Spell союзника', 'Haste, Counter Spell союзника', 'Haste, an ally’s Counter Spell')],
        [t('Заморозка', 'Заморозка', 'Freeze'), t('крижана брила: не рухаєшся й не кастуєш', 'ледяная глыба: не двигаешься и не кастуешь', 'encased in ice: no movement, no casting'), t('минає з часом', 'проходит со временем', 'wears off')],
        [t('Отрута', 'Яд', 'Poison'), t('1 HP кожні 2 с', '1 HP каждые 2 с', '1 HP every 2 s'), 'Counter Spell'],
        ['Mana Burn', t('мана не росте й тане', 'мана не растёт и тает', 'no regen, mana drains'), 'Counter Spell'],
        ['Heal block', t('тебе не можна лікувати', 'тебя нельзя лечить', 'you cannot be healed'), 'Counter Spell'],
        ['Silence', t('не можна кастувати', 'нельзя кастовать', 'cannot cast'), 'Counter Spell'],
        ['Fear', t('персонаж біжить сам', 'персонаж бежит сам', 'you run on your own'), 'Counter Spell'],
        [t('Мокрий', 'Мокрый', 'Wet'), t('вогонь гасне швидше; блискавка й лід б’ють на третину сильніше', 'огонь гаснет быстрее; молния и лёд бьют на треть сильнее', 'fire dies faster; lightning and ice hit a third harder'), t('висихає за 5 с', 'высыхает за 5 с', 'dries in 5 s')],
        [t('Баф шкоди', 'Бафф урона', 'Damage buff'), t('атакувальні заклинання сильніші, деякі дають більше снарядів', 'атакующие заклинания сильнее, некоторые дают больше снарядов', 'stronger offence, some spells add projectiles'), t('60 с з мапи; аура Жерця', '60 с с карты; аура Жреца', '60 s from the map; Priest’s aura')],
    ]
    return (table([t('Ефект', 'Эффект', 'Effect'), t('Що робить', 'Что делает', 'What it does'), t('Як минає', 'Как проходит', 'How it ends')], rows)
            + '<p class="note">%s</p>' % t('Counter Spell очищає тільки союзників (і тебе), а з ворогів, навпаки, знімає Haste, регенерацію, захисти та аури. Чуму (Plague) не зняти.',
                                          'Counter Spell очищает только союзников (и тебя), а с врагов, наоборот, снимает Haste, регенерацию, защиты и ауры. Чуму (Plague) не снять.',
                                          'Counter Spell cleanses only allies (and you), and strips enemies of Haste, regeneration, wards and auras. A Plague cannot be removed.'))


page('about', ('Про мод', 'О моде', 'About the mod'), ('що це за гра', 'что это за игра', 'what this game is'), about)
page('start', ('Як грати — перші кроки', 'Как играть — первые шаги', 'How to play — first steps'), ('меню й керування', 'меню и управление', 'menu and controls'), start)
page('mana', ('Здоров’я та мана', 'Здоровье и мана', 'Health and mana'), ('відновлення й обеліски', 'восстановление и обелиски', 'regen and obelisks'), mana)
page('effects', ('Ефекти та прокляття', 'Эффекты и проклятия', 'Effects and curses'), ('стани й зняття', 'состояния и снятие', 'states and cleansing'), effects)


# ------------------------------------------------------------------ spells
def common():
    ids = [('teleport', 40), ('counter_spell', 16), ('haste', 20), ('slow', 19), ('revive', 15), ('heal', 14), ('chainlightning', 84), ('fire_ward', 57), ('manaburn', 73)]
    out = t('<p>Кілька заклинань є в багатьох класів. Ефект той самий, а ціна, заряд і відкат — різні.</p>',
            '<p>Несколько заклинаний есть у многих классов. Эффект один, а цена, заряд и откат разные.</p>',
            '<p>Several spells belong to many classes. The effect is the same; cost, charge and cooldown differ.</p>') + anim_note()
    for sid, frame in ids:
        rows, name = [], sid
        for p, k, h, m, r, c in CLASSES:
            for s in SPELLS[k]['spells']:
                if s['id'] == sid:
                    a = s['args']
                    name = s['name']
                    rows.append([img('c_' + p) + ' ' + link(p), num(a[2]), secs(a[3]), str(int(a[4]) or '—')])
        key = sid if sid in D else 'Wizard.' + sid
        out += '<h3>%s %s</h3>%s<p>%s</p>' % (img('sp_%d' % frame), name, anim(sid), t(*D[key]))
        out += table([t('Клас', 'Класс', 'Class'), t('Мана', 'Мана', 'Mana'), t('Заряд, с', 'Заряд, с', 'Charge, s'), t('Відкат, с', 'Откат, с', 'Cooldown, s')], rows)
    return out


def defense():
    return (t('<h3>Чим захиститись</h3>', '<h3>Чем защититься</h3>', '<h3>How to defend</h3>')
            + table([t('Засіб', 'Средство', 'Tool'), t('Хто', 'Кто', 'Who'), t('Проти чого', 'Против чего', 'Against')], [
                [img('sp_16') + ' Counter Spell', t('усі маги', 'все маги', 'every caster'), t('снаряди, поля, істоти, бонуси ворога', 'снаряды, поля, существа, бонусы врага', 'projectiles, fields, creatures, enemy buffs')],
                [img('sp_21') + ' Magic Barrier', link('wizard'), t('дрібні снаряди', 'мелкие снаряды', 'small projectiles')],
                [img('sp_36') + ' Rock Wall', link('druid'), t('снаряди й прохід', 'снаряды и проход', 'projectiles and passage')],
                [img('sp_50') + ' Negation Spheres', link('wizard'), t('чужі заклинання поруч', 'чужие заклинания рядом', 'spells nearby')],
                [img('sp_46') + ' Parry', link('swordcaster'), t('відбиває снаряди назад', 'отражает снаряды назад', 'sends projectiles back')],
                [img('sp_66') + ' Divine Shield', link('priest'), t('купол для команди', 'купол для команды', 'a dome for the team')],
                [img('sp_115') + ' Air Horn', link('jester'), t('відкидає снаряди й ворогів', 'отбрасывает снаряды и врагов', 'throws back projectiles and enemies')],
                [img('sp_49') + ' Teleport Blocker', link('necromancer'), t('ворожі телепорти', 'вражеские телепорты', 'enemy teleports')],
                [img('sp_57') + ' Fire Ward', t('Druid, Shaman', 'Druid, Shaman', 'Druid, Shaman'), t('Circle of Flames і вогонь тотема', 'Circle of Flames и огонь тотема', 'Circle of Flames and totem fire')],
            ])
            + '<p class="note">%s</p>' % t('Заряджене не відпустив і передумав? Коліщатко миші скасовує каст без витрати мани.',
                                          'Зарядил и передумал? Колёсико мыши отменяет каст без траты маны.',
                                          'Changed your mind mid-charge? Middle click cancels without spending mana.'))


page('common', ('Спільні заклинання', 'Общие заклинания', 'Shared spells'), ('те, що є в багатьох', 'то, что есть у многих', 'what many classes share'), common)
page('defense', ('Захист і контрзаклинання', 'Защита и контрзаклинания', 'Defence and countering'), ('як зупинити чуже', 'как остановить чужое', 'stopping enemy spells'), defense)


# ------------------------------------------------------------------ world
def match():
    return (t('<h3>Перебіг матчу</h3>', '<h3>Ход матча</h3>', '<h3>How a match runs</h3>')
            + table([t('Етап', 'Этап', 'Stage'), t('Що відбувається', 'Что происходит', 'What happens')], [
                [t('Очікування', 'Ожидание', 'Waiting'), t('поки в кожній команді немає гравця', 'пока в каждой команде нет игрока', 'until each team has a player')],
                [t('Розминка, 10 с', 'Разминка, 10 с', 'Warm-up, 10 s'), t('миттєві відродження, можна міняти клас', 'мгновенные возрождения, можно менять класс', 'instant respawn, change class freely')],
                [t('Бій, 6 хв', 'Бой, 6 мин', 'Fight, 6 min'), t('відроджень немає', 'возрождений нет', 'no respawns')],
                [t('Кінець', 'Конец', 'End'), t('виграє команда, що лишилась; за часом — та, що набила більше вбивств, інакше нічия', 'побеждает оставшаяся команда; по времени — набившая больше убийств, иначе ничья', 'the surviving team wins; on time out, the one with more kills, else a tie')],
            ])
            + '<p class="note">%s</p>' % t('Якщо в матчі двоє гравців або менше, годинник стоїть.', 'Если в матче двое игроков или меньше, часы стоят.', 'With two players or fewer the clock stands still.')
            + '<h3>%s</h3><p>%s %s</p>' % (t('Смерть і повернення', 'Смерть и возвращение', 'Death and return'), img('o_gravestone'),
                t('Після смерті лишається надгробок. Союзник може підняти тебе (Revive), Паладин — Лицарем, Некромант — привидом, Варлок — демоном. Якщо надгробок вилетів за мапу, він з’явиться на твоїй базі.',
                  'После смерти остаётся надгробие. Союзник может поднять тебя (Revive), Паладин — Рыцарем, Некромант — призраком, Варлок — демоном. Если надгробие улетело за карту, оно появится на твоей базе.',
                  'Death leaves a gravestone. An ally can raise you (Revive), a Paladin as a Knight, a Necromancer as a wraith, a Warlock as a demon. A gravestone that leaves the map reappears at your base.')))


def objects():
    return ('<h3>%s</h3><p>%s %s</p>' % (t('Руїни — твоя база', 'Руины — твоя база', 'Ruins: your base'), img('ruins', 'float:right;margin-left:16px'),
            t('Тут з’являється команда. Біля руїн є кнопка «Change class» — зміна класу без смерті (частка здоров’я зберігається).',
              'Здесь появляется команда. У руин есть кнопка «Change class» — смена класса без смерти (доля здоровья сохраняется).',
              'Your team spawns here. The “Change class” button at the ruins swaps class without dying (your health share is kept).'))
            + '<h3>%s</h3><p>%s %s</p>' % (t('Червоний бонус шкоди', 'Красный бонус урона', 'The red damage buff'), img('o_damage_buff'),
                t('Кожні 90 с матчу у випадковому місці згори повільно падає червоний згусток. Хто торкнеться першим (крім Лицаря) — 60 с має посилені заклинання.',
                  'Каждые 90 с матча в случайном месте сверху медленно падает красный сгусток. Кто коснётся первым (кроме Рыцаря) — 60 с имеет усиленные заклинания.',
                  'Every 90 s of a match a red clump drifts down from the top at a random spot. The first to touch it (not a Knight) gets empowered spells for 60 s.'))
            + '<h3>%s</h3><p>%s %s</p>' % (t('Обеліски мани', 'Обелиски маны', 'Mana obelisks'), img('obelisk'), link('mana', t('Як ними користуватись', 'Как ими пользоваться', 'How to use them')))
            + '<h3>%s</h3><p>%s</p>' % (t('Бомби на мапі', 'Бомбы на карте', 'Map bombs'),
                t('На деяких мапах у позначених місцях приблизно щохвилини з’являються звичайні бомби.',
                  'На некоторых картах в отмеченных местах примерно раз в минуту появляются обычные бомбы.',
                  'Some maps spawn ordinary bombs at marked spots about once a minute.')))


def creatures():
    rows = [
        [img('o_zombie') + ' Zombie', link('necromancer'), t('піхота', 'пехота', 'foot soldier')],
        [img('o_zombieknight') + ' Zombie knight', link('necromancer'), t('міцніший мрець', 'крепкий мертвец', 'a tougher corpse')],
        [img('o_wraith') + ' Wraith', link('necromancer'), t('форма гравця після Unholy Resurrection', 'форма игрока после Unholy Resurrection', 'a player raised by Unholy Resurrection')],
        [img('o_demon') + ' Demon', link('warlock'), t('форма гравця після Demonic Pact', 'форма игрока после Demonic Pact', 'a player raised by Demonic Pact')],
        [img('o_fury') + ' Holy Angel', link('paladin'), t('осипає клинками 10 с', 'осыпает клинками 10 с', 'rains blades for 10 s')],
        [img('o_mossygolem') + ' Moss Golem', link('druid'), t('живе 30 с, б’є поруч', 'живёт 30 с, бьёт вблизи', 'lives 30 s, strikes nearby')],
        [img('o_firetotem') + ' Totem of Fire', link('shaman'), t('турель', 'турель', 'turret')],
        [img('o_watertotem') + ' Totem of Water', link('shaman'), t('лікує', 'лечит', 'heals')],
        [img('o_earthtotem') + ' Totem of Earth', link('shaman'), t('сповільнює', 'замедляет', 'slows')],
        [img('o_corruptionshard') + ' Corruption Shard', link('warlock'), t('отрутує ворогів, живить Варлока', 'травит врагов, питает Варлока', 'poisons enemies, feeds the Warlock')],
    ]
    return (table([t('Істота чи споруда', 'Существо или постройка', 'Creature or structure'), t('Чия', 'Чья', 'Owner'), t('Роль', 'Роль', 'Role')], rows)
            + '<p class="note">%s</p>' % t('Проти всього цього найдешевший засіб — Counter Spell.', 'Против всего этого самое дешёвое средство — Counter Spell.', 'Against all of these the cheapest answer is Counter Spell.'))


def maps():
    text = open(os.path.join(HERE, 'maps.txt'), encoding='utf-8').read().split()
    return (t('<p>У ротації %d мап. На більшості стоять обеліски мани. Команди з’являються біля своїх руїн, світло увімкнене завжди (без дня й ночі), мінімапи немає.</p>',
              '<p>В ротации %d карт. На большинстве стоят обелиски маны. Команды появляются у своих руин, освещение постоянное (без дня и ночи), миникарты нет.</p>',
              '<p>The rotation holds %d maps. Most have mana obelisks. Teams spawn at their ruins, there is no day cycle and no minimap.</p>') % len(text)
            + table([t('Мапи в ротації', 'Карты в ротации', 'Maps in rotation')], [[', '.join(text)]])
            + '<p>%s</p>' % t('Мапу можна змінити голосуванням.', 'Карту можно сменить голосованием.', 'Players can vote to change the map.'))


page('match', ('Правила матчу', 'Правила матча', 'Match rules'), ('TDM на вибування', 'TDM на выбывание', 'elimination TDM'), match)
page('objects', ('Предмети на мапі', 'Объекты на карте', 'Things on the map'), ('руїни, бонуси, обеліски', 'руины, бонусы, обелиски', 'ruins, buffs, obelisks'), objects)
page('creatures', ('Істоти та споруди', 'Существа и постройки', 'Creatures and structures'), ('прикликане й тотеми', 'призванное и тотемы', 'summons and totems'), creatures)
page('maps', ('Мапи', 'Карты', 'Maps'), ('ротація', 'ротация', 'the rotation'), maps)


# ------------------------------------------------------------------ unknown
def unknown():
    return ('<h3>%s</h3><p>%s</p>' % (t('Є в коді, але в наборах класів немає', 'Есть в коде, но в наборах классов нет', 'In the code but in no class kit'),
            t('Ці ефекти мають скрипти, проте гравець не може отримати їх у звичайному матчі.',
              'У этих эффектов есть скрипты, но в обычном матче получить их нельзя.',
              'These have scripts, but a normal match gives no way to get them.'))
            + '<ul>%s</ul>' % ''.join('<li>%s</li>' % x for x in [
                t('Аури Паладина: Tau (спільне здоров’я), Sigma, Omega — закоментовані.', 'Ауры Паладина: Tau (общее здоровье), Sigma, Omega — закомментированы.', 'Paladin auras Tau (linked health), Sigma and Omega: commented out.'),
                'Hallowed Barrier, Majesty Glyph',
                'Magic Missile, Force Orb, Stone Skin, Pogo Stick, Spike Burst, Blood Arrows, Bee swarm',
                t('Істота Greg, дощ зомбі (zombie rain), метеорний дощ старого зразка (meteor rain)', 'Существо Greg, дождь зомби (zombie rain), метеоритный дождь старого образца (meteor rain)', 'The Greg creature, zombie rain and the old meteor rain')])
            + '<p class="note">%s</p>' % t('Archer є в файлах, але в меню зміни класу його немає.', 'Archer есть в файлах, но в меню смены класса его нет.', 'Archer exists in the files but is not in the class menu.')
            + '<h3>%s</h3><ul>%s</ul>' % (t('Розбіжності з підказками гри', 'Расхождения с подсказками игры', 'Where in-game text differs'), ''.join('<li>%s</li>' % x for x in [
                t('Підказки про аури Паладина застаріли: таких заклинань у наборі нема.', 'Подсказки об аурах Паладина устарели: таких заклинаний в наборе нет.', 'Tips about Paladin auras are outdated: no such spells are in the kit.'),
                t('Опис класу Warlock у меню називає 3,5 мани «за 1 шкоди»; у перерахунку на HP на екрані це близько 7 мани за 1 HP.', 'Меню называет 3,5 маны «за 1 урона»; в пересчёте на HP на экране это около 7 маны за 1 HP.', 'The menu quotes 3.5 mana per damage point; in on-screen HP that is about 7 mana per 1 HP.')]))
            + '<h3>%s</h3><ul>%s</ul>' % (t('Не перевірено', 'Не проверено', 'Not verified'), ''.join('<li>%s</li>' % x for x in [
                t('Вікі складена з коду, у грі нічого не тестувалося.', 'Вики составлена по коду, в игре ничего не тестировалось.', 'This wiki was compiled from code; nothing was tested in game.'),
                t('Числа шкоди — базові; у складних заклинань (вибухи, кілька снарядів) реальна шкода залежить від того, скільки влучило.', 'Числа урона базовые; у сложных заклинаний (взрывы, несколько снарядов) реальный урон зависит от числа попаданий.', 'Damage figures are base values; for blasts and multi-projectile spells the total depends on how many parts hit.'),
                t('Дальність — це максимум прицілювання, а не радіус дії.', 'Дальность — это максимум прицеливания, а не радиус действия.', 'Range is how far you can aim, not the area of effect.'),
                t('Досягнення (меню F1) й точні умови їх відкриття не розібрано.', 'Достижения (меню F1) и условия их открытия не разобраны.', 'Achievements (F1 menu) and their conditions are not covered.')])))


page('unknown', ('Невідоме й недосяжне', 'Неизвестное и недостижимое', 'Unknown and unused'), ('чого не варто шукати', 'чего не стоит искать', 'what you will not find'), unknown)

page('book', ('Книга гри', 'Книга игры', 'Game book'), ('ігрова довідка F1', 'игровая справка F1', 'the F1 help book'),
     lambda: make_book.body(L))

# ------------------------------------------------------------------ site
GROUPS = [
    ('book', ('Книга гри', 'Книга игры', 'Game book'), ['book']),
    ('start', ('Початок', 'Начало', 'Getting started'), ['about', 'start']),
    ('basics', ('Основи бою', 'Основы боя', 'Combat basics'), ['mana', 'effects', 'defense', 'common']),
    ('classes', ('Класи', 'Классы', 'Classes'), [c[0] for c in CLASSES] + ['knight', 'builder']),
    ('world', ('Матч і світ', 'Матч и мир', 'Match and world'), ['match', 'objects', 'creatures', 'maps']),
    ('extra', ('Додаток', 'Приложение', 'Appendix'), ['unknown']),
]
tri = lambda v: dict(zip(LANGS, v))


def banner(prefix):
    return ''.join('<img src="%sassets/img/c_%s.png" alt="" style="image-rendering:pixelated;vertical-align:bottom;margin:0 4px">' % (prefix, c[0]) for c in CLASSES)


intro = ('Вікі моду Wizard Wars для King Arthur’s Gold: класи, заклинання, мана й бій.',
         'Вики мода Wizard Wars для King Arthur’s Gold: классы, заклинания, мана и бой.',
         'Wiki of the Wizard Wars mod for King Arthur’s Gold: classes, spells, mana and combat.')
colours = {c[0]: c[5] for c in CLASSES}
colours.update(knight='#b8b8c8', builder='#c9a15a')
icons = {'book': 'p_book', 'about': 'sp_40', 'start': 'sp_16', 'mana': 'p_obelisk', 'effects': 'sp_19', 'defense': 'sp_21', 'common': 'sp_20',
         'match': 'sp_15', 'objects': 'p_ruins', 'creatures': 'sp_2', 'maps': 'sp_40', 'unknown': 'sp_50'}
site = {
    'name': 'Wizard Wars', 'short': 'Wizard Wars',
    'tagline': tri([intro[i] + '<br><br>' + banner('' if i == 0 else '../') for i in range(3)]),
    'footer': tri(['Складено з коду та конфігів мода Wizard Wars (неофіційна збірка). У грі не перевірено. Спрайти належать моду та King Arthur’s Gold.',
                   'Составлено по коду и конфигам мода Wizard Wars (неофициальная сборка). В игре не проверено. Спрайты принадлежат моду и King Arthur’s Gold.',
                   'Compiled from the code and configs of the Wizard Wars mod (unofficial build). Not tested in game. Sprites belong to the mod and King Arthur’s Gold.']),
    'cta': [{'page': 'start', 'label': tri(['Почати грати', 'Начать играть', 'Start playing'])},
            {'page': 'wizard', 'label': tri(['Обрати клас', 'Выбрать класс', 'Pick a class'])}],
    'featured': 'classes', 'featured_title': tri(['Класи', 'Классы', 'Classes']),
    'groups': [{'id': i, 'title': tri(n), 'pages': p} for i, n, p in GROUPS],
    'pages': {p: ({'color': colours[p], 'icon': 'ci_%s.png' % p} if p in colours else {'icon': icons[p] + '.png'})
              for _, _, ps in GROUPS for p in ps},
}
json.dump(site, open(os.path.join(HERE, 'site.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

for L, lang in enumerate(LANGS):
    os.makedirs(os.path.join(HERE, 'pages', lang), exist_ok=True)
    for pid, (title, blurb, body, short) in PAGES.items():
        meta = '<!-- title: %s | blurb: %s%s -->\n' % (title[L], blurb[L], ' | short: ' + short if short else '')
        with open(os.path.join(HERE, 'pages', lang, pid + '.html'), 'w', encoding='utf-8') as f:
            f.write(meta + body() + '\n')
print(len(PAGES), 'pages x', len(LANGS))

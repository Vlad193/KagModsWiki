#!/usr/bin/env python3
"""Add the picture blocks to the page fragments and give each page one zoom.

usage: python -I make_pages.py        (run after make_images.py, before the site builder)

Safe to rerun: generated blocks sit between <!-- gen:ID --> markers and are replaced.
"""
import glob, json, os, re
from PIL import Image

SRC = os.path.dirname(os.path.abspath(__file__))
LANGS = ('ua', 'ru', 'en')

# One zoom per page: every art pixel on a page is drawn with the same size.
SCALE = {'pistols': 4, 'rifles': 4, 'shotguns': 4, 'heavy': 4, 'melee': 4, 'attachments': 4}
DEFAULT_SCALE = 3
LIT = ('g_', 'a_', 'h_', 'ha_', 'p_', 'i_', 'w_', 'u_', 's_')


def T(ua, ru, en):
    return {'ua': ua, 'ru': ru, 'en': en}


def img(name, alt=''):
    return '<img src="../assets/img/%s.png" alt="%s">' % (name, alt)


def fig(name, caption):
    return ('<figure style="margin:0;text-align:center">%s<figcaption style="color:var(--dim);font-size:13px;margin-top:6px">%s</figcaption></figure>'
            % (img(name), caption))


def grid(figures, col):
    return ('<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(%dpx,1fr));gap:18px 10px;align-items:end;justify-items:center;margin:14px 0">%s</div>'
            % (col, ''.join(figures)))


def table(head, rows):
    return ('<div class="scroll"><table><tr>%s</tr>%s</table></div>'
            % (''.join('<th>%s</th>' % h for h in head),
               ''.join('<tr>%s</tr>' % ''.join('<td style="vertical-align:middle">%s</td>' % c for c in r) for r in rows)))


H_HANDS = T('У руках солдата', 'В руках солдата', 'In a soldier\'s hands')
P_HANDS = T('Солдати в касках, ціляться прямо. Інвентарна іконка зброї — той самий спрайт, що й у руках.',
            'Солдаты в касках, целятся прямо. Инвентарная иконка оружия — тот же спрайт, что и в руках.',
            'Helmeted soldiers aiming straight ahead. A gun\'s inventory icon is the same sprite as the one held.')
H_PRONE = T('Лежачи', 'Лёжа', 'Prone')
P_PRONE = T('Щоб лягти, затисніть «вниз», стоячи на місці без прицілювання.',
            'Чтобы лечь, зажмите «вниз», стоя на месте без прицеливания.',
            'To lie down, hold Down while standing still and not aiming.')
H_REAL = T('Порівняння з реальними зразками', 'Сравнение с реальными образцами', 'Compared with real-world designs')
NOTE_REAL = T('Це наше порівняння за виглядом спрайта та назвою файлу; автор мода прототипів не називає.',
              'Это наше сравнение по виду спрайта и названию файла; автор мода прототипы не называет.',
              'This is our reading of the sprite and its file name; the mod does not name any prototypes.')
H_ICONS = T('Іконка й вигляд у світі', 'Иконка и вид в мире', 'Icon and world sprite')
HEAD_ICONS = T(('Предмет', 'В інвентарі', 'У світі'), ('Предмет', 'В инвентаре', 'В мире'),
               ('Item', 'In the inventory', 'In the world'))
TEAM = ('Cletta', 'Imperata')


def hands(lang, guns):
    figs = [fig('h_%s_%s' % (g, 'ci'[i % 2]), '%s · %s' % (name, TEAM[i % 2])) for i, (g, name) in enumerate(guns)]
    return '<h3>%s</h3><p>%s</p>%s' % (H_HANDS[lang], P_HANDS[lang], grid(figs, 300))


def prone(gun, name):
    return grid([fig('p_%s_c' % gun, name + ' · Cletta'), fig('p_%s_i' % gun, name + ' · Imperata')], 300)


def real(lang, rows):
    """rows: (name, text by language)."""
    body = ''.join('<p><b>%s.</b> %s</p>' % (name, text[lang]) for name, text in rows)
    return '<h3>%s</h3>%s<p><small>%s</small></p>' % (H_REAL[lang], body, NOTE_REAL[lang])


def icons(lang, rows):
    """rows: (name, inventory image, world image)."""
    return '<h3>%s</h3>%s' % (H_ICONS[lang], table(HEAD_ICONS[lang], [(n, img(a), img(b)) for n, a, b in rows]))


# --- real-world comparisons ---------------------------------------------------------------
PISTOLS = [
    ('Revolver', T('Короткий револьвер із барабаном — схожий на «Наган» зразка 1895 року (файл так і називається nagant).',
                   'Короткий револьвер с барабаном — похож на «Наган» образца 1895 года (файл так и называется nagant).',
                   'A short revolver with a cylinder, close to the Nagant M1895 (the file is even called nagant).')),
    ('Semi-Auto Pistol', T('Магазин перед спусковою скобою й тонкий ствол — силует Mauser C96.',
                           'Магазин перед спусковой скобой и тонкий ствол — силуэт Mauser C96.',
                           'A magazine ahead of the trigger guard and a thin barrel: the Mauser C96 silhouette.')),
    ('Drum SMG', T('Барабанний магазин і дерев\'яна ложа — ППШ-41.', 'Барабанный магазин и деревянная ложа — ППШ-41.',
                   'A drum magazine and a wooden stock: the PPSh-41.')),
    ('Pocket SMG', T('Компактний, магазин у руків\'ї — Uzi.', 'Компактный, магазин в рукояти — Uzi.',
                     'Compact, with the magazine in the grip: an Uzi.')),
]
RIFLES = [
    ('Semi-Auto Rifle', T('Дерев\'яна ложа з магазином знизу — СВТ-40.', 'Деревянная ложа с магазином снизу — СВТ-40.',
                          'A wooden stock with a box magazine underneath: the SVT-40.')),
    ('Assault Rifle', T('Чорна, з рукояткою для перенесення зверху — M16.', 'Чёрная, с рукояткой для переноски сверху — M16.',
                        'Black with a carrying handle on top: the M16.')),
    ('Sniper Rifle', T('Довгий ствол і пістолетна рукоятка, як у сучасних самозарядних снайперських гвинтівок; конкретний зразок за спрайтом не визначити.',
                       'Длинный ствол и пистолетная рукоятка, как у современных самозарядных снайперских винтовок; конкретный образец по спрайту не определить.',
                       'A long barrel and a pistol grip, like modern semi-automatic sniper rifles; the sprite is too small to name one model.')),
    ('Anti-Tank Rifle', T('Довгий ствол із дульним гальмом і сошки — на зразок протитанкових рушниць ПТРД / ПТРС та великокаліберних гвинтівок Barrett.',
                          'Длинный ствол с дульным тормозом и сошки — вроде противотанковых ружей ПТРД / ПТРС и крупнокалиберных винтовок Barrett.',
                          'A long barrel with a muzzle brake and a bipod, in the line of the PTRD / PTRS anti-tank rifles and Barrett anti-materiel rifles.')),
]
SHOTGUNS = [
    ('Pump Shotgun', T('Класичний помповий дробовик із дерев\'яним цівʼєм (на зразок Winchester чи Remington).',
                       'Классический помповый дробовик с деревянным цевьём (вроде Winchester или Remington).',
                       'A classic pump-action shotgun with a wooden forend (Winchester or Remington style).')),
    ('Auto Shotgun', T('Чорний самозарядний дробовик; конкретного прототипу за спрайтом не видно.',
                       'Чёрный самозарядный дробовик; конкретного прототипа по спрайту не видно.',
                       'A black self-loading shotgun; no particular prototype can be told from the sprite.')),
]
HEAVY = [
    ('Single Shot \'Nader', T('Однозарядний гранатомет з дерев\'яним прикладом і переламним стволом — M79.',
                              'Однозарядный гранатомёт с деревянным прикладом и переламывающимся стволом — M79.',
                              'A break-open single-shot launcher with a wooden stock: the M79.')),
    ('Bazooka', T('Труба на плечі з видимою ракетою — «Базука» M1 / РПГ.', 'Труба на плече с видимой ракетой — «Базука» M1 / РПГ.',
                  'A shoulder tube with the rocket showing: the M1 Bazooka / RPG.')),
    ('Rocket Launcher', T('Короб на чотири ракети — американський M202 FLASH.', 'Короб на четыре ракеты — американский M202 FLASH.',
                          'A box holding four rockets: the American M202 FLASH.')),
    ('Flamer', T('Струменевий вогнемет із жовтим балоном прямо на зброї; у реальних піхотних вогнеметів бак зазвичай ранцевий.',
                 'Струйный огнемёт с жёлтым баллоном прямо на оружии; у реальных пехотных огнемётов бак обычно ранцевый.',
                 'A flamethrower with its yellow tank on the weapon itself; real infantry flamethrowers usually carry a backpack tank.')),
    ('High MG', T('Важкий кулемет із коробкою набоїв — на зразок M2 Browning чи ДШК.',
                  'Тяжёлый пулемёт с патронной коробкой — вроде M2 Browning или ДШК.',
                  'A heavy machine gun with an ammunition box, like the M2 Browning or the DShK.')),
]
EXPLOSIVES = [
    ('Froggy', T('Кругла осколкова граната з важелем — як M67 чи РГД.', 'Круглая осколочная граната с рычагом — как M67 или РГД.',
                 'A round fragmentation grenade with a lever, like the M67 or RGD.')),
    ('Molotov', T('Пляшка з ганчіркою — справжній «коктейль Молотова».', 'Бутылка с тряпкой — настоящий «коктейль Молотова».',
                  'A bottle with a rag: the real-world Molotov cocktail.')),
    ('Anti-Tank Mine', T('Плоский металевий диск натискної дії — як ТМ-62.', 'Плоский металлический диск нажимного действия — как ТМ-62.',
                         'A flat metal pressure disc, like the TM-62.')),
    ('Aerial Bomb / Big Bomb', T('Краплеподібні бомби зі стабілізаторами часів Другої світової.',
                                 'Каплевидные бомбы со стабилизаторами времён Второй мировой.',
                                 'Teardrop bombs with tail fins, as in the Second World War.')),
    ('Nuka Missile', T('Зелена ракета на стабілізаторах із червоним поясом — образ балістичної ракети.',
                       'Зелёная ракета на стабилизаторах с красным поясом — образ баллистической ракеты.',
                       'A green finned rocket with a red band: the image of a ballistic missile.')),
]
UNIFORM = [
    (T('Cletta, каска', 'Cletta, каска', 'Cletta helmet'),
     T('Округла каска (файл sov_helm) — радянська СШ-40.', 'Округлая каска (файл sov_helm) — советская СШ-40.',
       'A rounded helmet (file sov_helm): the Soviet SSh-40.')),
    (T('Imperata, каска', 'Imperata, каска', 'Imperata helmet'),
     T('Каска з відігнутим краєм на потилиці (imp_helm) — силует німецького штальгельма.',
       'Каска с отогнутым краем на затылке (imp_helm) — силуэт немецкого штальгельма.',
       'A helmet flaring at the neck (imp_helm): the German Stahlhelm silhouette.')),
    (T('Cletta, офіцер', 'Cletta, офицер', 'Cletta officer'),
     T('Низький головний убір (sov_cap) — схожий на пілотку.', 'Низкий головной убор (sov_cap) — похож на пилотку.',
       'A low cap (sov_cap), much like a garrison cap.')),
    (T('Imperata, офіцер', 'Imperata, офицер', 'Imperata officer'),
     T('Високий убір із плюмажем (imp_cap) — як ківер чи пікельгаубе XIX століття.',
       'Высокий убор с плюмажем (imp_cap) — как кивер или пикельхаубе XIX века.',
       'A tall plumed headdress (imp_cap), like a 19th-century shako or Pickelhaube.')),
]
EMBLEMS = [
    ('Cletta', T('Шестірня, зірка й золотий вінок — прийоми радянської геральдики (вінок колосся, шестірня).',
                 'Шестерня, звезда и золотой венок — приёмы советской геральдики (венок колосьев, шестерня).',
                 'A cogwheel, a star and a golden wreath: devices of Soviet heraldry (grain wreath, cogwheel).')),
    ('Imperata', T('Червоний орел із розпростертими крилами на щиті — традиційний імперський орел європейських гербів.',
                   'Красный орёл с распростёртыми крыльями на щите — традиционный имперский орёл европейских гербов.',
                   'A red spread eagle on a shield: the traditional imperial eagle of European coats of arms.')),
]
MELEE = [
    ('Trench Shovel', T('Коротка окопна лопата — мала піхотна лопата, якою солдати і копали, і билися.',
                        'Короткая окопная лопата — малая пехотная лопата, которой солдаты и копали, и дрались.',
                        'A short entrenching tool, used by soldiers both for digging and for fighting.')),
    ('Bayonet', T('Ніж із кільцем під ствол — армійський багнет-ніж (на зразок американського M9).',
                  'Нож с кольцом под ствол — армейский штык-нож (вроде американского M9).',
                  'A knife with a muzzle ring: an army knife bayonet (like the US M9).')),
    ('Riot Shield', T('Прямокутний щит з оглядовим вікном — поліцейський протиударний щит.',
                      'Прямоугольный щит со смотровым окном — полицейский противоударный щит.',
                      'A rectangular shield with a viewing slot: a police riot shield.')),
]
VEHICLES = [
    ('W.Tank M1', T('Дерев\'яний корпус на гусеницях з відкритою гарматою — радше саморобна бронетехніка або перші танки Першої світової, ніж серійна машина.',
                    'Деревянный корпус на гусеницах с открытой пушкой — скорее самодельная бронетехника или первые танки Первой мировой, чем серийная машина.',
                    'A wooden hull on tracks with an open gun: closer to improvised armour or the first tanks of the Great War than to a production model.')),
    ('High MG', T('Великокаліберний кулемет на тринозі, як M2 Browning чи ДШК.', 'Крупнокалиберный пулемёт на треноге, как M2 Browning или ДШК.',
                  'A heavy machine gun on a tripod, like the M2 Browning or the DShK.')),
    ('Mortar', T('Товстий ствол на дерев\'яному лафеті — нагадує кріпосні мортири XIX століття, а не сучасний піхотний міномет.',
                 'Толстый ствол на деревянном лафете — напоминает крепостные мортиры XIX века, а не современный пехотный миномёт.',
                 'A thick barrel on a wooden carriage: more like 19th-century siege mortars than a modern infantry mortar.')),
]


# --- the attachments page -------------------------------------------------------------------
def attachments(lang):
    def t(ua, ru, en):
        return T(ua, ru, en)[lang]
    out = ['<!-- title: %s | blurb: %s | short: %s -->' % (
        t('Насадки на зброю', 'Насадки на оружие', 'Gun attachments'),
        t('Меню, що куди чіпляється і як виглядає', 'Меню, что куда крепится и как выглядит', 'The menu, what fits and how it looks'),
        t('Насадки', 'Насадки', 'Attachments'))]
    out.append('<h3>%s</h3>' % t('Інтерфейс', 'Интерфейс', 'The interface'))
    out.append('<p>%s</p>' % t(
        'Панель із малюнком зброї відкривається разом з інвентарем. Від зброї йдуть три лінії до комірок: угорі посередині — <b>лазерний указник</b>, унизу посередині — <b>підствольний гранатомет</b>, унизу праворуч — <b>штик</b>.',
        'Панель с рисунком оружия открывается вместе с инвентарём. От оружия идут три линии к ячейкам: вверху посередине — <b>лазерный указатель</b>, внизу посередине — <b>подствольник</b>, внизу справа — <b>штык</b>.',
        'A panel with a drawing of a gun opens with your inventory. Three lines lead from the gun to the cells: top middle is the <b>laser pointer</b>, bottom middle the <b>underbarrel \'nader</b>, bottom right the <b>bayonet</b>.'))
    out.append(grid([fig('menu_addons_off', t('Нема чого чіпляти', 'Нечего крепить', 'Nothing to attach')),
                     fig('menu_addons_on', t('Комірки світяться: є і насадка, і зброя в руках',
                                             'Ячейки горят: есть и насадка, и оружие в руках',
                                             'Lit cells: you have the part and a gun in hand'))], 290))
    out.append('<h3>%s</h3>' % t('Як користуватися', 'Как пользоваться', 'How to use it'))
    out.append(t(
        '<ol><li>Купіть насадку в <a href="shops.html">Crafting Table</a>: вона має лежати в інвентарі.</li><li>Візьміть у руки зброю.</li><li>Відкрийте інвентар і натисніть підсвічену комірку.</li><li>Насадка переїде на зброю й залишиться на ній, навіть коли ви покладете зброю в інвентар.</li></ol>',
        '<ol><li>Купите насадку в <a href="shops.html">Crafting Table</a>: она должна лежать в инвентаре.</li><li>Возьмите в руки оружие.</li><li>Откройте инвентарь и нажмите подсвеченную ячейку.</li><li>Насадка переедет на оружие и останется на нём, даже когда вы уберёте оружие в инвентарь.</li></ol>',
        '<ol><li>Buy the attachment at the <a href="shops.html">Crafting Table</a>; it has to be in your inventory.</li><li>Take a gun in your hands.</li><li>Open the inventory and click the lit cell.</li><li>The part moves to the gun and stays on it, also while the gun is in your inventory.</li></ol>'))
    out.append('<p class="note">%s</p>' % t(
        'Нова підствольна насадка (штик або гранатомет) замінює попередню, а стара падає поруч. Штик і підствольник спрацьовують від клавіші Пробіл, зброя стріляє як звичайно.',
        'Новая подствольная насадка (штык или подствольник) заменяет прежнюю, а старая падает рядом. Штык и подствольник срабатывают на Пробел, оружие стреляет как обычно.',
        'A new under-barrel part (bayonet or \'nader) replaces the old one, which drops next to you. Bayonet and \'nader work with Space; the gun fires as usual.'))
    out.append('<h3>%s</h3>' % t('Що приймає', 'Что принимает', 'What it takes'))
    head = T(('Насадка', 'Іконка й у світі', 'Дія', 'Ціна (стіл)'), ('Насадка', 'Иконка и в мире', 'Действие', 'Цена (стол)'),
             ('Part', 'Icon and world', 'Effect', 'Price (table)'))[lang]
    out.append(table(head, [
        ('Laser Pointer', img('i_pointer'), t('промінь уздовж ствола', 'луч вдоль ствола', 'a beam along the barrel'), '3 Steel'),
        ('Bayonet', img('i_bayonet'), t('90 шкоди зблизька, 160 у падінні (Пробіл)', '90 урона вблизи, 160 в падении (Пробел)',
                                        '90 damage up close, 160 while falling (Space)'), '6 Steel'),
        ('Underbarrel \'Nader', img('i_underbarrelnader'), t('постріл гранатою Froggy (Пробіл)', 'выстрел гранатой Froggy (Пробел)',
                                                            'fires a Froggy grenade (Space)'), '30 Steel')]))
    out.append('<p>%s</p>' % t(
        'Комірки працюють з будь-якою вогнепальною зброєю в руках. Ці три насадки виглядають однаково в інвентарі й у світі.',
        'Ячейки работают с любым огнестрельным оружием в руках. Эти три насадки одинаково выглядят в инвентаре и в мире.',
        'The cells work with any firearm you hold. These three parts look the same in the inventory and in the world.'))
    out.append('<h3>%s</h3>' % t('Зброя з насадками одразу', 'Оружие с насадками сразу', 'Guns that come fitted'))
    out.append(t('<ul><li><b>Semi-Auto Rifle</b> — штик.</li><li><b>Assault Rifle</b> — лазерний указник і підствольник.</li><li><b>Sniper Rifle</b> — лазерний указник.</li></ul>',
                 '<ul><li><b>Semi-Auto Rifle</b> — штык.</li><li><b>Assault Rifle</b> — лазерный указатель и подствольник.</li><li><b>Sniper Rifle</b> — лазерный указатель.</li></ul>',
                 '<ul><li><b>Semi-Auto Rifle</b>: bayonet.</li><li><b>Assault Rifle</b>: laser pointer and underbarrel \'nader.</li><li><b>Sniper Rifle</b>: laser pointer.</li></ul>'))
    combos = [('svt_bayonet', t('Semi-Auto Rifle + штик', 'Semi-Auto Rifle + штык', 'Semi-Auto Rifle + bayonet')),
              ('m16_full', t('Assault Rifle + указник і гранатомет', 'Assault Rifle + указатель и подствольник',
                             'Assault Rifle + pointer and \'nader')),
              ('sniper_pointer', t('Sniper Rifle + указник', 'Sniper Rifle + указатель', 'Sniper Rifle + pointer')),
              ('ppsh_bayonet', t('Drum SMG + штик', 'Drum SMG + штык', 'Drum SMG + bayonet')),
              ('ppsh_nader', t('Drum SMG + гранатомет', 'Drum SMG + подствольник', 'Drum SMG + \'nader'))]
    out.append('<h3>%s</h3>' % t('Як це виглядає', 'Как это выглядит', 'How it looks'))
    out.append(grid([fig('a_' + c, n) for c, n in combos], 260))
    out.append(grid([fig('ha_' + c, n) for c, n in combos], 300))
    return '\n'.join(out) + '\n'


# --- page edits -------------------------------------------------------------------------------
def block(text, bid, body, after=None):
    """Replace the generated block bid, or add it after the line containing `after` (else at the end)."""
    wrapped = '<!-- gen:%s -->%s<!-- /gen:%s -->' % (bid, body, bid)
    pattern = r'<!-- gen:%s -->.*?<!-- /gen:%s -->' % (bid, bid)
    if re.search(pattern, text, re.S):
        return re.sub(pattern, lambda m: wrapped, text, flags=re.S)
    if after:
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if after in line:
                return '\n'.join(lines[:i + 1] + [wrapped] + lines[i + 1:])
        raise SystemExit('no anchor %r for block %s' % (after, bid))
    return text.rstrip('\n') + '\n' + wrapped + '\n'


# the framed 24 px icons of the first version -> plain pictures, big in table name cells
PLAIN = {n: 'g_' + n for n in ('revolver drumsmg pocketsmg semipistol semirifle assault sniper atr pumpshotgun autoshotgun '
                               'nader bazooka multibazooka flamer highmg').split()}
PLAIN.update({n: 'i_' + n for n in 'bayonet shovel wrench bino helm hehelm medhelm bandage firstaid'.split()})
PLAIN.update({'hammer': 'i_masonhammer', 'pill': 'i_drug', 'bigmed': 'i_bigmedkit'})
ICON = r'<span class="ic" style="background-image:url\(\.\./assets/img/(\w+)\.png\)"></span>'


def unframe(text):
    text = re.sub(r'(<td class="n">)' + ICON + r'\s*', lambda m: m.group(1) + img(PLAIN[m.group(2)]) + '<br>', text)
    return re.sub(ICON, lambda m: img(PLAIN[m.group(1)]), text)


# shop tables follow the order of the buttons in the in-game menu
ARMORY = (['g_' + n for n in ('revolver drumsmg pumpshotgun semirifle nader bazooka semipistol pocketsmg autoshotgun '
                              'assault sniper atr flamer multibazooka').split()]
          + ['i_' + n for n in ('froggy molotov abomb landmine tankmine helm hehelm lowcal draground tankshells '
                                'shells fuelcanister highpow sugoma bino food firstaid bigmedkit').split()])
CRAFT = ['i_' + n for n in ('bucket crate knightshield helm froggy landmine riotshield bino bayonet pointer underbarrelnader '
                            'lowcal draground tankshells lantern highpow shells wrench masonhammer steelcrate tankmine '
                            'medhelm bandage shovel').split()]
YARD = ['i_tank', 'i_mortar', 'i_nuka', 'i_tripod']


def reorder(text):
    # the Construction Yard rows show the shop's own icons
    for old, new in (('o_tank', 'i_tank'), ('o_mortar', 'i_mortar'), ('g_highmg', 'i_tripod')):
        text = re.sub(r'<img src="\.\./assets/img/%s\.png"[^>]*>' % old, lambda m: img(new), text)
    if 'i_bucket' not in text:
        text = re.sub(r'<td>\s*Bucket</td>', lambda m: '<td>%s Bucket</td>' % img('i_bucket'), text)
    # the medic helmet is a button of the Crafting Table menu too
    m = re.search(r'\n<p><img src="\.\./assets/img/i_medhelm\.png"[^>]*> Medic Helmet: 1 Combat Helmet \+ 1 ([^<]*?)\.</p>', text)
    if m:
        heart = m.group(1)
        text = text[:m.start()] + text[m.end():]
        row = text.rindex('<tr>', 0, text.index('i_bandage.png'))
        text = (text[:row] + '<tr><td>%s Medic Helmet</td><td>1 Combat Helmet + 1 %s</td></tr>\n' % (img('i_medhelm'), heart)
                + text[row:])

    def sort(m):
        rows = re.findall(r'<tr><td>.*?</tr>', m.group(0))
        if not rows:
            return m.group(0)
        names = [re.search(r'/img/(\w+)\.png', r) for r in rows]
        order = next((o for o in (ARMORY, CRAFT, YARD) if all(n and n.group(1) in o for n in names)), None)
        if order is None:
            raise SystemExit('shop rows outside the menu order: %s' % [n and n.group(1) for n in names])
        it = iter([r for _, r in sorted(zip(names, rows), key=lambda p: order.index(p[0].group(1)))])
        return re.sub(r'<tr><td>.*?</tr>', lambda _: next(it), m.group(0))
    return re.sub(r'<table>.*?</table>', sort, text, flags=re.S)


MENU_NOTE = T('Меню в грі. Розкладку комірок відтворено з коду, рамки спрощені; таблиці йдуть у тому ж порядку — зліва направо, згори вниз.',
              'Меню в игре. Раскладка ячеек восстановлена по коду, рамки упрощены; таблицы идут в том же порядке — слева направо, сверху вниз.',
              'The in-game menu. Cell layout rebuilt from the code, frames simplified; the tables follow the same order, left to right and top to bottom.')


def shop_menu(lang, name):
    return '<div style="overflow-x:auto">%s</div><p><small>%s</small></p>' % (img(name), MENU_NOTE[lang])


def edit(page, lang, text):
    def t(ua, ru, en):
        return T(ua, ru, en)[lang]
    text = unframe(text)
    if page == 'pistols':
        text = block(text, 'hands', hands(lang, [('revolver', 'Revolver'), ('semipistol', 'Semi-Auto Pistol'),
                                                 ('drumsmg', 'Drum SMG'), ('pocketsmg', 'Pocket SMG')]))
        text = block(text, 'real', real(lang, PISTOLS))
    elif page == 'rifles':
        text = block(text, 'hands', hands(lang, [('semirifle', 'Semi-Auto Rifle'), ('assault', 'Assault Rifle'),
                                                 ('sniper', 'Sniper Rifle'), ('atr', 'Anti-Tank Rifle')]))
        text = block(text, 'prone', '<h3>%s</h3><p>%s</p>%s%s' % (
            H_PRONE[lang], P_PRONE[lang], prone('sniper', 'Sniper Rifle'), prone('atr', 'Anti-Tank Rifle')))
        text = block(text, 'real', real(lang, RIFLES))
    elif page == 'shotguns':
        text = block(text, 'hands', hands(lang, [('pumpshotgun', 'Pump Shotgun'), ('autoshotgun', 'Auto Shotgun')]))
        text = block(text, 'real', real(lang, SHOTGUNS))
    elif page == 'heavy':
        text = block(text, 'hands', hands(lang, [('nader', 'Single Shot \'Nader'), ('bazooka', 'Bazooka'),
                                                 ('multibazooka', 'Rocket Launcher'), ('flamer', 'Flamer'), ('highmg', 'High MG')]))
        text = block(text, 'real', real(lang, HEAVY))
    elif page == 'melee':
        text = block(text, 'icons', icons(lang, [('Brick Hammer', 'i_masonhammer', 'w_masonhammer')]))
        text = block(text, 'real', real(lang, MELEE))
    elif page == 'explosives':
        text = block(text, 'icons', icons(lang, [('Froggy', 'i_froggy', 'w_froggy')]))
        text = block(text, 'real', real(lang, EXPLOSIVES))
    elif page == 'ammo':
        intro = t('В інвентарі — повна пачка, у світі — окремі набої. Танковий снаряд, патрон Драгунова й каністра лежать такими, як на іконці.',
                  'В инвентаре — полная пачка, в мире — отдельные патроны. Танковый снаряд, патрон Драгунова и канистра лежат такими, как на иконке.',
                  'The inventory shows a full stack, the world a single round. The tank shell, Dragunov round and canister lie as their icons show.')
        rows = [(name, img('i_' + k), img('w_' + k)) for k, name in
                (('lowcal', 'Lowcal'), ('highpow', 'Highpow'), ('shells', 'Shotgun Shells'))]
        text = block(text, 'icons', '<h3>%s</h3><p>%s</p>%s' % (H_ICONS[lang], intro, table(HEAD_ICONS[lang], rows)))
    elif page == 'health':
        text = block(text, 'icons', icons(lang, [('First Aid Kit', 'i_firstaid', 'w_firstaid'),
                                                 ('B.I.G Med Kit', 'i_bigmedkit', 'w_bigmedkit'),
                                                 ('Red Drug Pill', 'i_drug', 'w_drug')]))
    elif page == 'vehicles':
        text = block(text, 'icons', icons(lang, [('W.Tank M1', 'i_tank', 'o_tank'), ('High MG', 'i_tripod', 'o_tripod'),
                                                 ('Mortar', 'i_mortar', 'o_mortar')]))
        text = block(text, 'real', real(lang, VEHICLES))
    elif page == 'gear':
        note = t('Шоломи в інвентарі й на землі виглядають однаково; на голові солдата бойова каска залежить від королівства.',
                 'Шлемы в инвентаре и на земле выглядят одинаково; на голове солдата боевая каска зависит от королевства.',
                 'Helmets look the same in the inventory and on the ground; on a soldier\'s head the combat helmet depends on the kingdom.')
        link = t('Штик, підствольний гранатомет і лазерний указник — на окремій сторінці <a href="attachments.html">«Насадки на зброю»</a>.',
                 'Штык, подствольник и лазерный указатель — на отдельной странице <a href="attachments.html">«Насадки на оружие»</a>.',
                 'Bayonet, underbarrel \'nader and laser pointer have their own page: <a href="attachments.html">Gun attachments</a>.')
        title = t('Насадки на зброю', 'Насадки на оружие', 'Gun attachments')
        if 'attachments.html' not in text:
            # the old section ran from its heading to the next one
            heads = [m for m in re.finditer(r'<h3>.*?</h3>', text)]
            section = next(i for i, m in enumerate(heads) if re.search(r'Насадк|[Aa]ttachment|[Aa]ddon', m.group(0)))
            text = (text[:heads[section].start()] + '<h3>%s</h3>\n<p>%s</p>\n' % (title, link)
                    + text[heads[section + 1].start():])
        text = block(text, 'icons', '<p>%s</p>' % note + icons(lang, [('Binoculars', 'i_bino', 'w_bino')]))
        text = block(text, 'real', real(lang, [(name[lang], words) for name, words in UNIFORM]))
    elif page == 'about':
        text = block(text, 'real', real(lang, EMBLEMS))
    elif page == 'shops':
        text = reorder(text)
        for bid, anchor, name in (('armory', 'o_armory', 'menu_armory'), ('craft', 'o_craft', 'menu_craft'),
                                  ('yard', 'o_yard', 'menu_yard')):
            text = block(text, bid, shop_menu(lang, name), after=anchor + '.png')
    return text


def fit(page, text):
    scale = SCALE.get(page, DEFAULT_SCALE)

    def tag(m):
        name, alt = m.group(1), re.search(r'alt="([^"]*)"', m.group(0))
        w, h = Image.open(os.path.join(SRC, 'img', name + '.png')).size
        # dark sprites on the dark theme: a light edge that follows their shape, no box
        glow = ';filter:drop-shadow(0 0 1px #e8e2ff) drop-shadow(0 0 3px #8d83b8)' if name.startswith(LIT) else ''
        return ('<img src="../assets/img/%s.png" alt="%s" width="%d" height="%d" '
                'style="image-rendering:pixelated;vertical-align:middle;max-width:none%s">'
                % (name, alt.group(1) if alt else '', w * scale, h * scale, glow))
    text = re.sub(r'<img src="\.\./assets/img/(\w+)\.png"[^>]*>', tag, text)
    text = text.replace('<td class="n"><img', '<td class="n" style="text-align:center"><img')
    # galleries of equally sized pictures line up in a grid
    return text.replace('display:flex;flex-wrap:wrap;gap:26px;align-items:flex-end;margin:14px 0',
                        'display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:18px 10px;'
                        'align-items:end;justify-items:center;margin:14px 0')


def write(path, text):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def home():
    site_path = os.path.join(SRC, 'site.json')
    site = json.load(open(site_path, encoding='utf-8'))
    for group in site['groups']:
        if group['id'] == 'arsenal' and 'attachments' not in group['pages']:
            group['pages'].append('attachments')
    site['pages']['attachments'] = {'color': '#8fa8ff', 'icon': 'bayonet.png'}
    # poster and emblems have the same art pixel size in these widths, and shrink together
    for lang, text in site['tagline'].items():
        up = '' if lang == 'ua' else '../'

        def pic(name, width):
            return ('<img src="%sassets/img/%s.png" alt="" style="image-rendering:pixelated;width:%s;vertical-align:middle">'
                    % (up, name, width))
        names = ('Клета', 'Императа') if lang == 'ru' else ('Cletta', 'Imperata')
        site['tagline'][lang] = (
            text.split('<br><br>')[0] + '<br><br><span style="display:block;max-width:480px;margin:auto">'
            + pic('poster', '100%') + '<br><br><span style="display:flex;justify-content:center;gap:6%">'
            + pic('emblem_c', '26.667%') + pic('emblem_i', '26.667%') + '</span>'
            + '<small>%s &nbsp;·&nbsp; %s</small></span>' % names)
    write(site_path, json.dumps(site, ensure_ascii=False, indent=2) + '\n')


def main():
    for lang in LANGS:
        write(os.path.join(SRC, 'pages', lang, 'attachments.html'), fit('attachments', attachments(lang)))
        for path in glob.glob(os.path.join(SRC, 'pages', lang, '*.html')):
            page = os.path.basename(path)[:-5]
            if page != 'attachments':
                text = open(path, encoding='utf-8').read()
                write(path, fit(page, edit(page, lang, text)))
    home()
    print('pages updated')


if __name__ == '__main__':
    main()

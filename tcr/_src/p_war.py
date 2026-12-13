"""Weapons, ammunition, explosives, armour, vehicles, sentries."""
from gen import *
from notes import N


def num(v):
    try:
        return float(str(v).rstrip('f'))
    except (TypeError, ValueError):
        return None


def sec(v):
    x = num(v)
    return '—' if x is None else ('%.2f' % (x / 30)).rstrip('0').rstrip('.') + '\u00a0s'


def gun_table(tier):
    rows = []
    for b, g in sorted(guns.items(), key=lambda kv: (kv[1]['st'].get('AMMO_BLOB', ''), name_of(kv[0]))):
        if '/%s/' % tier not in '/' + g['file']:
            continue
        s = g['st']
        ammo = s.get('AMMO_BLOB', '').strip('"')
        dmg, shots = num(s.get('B_DAMAGE')), num(s.get('B_PER_SHOT', '1')) or 1
        if dmg is None:
            dtext = ('снаряд', 'снаряд', 'projectile')
        else:
            dtext = '%g' % dmg + (' × %d' % shots if shots > 1 else '')

        def name(l, b=b):
            return '%s <b>%s</b>' % (pic(b), html.escape(name_of(b)))

        def ammo_cell(l, ammo=ammo):
            return '%s %s' % (pic(ammo), name_of(ammo)) if ammo else ('газ у руках', 'газ в руках', 'carried gas')[LANGS.index(l)]

        rows.append([name, ammo_cell, dtext, s.get('TOTAL', '—'), sec(s.get('FIRE_INTERVAL')), sec(s.get('RELOAD_TIME')),
                     N.get(b, ('', '', ''))])
    return table([('Зброя', 'Оружие', 'Weapon'), ('Набої', 'Патроны', 'Ammo'), ('Шкода', 'Урон', 'Damage'), ('Магазин', 'Магазин', 'Mag'),
                  ('Темп', 'Темп', 'Fire delay'), ('Перезар.', 'Перезар.', 'Reload'), WHAT], rows)


import html

STATS = note(('Числа взяті з налаштувань зброї: «шкода» — базова за одну кулю (× кількість куль у пострілі), до броні та інших модифікаторів; 1 серце = 0,5 одиниці здоров’я. «Темп» — пауза між пострілами; «перезарядка» — значення одного циклу (дробовики заряджають по набою).',
              'Числа взяты из настроек оружия: «урон» — базовый за одну пулю (× число пуль в выстреле), до брони и модификаторов; 1 сердце = 0,5 единицы здоровья. «Темп» — пауза между выстрелами; «перезарядка» — один цикл.',
              'Numbers come from the gun settings: damage is the base value per bullet (× bullets per shot) before armour and modifiers; 1 heart = 0.5 health. Fire delay is the pause between shots; reload is one cycle.'))

page('firearms', ('Вогнепальна зброя', 'Огнестрельное оружие', 'Firearms'),
     ('Пістолети, гвинтівки, дробовики, кулемети', 'Пистолеты, винтовки, дробовики, пулемёты', 'Pistols, rifles, shotguns, machine guns'), [
    STATS,
    h(('Базова', 'Базовое', 'Basic')), gun_table('Tier1'),
    h(('Просунута', 'Продвинутое', 'Advanced')), gun_table('Tier2'),
    p(('Де купити: <a href="gunsmith.html">Gunsmith</a>, <a href="advancedws.html">Advanced Weapon Shop</a>, <a href="merchants.html">торговці</a>.', 'Где купить: <a href="gunsmith.html">Gunsmith</a>, <a href="advancedws.html">Advanced Weapon Shop</a>, <a href="merchants.html">торговцы</a>.', 'Buy at the <a href="gunsmith.html">Gunsmith</a>, <a href="advancedws.html">Advanced Weapon Shop</a> or <a href="merchants.html">merchants</a>.')),
])

page('upfguns', ('Зброя UPF', 'Оружие UPF', 'UPF guns'), ('Куряча зброя та її покращення', 'Куриное оружие и его улучшения', 'Chicken weaponry and upgrades'), [
    STATS, gun_table('TierUPF'),
    p(('Джерела: кури UPF (випадає з них), <a href="upfstore.html">магазин і Chicken Coop</a>, лінія збирання (<a href="smelting.html">заводи</a>), покращення в <a href="upfshop.html">UPF Weapon Shop</a>.',
       'Источники: куры UPF (выпадает), <a href="upfstore.html">магазин и Chicken Coop</a>, сборочная линия (<a href="smelting.html">заводы</a>), улучшения в <a href="upfshop.html">UPF Weapon Shop</a>.',
       'Sources: UPF chickens (drops), the <a href="upfstore.html">store and Chicken Coop</a>, the assembly line (<a href="smelting.html">factories</a>), upgrades at the <a href="upfshop.html">UPF Weapon Shop</a>.')),
])

page('alien', ('Енергозброя прибульців', 'Энергооружие пришельцев', 'Alien energy weapons'), ('Бластери, лазери, Charge-зброя', 'Бластеры, лазеры, Charge-оружие', 'Blasters, lasers, charge weapons'), [
    STATS, gun_table('TierAlien'),
    p(('Більшість стріляє <b>мітрилом</b>. Джерела: <a href="ancient.html">стародавні машини</a>, лут космічних ракет, події з уламками.', 'Большинство стреляет <b>мифрилом</b>. Источники: <a href="ancient.html">древние машины</a>, лут ракет, обломки.', 'Most fire <b>mithril</b>. Sources: <a href="ancient.html">ancient machines</a>, rocket loot, wreckage events.')),
])

page('special', ('Особлива зброя', 'Особое оружие', 'Special weapons'), ('Вогнемети, гранатомети, ракети, газ', 'Огнемёты, гранатомёты, ракеты, газ', 'Flamers, launchers, rockets, gas'), [
    STATS, gun_table('Special'),
    h(('Зброя культів', 'Оружие культов', 'Cult weapons')), gun_table('Cocok'), gun_table('SwagLag'),
    gallery('dartgun', 'raygun', 'demonicartifact', 'mithrios', 'repairray', 'rip', 'guidedrocket', 'cruisemissile'),
    p(('Ретро-зброю вівтаря TFlippy та інші дари богів див. у <a href="altars.html">вівтарях</a>.', 'Ретро-оружие алтаря TFlippy и другие дары богов — в <a href="altars.html">алтарях</a>.', 'Retro weapons of the TFlippy altar and other divine gifts are on the <a href="altars.html">altars</a> page.')),
    h(('Адмінська зброя', 'Админское оружие', 'Admin weapons')),
    p(('У файлах є ще зброя з теки TierAdmin (As Val, Barrett M82, G18, SPAS-12, Vector, USP-S та інші). Звичайного способу отримати її в матчі не знайдено.',
       'В файлах есть оружие из папки TierAdmin (As Val, Barrett M82, G18, SPAS-12, Vector, USP-S и др.). Обычного способа получить его не найдено.',
       'The files also contain TierAdmin weapons (As Val, Barrett M82, G18, SPAS-12, Vector, USP-S and more). No normal way to obtain them was found.')),
])


def rows_of(pairs):
    out = []
    for b, extra in pairs:
        def name(l, b=b):
            return '%s <b>%s</b>' % (pic(b), html.escape(name_of(b)))
        out.append([name, extra if extra is not None else N.get(b, ('', '', ''))])
    return out


def plain(*blobs):
    return table([ITEM, WHAT], rows_of([(b, None) for b in blobs]))


page('ammo', ('Боєприпаси', 'Боеприпасы', 'Ammunition'), ('Усі набої та чим ними стріляють', 'Все патроны и чем ими стреляют', 'All ammo and what fires it'), [
    table([('Набої', 'Патроны', 'Ammo'), ('Зброя', 'Оружие', 'Fired by'), WHAT], [
        [lambda l, a=a: '%s <b>%s</b>' % (pic(a), name_of(a)),
         lambda l, a=a: ', '.join(name_of(b) for b, g in sorted(guns.items()) if g['st'].get('AMMO_BLOB', '').strip('"') == a and 'TierAdmin' not in g['file']) or ('—' if a not in EXTRA else t(EXTRA[a], l)),
         N.get(a, ('', '', ''))]
        for a in ('mat_banditammo', 'mat_pistolammo', 'mat_rifleammo', 'mat_shotgunammo', 'mat_sniperammo', 'mat_gatlingammo', 'mat_grenade', 'mat_smallrocket',
                  'mat_sawrocket', 'mat_sammissile', 'mat_mithril', 'mat_mithrilenriched', 'mat_steelingot', 'mat_fuel', 'mat_oil', 'mat_acid', 'mat_lancerod',
                  'mat_mininuke', 'mat_tankshell', 'mat_howitzershell', 'mat_arrows', 'mat_firearrows', 'mat_waterarrows', 'mat_bombarrows', 'mat_battery')]),
    note(('Колір і вигляд кулі залежать від зброї: бандитська, гаус, бластерна та плазмова мають власні картинки; безшумна зброя кулі не показує.',
          'Вид пули зависит от оружия: бандитская, гаусс, бластерная и плазменная имеют свои картинки; у бесшумного оружия пуля не видна.',
          'The bullet look depends on the gun: bandit, gauss, blaster and plasma rounds have their own pictures; suppressed guns show none.')),
])

EXTRA = {
    'mat_tankshell': ('танки, артилерія', 'танки, артиллерия', 'tanks, artillery'),
    'mat_howitzershell': ('гаубиця', 'гаубица', 'howitzer'),
    'mat_arrows': ('лук, арбалет', 'лук, арбалет', 'bow, crossbow'),
    'mat_firearrows': ('лук, арбалет', 'лук, арбалет', 'bow, crossbow'),
    'mat_waterarrows': ('лук, арбалет', 'лук, арбалет', 'bow, crossbow'),
    'mat_battery': ('електротурелі, шокер, дрон, вежа променя', 'электротурели, шокер, дрон, башня луча', 'electric turrets, taser, drone, beam tower'),
}

page('melee', ('Ближній бій і пастки', 'Ближний бой и ловушки', 'Melee and traps'), ('Катана, кийки, батіг, капкан', 'Катана, дубинки, хлыст, капкан', 'Katana, truncheons, whip, bear trap'), [
    table([ITEM, WHAT], rows_of([
        ('katana', ('Меч самурая', 'Меч самурая', 'Samurai sword')), ('nightstick', ('Кийок (продає бомж)', 'Дубинка (продаёт бомж)', 'Truncheon (sold by the hobo)')),
        ('nightstickb', ('Міцніший кийок', 'Более прочная дубинка', 'Tougher truncheon')), ('whip', ('Шкіряний батіг', 'Кожаный хлыст', 'Leather whip')),
        ('beartrap', ('Капкан на ворогів', 'Капкан на врагов', 'Bear trap')), ('taser', None), ('saw', None)])),
    p(('Крамничного джерела катани, батога й капкана в коді не знайдено.', 'Лавочного источника катаны, хлыста и капкана в коде не найдено.', 'No shop source was found for the katana, whip or bear trap.')),
])

page('explosives', ('Гранати й міни', 'Гранаты и мины', 'Grenades and mines'), ('Ручна вибухівка та міни', 'Ручная взрывчатка и мины', 'Hand explosives and mines'), [
    h(('Гранати', 'Гранаты', 'Grenades')),
    plain('mat_fraggrenade', 'mat_smokegrenade', 'mat_flashgrenade', 'mat_dynamite', 'mat_molotov', 'mat_bombs'),
    p(('Є також Glue Grenade та Liquid Concrete Grenade; крамниці для них не знайдено.', 'Есть также Glue Grenade и Liquid Concrete Grenade; лавки для них не найдено.', 'Glue and Liquid Concrete grenades also exist; no shop sells them.')),
    h(('Міни та заряди', 'Мины и заряды', 'Mines and charges')),
    plain('mine', 'fragmine', 'faultymine', 'claymore', 'claymoreremote', 'keg', 'suicidevest'),
    p(('Ціни — у <a href="bombshop.html">Demolitionist’s Workshop</a>.', 'Цены — в <a href="bombshop.html">Demolitionist’s Workshop</a>.', 'Prices are at the <a href="bombshop.html">Demolitionist’s Workshop</a>.')),
])

page('bombs', ('Бомби, ракети, ядерка', 'Бомбы, ракеты, ядерка', 'Bombs, missiles, nukes'), ('Авіабомби та боєголовки', 'Авиабомбы и боеголовки', 'Air bombs and warheads'), [
    h(('Бомби (скидаються з техніки)', 'Бомбы (сбрасываются с техники)', 'Bombs (dropped from vehicles)')),
    plain('mat_smallbomb', 'mat_incendiarybomb', 'mat_bunkerbuster', 'mat_stunbomb', 'mat_clusterbomb', 'mat_dirtybomb', 'mat_bigbomb'),
    h(('Ядерні та великі заряди', 'Ядерные и крупные заряды', 'Nuclear and big charges')),
    table([ITEM, ('Джерело', 'Источник', 'Source'), WHAT], [
        [lambda l, b=b: '%s <b>%s</b>' % (pic(b), name_of(b)), src, N.get(b, ('', '', ''))] for b, src in [
            ('mat_mininuke', ('Demolitionist’s Workshop', 'Demolitionist’s Workshop', 'Demolitionist’s Workshop')),
            ('mat_explonuke', ('Demolitionist’s Workshop', 'Demolitionist’s Workshop', 'Demolitionist’s Workshop')),
            ('nuke', ('Demolitionist’s Workshop', 'Demolitionist’s Workshop', 'Demolitionist’s Workshop')),
            ('mat_mithrilbomb', ('Ancient Manipulator', 'Ancient Manipulator', 'Ancient Manipulator')),
            ('mat_bigmithrilbomb', ('Ancient Manipulator', 'Ancient Manipulator', 'Ancient Manipulator')),
            ('mat_bd', ('вівтар Cocok', 'алтарь Cocok', 'Cocok altar')),
        ]]),
    h(('Ракети', 'Ракеты', 'Missiles')),
    plain('mat_smallrocket', 'mat_sammissile', 'guidedrocket', 'rocket'),
    p(('<b>Cruise Missile</b> виробляє лінія збирання UPF. Є ще Advanced Cruise Missile та Antimatter Container — звичайного джерела не знайдено.',
       '<b>Cruise Missile</b> производит сборочная линия UPF. Есть ещё Advanced Cruise Missile и Antimatter Container — обычного источника не найдено.',
       'The <b>Cruise Missile</b> comes from the UPF assembly line. The Advanced Cruise Missile and Antimatter Container have no regular source.')),
    gallery('cruisemissile', 'advancedcruisemissile', 'mat_antimatter'),
])

page('armor', ('Броня та спорядження', 'Броня и снаряжение', 'Armour and equipment'), ('Голова, тулуб, берці', 'Голова, торс, берцы', 'Head, torso, boots'), [
    p(('Три слоти: голова, тулуб, ноги. Броня має запас міцності, що витрачається, і ремонтується в <a href="armory.html">Armory</a>.', 'Три слота: голова, торс, ноги. У брони есть запас прочности, она чинится в <a href="armory.html">Armory</a>.', 'Three slots: head, torso, boots. Armour has durability and is repaired at the <a href="armory.html">Armory</a>.')),
    h(('Броня', 'Броня', 'Armour')),
    table([ITEM, ('Міцність', 'Прочность', 'Durability'), WHAT], [
        [lambda l, b=b: '%s <b>%s</b>' % (pic(b), name_of(b)), d, N.get(b, ('', '', ''))] for b, d in [
            ('militaryhelmet', '85'), ('carbonhelmet', '190'), ('nvd', '85'), ('stahlhelm', '—'),
            ('bulletproofvest', '100'), ('carbonvest', '200'), ('keg', '10'), ('combatboots', '48'), ('carbonboots', '98'),
            ('scubagear', '10'), ('minershelmet', '10'), ('bucket', '10'), ('pumpkin', '5')]]),
    h(('Спорядження', 'Снаряжение', 'Equipment')),
    plain('backpack', 'parachutepack', 'jetpack', 'flippers', 'moneygenboots', 'rendeboots'),
    p(('Ще є Night Vision Device та Jump Shoes; крамниці для них не знайдено.', 'Есть ещё Night Vision Device и Jump Shoes; лавки для них не найдено.', 'Night Vision Device and Jump Shoes exist too; no shop sells them.')),
    h(('Капелюхи', 'Шляпы', 'Hats')),
    plain('cowboyhat', 'tophat', 'fedora', 'priesthat', 'beret', 'bearskin', 'jingasa', 'policemanhat', 'fez', 'xmashat', 'villaincap', 'crown'),
])

# ---- vehicles ----
VW = {'steamtank': 'construction', 'catapult': 'construction', 'ballista': 'construction'}


def vehicles(rows):
    out = []
    for b, where in rows:
        hp = (BLOBS.get(b) or {}).get('hp', '').rstrip('f')
        out.append([lambda l, b=b: '%s <b>%s</b>' % (pic(b), name_of(b) if name_of(b) not in ('Load', 'Trunk', 'Storage') and 'Compartment' not in name_of(b) else VNAMES.get(b, b)),
                    '%g' % (float(hp) * 2) if hp else '—', where, N.get(b, ('', '', ''))])
    return table([ITEM, ('Серця', 'Сердца', 'Hearts'), ('Де взяти', 'Где взять', 'Source'), WHAT], out)


VNAMES = {'steamtank': 'Steam Tank', 'chickentank': 'UPF Tank', 'armoredcar': 'Armored Car', 'car': 'Car', 'catapult': 'Catapult', 'ballista': 'Ballista',
          'mounted_bow': 'Mounted Bow', 'bomber': 'Bomber', 'armoredbomber': 'Armored Bomber', 'triplane': 'Spotter Airplane', 'jetfighter': 'Jet Fighter',
          'minicopter': 'Minicopter', 'helichopper': 'Helichopper', 'uav': 'UAV', 'jourcop': 'Journalist Copter', 'zepplin': 'Zeppelin', 'dinghy': 'Dinghy',
          'longboat': 'Longboat', 'warboat': 'War Boat', 'gunship': 'Gunship', 'submarine': 'Submarine', 'raft': 'Raft', 'chargedrill': 'Charge Drill',
          'tiger': 'Tiger', 'badgercar': 'Badger Car', 'hoverbike': 'Hoverbike', 'ridingbadger': 'Riding Badger', 'atcockst': 'AT-COCK-ST', 'mech': 'Mech'}
CY = 'Construction Yard'
MY = 'Metal Construction Yard'

page('vehicles', ('Техніка', 'Техника', 'Vehicles'), ('Наземна, повітряна, морська', 'Наземная, воздушная, морская', 'Land, air and sea'), [
    note(('Кожна техніка їздить і літає по-своєму; ремонт — гайковим ключем Wrench. Ціни — у <a href="construction.html">Construction Yard</a> та <a href="metalyard.html">Metal Construction Yard</a>.',
          'Ремонт — гаечным ключом Wrench. Цены — в <a href="construction.html">Construction Yard</a> и <a href="metalyard.html">Metal Construction Yard</a>.',
          'Repair with a Wrench. Prices are at the <a href="construction.html">Construction Yard</a> and <a href="metalyard.html">Metal Construction Yard</a>.')),
    h(('Наземна', 'Наземная', 'Land')),
    vehicles([('steamtank', CY), ('chickentank', ('радіо UPF', 'радио UPF', 'UPF radio')), ('armoredcar', ('магазин UPF', 'магазин UPF', 'UPF store')),
              ('car', ('Merchant, 1000', 'Merchant, 1000', 'Merchant, 1000')), ('chargedrill', CY + ' / ' + MY), ('hoverbike', 'Molecular Fabricator'),
              ('catapult', CY), ('ballista', CY), ('badgercar', ('вівтар Івана', 'алтарь Ивана', 'Ivan altar')),
              ('ridingbadger', 'Bandit Shack')]),
    h(('Повітряна', 'Воздушная', 'Air')),
    vehicles([('bomber', CY), ('armoredbomber', CY + ' / ' + MY), ('triplane', CY), ('minicopter', CY), ('jetfighter', MY), ('helichopper', MY),
              ('uav', MY), ('jourcop', MY), ('zepplin', MY), ('tiger', ('не знайдено', 'не найдено', 'not found'))]),
    h(('Морська', 'Морская', 'Sea')),
    vehicles([('dinghy', CY), ('longboat', CY), ('warboat', CY), ('gunship', MY), ('submarine', MY)]),
    gallery('raft', 'atcockst', 'masoncopter', 'masonboatbig'),
    p(('<b>Raft</b>, <b>AT-COCK-ST</b> і Мейсон-техніка не мають крамничного джерела. Знищена техніка лишає уламки.',
       '<b>Raft</b>, <b>AT-COCK-ST</b> и Мейсон-техника не продаются. Уничтоженная техника оставляет обломки.',
       '<b>Raft</b>, <b>AT-COCK-ST</b> and the Mason vehicles are not sold. Destroyed vehicles leave wrecks.')),
])

page('sentries', ('Гармати й турелі', 'Орудия и турели', 'Cannons and turrets'), ('Стаціонарна оборона', 'Стационарная оборона', 'Static defence'), [
    table([ITEM, ('Живлення', 'Питание', 'Feeds on'), ('Де взяти', 'Где взять', 'Source'), WHAT], [
        [lambda l, b=b, n=n: '%s <b>%s</b>' % (pic(b), n), lambda l, a=a: ('%s %s' % (pic(a), name_of(a)) if a else '—'), src, note_] for b, n, a, src, note_ in [
            ('gatlinggun', 'Machine Gun', 'mat_gatlingammo', CY, N['gatlinggun']),
            ('machinegun', 'UPF Machine Gun', 'mat_gatlingammo', ('радіо UPF', 'радио UPF', 'UPF radio'), N['gatlinggun']),
            ('mortar', 'Mortar', 'mat_tankshell', CY, N['mortar']),
            ('howitzer', 'Howitzer', 'mat_howitzershell', CY, N['howitzer']),
            ('rocketlauncher', 'Rocket Launcher', 'mat_smallrocket', CY, N['rocketlauncher']),
            ('sentry', 'Peacekeeper', 'mat_gatlingammo', ('магазин UPF', 'магазин UPF', 'UPF store'), N['sentry']),
            ('sam', 'SAM', 'mat_sammissile', ('магазин UPF / радіо', 'магазин UPF / радио', 'UPF store / radio'), N['sam']),
            ('lws', 'LWS', 'mat_battery', ('магазин UPF / радіо', 'магазин UPF / радио', 'UPF store / radio'), N['lws']),
            ('zapper', 'Zapper', 'mat_battery', ('магазин UPF', 'магазин UPF', 'UPF store'), N['zapper']),
            ('coilgun', 'Coilgun', 'mat_mithril', 'Molecular Fabricator', N['coilgun']),
            ('fieldgenerator', 'Force Field', 'mat_mithril', 'Molecular Fabricator', N['fieldgenerator']),
            ('incendiarymortar', 'Incendiary Mortar', None, ('лінія збирання UPF', 'сборочная линия UPF', 'UPF assembly line'), ('Запальний міномет', 'Зажигательный миномёт', 'Incendiary mortar')),
            ('railcannon', 'Rail Cannon', None, ('карти / події', 'карты / события', 'maps / events'), ('Важка рейкова гармата', 'Тяжёлая рельсовая пушка', 'Heavy rail cannon')),
            ('hatc', 'HATC', None, ('карти / події', 'карты / события', 'maps / events'), ('Важка зенітна гармата', 'Тяжёлая зенитка', 'Heavy anti-air gun')),
            ('autocannon', 'Autocannon', None, ('карти', 'карты', 'maps'), ('Автогармата', 'Автопушка', 'Autocannon')),
            ('chickencannon', 'Chicken Cannon', None, ('бази UPF', 'базы UPF', 'UPF bases'), ('Гармата курей', 'Пушка кур', 'UPF cannon')),
        ]]),
    note(('Електротурелі та захисні установки без батарей не працюють.', 'Электротурели без батарей не работают.', 'Electric defences do nothing without batteries.')),
    h(('Вежа сонячного променя', 'Башня солнечного луча', 'Solar beam tower')),
    gallery('beamtower', 'beamtowermirror', 'beamtowertargeter'),
    p(('Потребує креслення Energetics, заряджається батареями. Дзеркала — поряд; ціль задається пультом.', 'Требует чертёж Energetics, заряжается батареями. Цель задаётся пультом.', 'Needs the Energetics blueprint and batteries. Aim it with the targeting device.')),
    shop_table('BeamTower.as', N),
])

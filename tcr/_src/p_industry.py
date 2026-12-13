"""Resources, smelting, automation, labs, nuclear."""
from gen import *


def mats(*blobs):
    return lambda l: ', '.join('%s %s' % (pic(b), name_of(b)) for b in blobs)


def m(b):
    return lambda l: item(b)


def q(*pairs):
    """'qty mat' list."""
    return lambda l: '<br>'.join('<span style="white-space:nowrap">%s %s %s</span>' % (pic(b), n, name_of(b)) for b, n in pairs)


page('materials', ('Ресурси', 'Ресурсы', 'Resources'),
     ('Усі матеріали: звідки й навіщо', 'Все материалы: откуда и зачем', 'Every material: source and use'), [
    h(('Сирі', 'Сырьё', 'Raw')),
    table([('Ресурс', 'Ресурс', 'Resource'), ('Звідки', 'Откуда', 'Source'), ('Навіщо', 'Зачем', 'Use')], [
        [m('mat_wood'), ('дерева, колоди, торговці', 'деревья, брёвна, торговцы', 'trees, logs, merchants'), ('будівництво, вугілля', 'строительство, уголь', 'building, coal')],
        [m('mat_stone'), ('копання, бур, торговці', 'копание, бур, торговцы', 'mining, drills, merchants'), ('блоки, майстерні, сірка з дробарки', 'блоки, мастерские, переработка', 'blocks, workshops, crushing')],
        [m('mat_dirt'), ('копання', 'копание', 'digging'), ('ґрунт, цегла, дробарка', 'грунт, кирпич, дробилка', 'ground, bricks, crusher')],
        [m('mat_iron'), ('родовища, бур, шахта', 'месторождения, бур, шахта', 'ore veins, drills, coal mine'), ('зливки заліза', 'слитки железа', 'iron ingots')],
        [m('mat_copper'), ('родовища, шахта', 'месторождения, шахта', 'ore veins, coal mine'), ('мідь і дріт', 'медь и провод', 'copper and wire')],
        [m('mat_gold'), ('копання золота', 'копание золота', 'gold veins'), ('зливки золота (гроші)', 'слитки золота (деньги)', 'gold ingots (money)')],
        [m('mat_coal'), ('з дерева в кузні, шахта (купівля)', 'из дерева в кузне, шахта (покупка)', 'from wood in a forge, bought at the coal mine'), ('сталь, печі', 'сталь, печи', 'steel, furnaces')],
        [m('mat_sulphur'), ('дробарка, бур, шахта (купівля), лабораторія', 'дробилка, бур, шахта (покупка), лаборатория', 'crusher, drill, coal mine, labs'), ('набої та вибухівка', 'патроны и взрывчатка', 'ammo and explosives')],
        [m('mat_mithril'), ('мітрилові жили, реактор, бур на Gyromat', 'мифриловые жилы, реактор', 'mithril veins, reactor'), ('високі технології, радіоактивний', 'высокие технологии, радиоактивен', 'high tech; radioactive')],
        [m('mat_titanium'), ('видобуток на картах, ракети', 'добыча на картах, ракеты', 'map veins, rockets'), ('титанові зливки', 'титановые слитки', 'titanium ingots')],
        [m('mat_oil'), ('помпа на родовищі, бурова, торговці', 'помпа на месторождении, буровая, торговцы', 'pumpjack, oil rig, merchants'), ('паливо, вогнемет', 'топливо, огнемёт', 'fuel, flamethrower')],
        [m('mat_methane'), ('збирач метану, лабораторія', 'сборщик метана, лаборатория', 'methane collector, labs'), ('реагент і боєприпаси', 'реагент и боеприпасы', 'reagent and ammo')],
        [m('mat_meat'), ('тварини, м’ясорубка (Grinder)', 'животные, Grinder', 'animals, the grinder'), ('консерви, лабораторія', 'консервы, лаборатория', 'food, labs')],
    ]),
    h(('Перероблені', 'Переработанные', 'Processed')),
    table([('Ресурс', 'Ресурс', 'Resource'), ('Звідки', 'Откуда', 'Source')], [
        [m('mat_ironingot'), lambda l: link('smelting', ('кузня або піч', 'кузня или печь', 'forge or furnace'))(l)],
        [m('mat_copperingot'), lambda l: link('smelting', ('кузня або піч', 'кузня или печь', 'forge or furnace'))(l)],
        [m('mat_goldingot'), ('кузня, піч, торговці', 'кузня, печь, торговцы', 'forge, furnace, merchants')],
        [m('mat_steelingot'), ('залізні зливки + вугілля', 'железные слитки + уголь', 'iron ingots + coal')],
        [m('mat_titaniumingot'), ('піч із титану', 'печь из титана', 'furnace from titanium')],
        [m('mat_mithrilingot'), ('відьма (за монети), алхімія, стародавні машини', 'ведьма (за монеты), древние машины', 'the witch, ancient machines')],
        [m('mat_copperwire'), ('Mechanist’s Workshop: 10 мідних зливків → 20', 'Mechanist’s Workshop: 10 медных слитков → 20', 'Mechanist’s Workshop: 10 copper ingots → 20')],
        [m('mat_concrete'), ('дробарка з каменю', 'дробилка из камня', 'crusher, from stone')],
        [m('mat_plasteel'), ('стародавні машини, лут космічних ракет', 'древние машины, лут ракет', 'ancient machines, rocket loot')],
        [m('mat_carbon'), ('лабораторія з нафти й вугілля', 'лаборатория из нефти и угля', 'labs, from oil and coal')],
        [m('mat_fuel'), ('лабораторія з нафти', 'лаборатория из нефти', 'labs, from oil')],
        [m('mat_acid'), ('лабораторія', 'лаборатория', 'labs')],
        [m('mat_mithrilenriched'), ('мітриловий реактор, лабораторія', 'мифриловый реактор, лаборатория', 'mithril reactor, labs')],
        [m('mat_explodium'), ('лабораторія з High Grade Mystery Meat', 'лаборатория из High Grade Mystery Meat', 'labs, from High Grade Mystery Meat')],
        [m('mat_matter'), ('розбирання речей у Molecular Fabricator', 'разборка вещей в Molecular Fabricator', 'deconstruction in the Molecular Fabricator')],
        [m('mat_battery'), ('лінія збирання UPF, магазин UPF', 'сборочная линия UPF, магазин UPF', 'UPF assembly line, UPF store')],
    ]),
])

page('mining', ('Видобуток', 'Добыча', 'Extraction'),
     ('Бури, шахта, нафта, газ, ліс', 'Буры, шахта, нефть, газ, лес', 'Drills, mine, oil, gas, wood'), [
    gallery('drill', 'powerdrill', 'drillrig', 'chargedrill', 'treecapitator'),
    table([('Засіб', 'Средство', 'Tool'), ('Що дає', 'Что даёт', 'What it gives')], [
        [m('drill'), ('ручний бур: копає швидше кирки; крафт 6 залізних зливків', 'ручной бур: копает быстрее кирки; крафт 6 железных слитков', 'hand drill, faster than a pickaxe; 6 iron ingots')],
        [m('powerdrill'), ('великий бур із мітриловою головкою', 'большой бур с мифриловой головкой', 'huge mithril drill')],
        [m('drillrig'), ('автоматична бурова «кріт»', 'автоматическая буровая «крот»', 'automatic driller mole')],
        [m('chargedrill'), ('керована машина для тунелів', 'управляемая машина для туннелей', 'drivable tunnelling machine')],
        [m('treecapitator'), ('сам рубає дерева', 'сам рубит деревья', 'fells trees by itself')],
        [m('mat_dynamite'), ('вибух дає ресурси з породи', 'взрыв даёт ресурсы из породы', 'blasts yield resources')],
        [m('coalmine'), ('нейтральна шахта: захопіть і купуйте/продавайте сировину; підкидає матеріали', 'нейтральная шахта: захватите и покупайте/продавайте сырьё', 'capturable mine: buy and sell raw materials')],
        [m('pumpjack'), ('ставиться на Oil Deposit (100 каменю + 350 дерева), качає нафту', 'ставится на Oil Deposit (100 камня + 350 дерева), качает нефть', 'built on an oil deposit (100 stone + 350 wood)')],
        [m('oilrig'), ('захоплювана морська вишка', 'захватываемая вышка', 'capturable oil rig')],
        [m('methanecollector'), ('ставиться на родовище метану (8 заліза + 100 монет)', 'ставится на месторождение метана (8 железа + 100 монет)', 'built on a methane deposit (8 iron + 100 coins)')],
    ]),
    h(('Космічний видобуток', 'Космическая добыча', 'Space mining')),
    p(('Малий майданчик запускає <b>asteroid harvester</b>, великий — ракету на астероїд, місяць чи планету (паливний бак відкриває далекі; модулі збільшують здобич і змінюють шанс ворогів). Ракета повертається через певний час ящиком із лутом.',
       'Малая площадка запускает <b>asteroid harvester</b>, большая — ракету на астероид, луну или планету (топливный бак открывает дальние; модули увеличивают добычу и меняют шанс врагов). Ракета возвращается спустя время ящиком с лутом.',
       'The small pad launches an <b>asteroid harvester</b>, the big one a rocket to an asteroid, moon or planet (a fuel tank unlocks farther ones; modules change loot and enemy odds). After a while a loot crate comes back.')),
    table([('Модуль', 'Модуль', 'Module'), COST], [
        ['Fuel tank', lambda l: cost([['blob', 'mat_fuel', '500']], l)],
        ['More drillers', lambda l: cost([['blob', 'powerdrill', '6']], l)],
        ['Attractor', lambda l: cost([['blob', 'codebreaker', '1']], l)],
        ['Anti-alien defence', lambda l: cost([['blob', 'truerevolver', '2']], l)],
    ]),
])

page('smelting', ('Плавка та заводи', 'Плавка и заводы', 'Smelting and factories'),
     ('Кузня, печі, дробарка, м’ясорубка', 'Кузня, печи, дробилка, мясорубка', 'Forge, furnaces, crusher, grinder'), [
    h('Forge'),
    p(('Ручний крафт у кузні (150 каменю + 70 дерева):', 'Ручной крафт в кузне (150 камня + 70 дерева):', 'Manual crafting at the forge (150 stone + 70 wood):')),
    table([ITEM, COST], [[m('mat_ironingot'), q(('mat_iron', 10))], [m('mat_copperingot'), q(('mat_copper', 10))], [m('mat_goldingot'), q(('mat_gold', 25))],
                         [m('mat_steelingot'), q(('mat_ironingot', 4), ('mat_coal', 1))], [m('mat_coal'), q(('mat_wood', 40))]]),
    h(('Автоматичні печі', 'Автоматические печи', 'Automatic furnaces')),
    p(('<b>Auto-forge</b> плавить без зайвих кліків (сталь: 4 залізних зливки + 4 вугілля). <b>Electric Furnace</b> та <b>Induction Furnace</b> вигідніші:',
       '<b>Auto-forge</b> плавит без лишних кликов (сталь: 4 железных слитка + 4 угля). <b>Electric Furnace</b> и <b>Induction Furnace</b> выгоднее:',
       '<b>Auto-forge</b> smelts on its own (steel: 4 iron ingots + 4 coal). The <b>Electric</b> and <b>Induction Furnace</b> are more efficient:')),
    table([('Виходить', 'Выход', 'Output'), 'Electric Furnace', 'Induction Furnace'], [
        [m('mat_coal'), q(('mat_wood', 30)), q(('mat_wood', 30))],
        [m('mat_copperingot'), q(('mat_copper', 10)), q(('mat_copper', 10), ('mat_coal', 1))],
        [m('mat_ironingot'), q(('mat_iron', 10)), q(('mat_iron', 10), ('mat_coal', 1))],
        [m('mat_goldingot'), q(('mat_gold', 30)), q(('mat_gold', 25), ('mat_coal', 1))],
        [m('mat_titaniumingot'), q(('mat_titanium', 20), ('mat_coal', 3)), q(('mat_titanium', 20), ('mat_coal', 2))],
        [m('mat_steelingot'), q(('mat_ironingot', 6), ('mat_coal', 3)), q(('mat_ironingot', 6), ('mat_coal', 2))],
    ]),
    note(('Induction Furnace робить кілька штук за раз (золота — втричі), але працює повільніше за такт.', 'Induction Furnace делает по несколько штук за раз (золота — втрое), но такт длиннее.', 'The induction furnace makes several at once (triple for gold) but has a slower tick.')),
    h('Crusher / Grinder'),
    ul(('<b>Crusher</b> перетворює камінь і ґрунт на бетон і сірку.', '<b>Crusher</b> превращает камень и грунт в бетон и серу.', '<b>Crusher</b> turns stone and dirt into concrete and sulphur.'),
       ('<b>Grinder</b> меле все, що в нього потрапить: з блоків і сировини — пил з рудами, сіркою й мітрилом, з тіл — м’ясо. <b>Живих теж.</b>', '<b>Grinder</b> мелет всё, что попадёт: из блоков и сырья — крошку с рудами, серой и мифрилом, из тел — мясо. <b>Живых тоже.</b>', '<b>Grinder</b> shreds whatever falls in: rock into ores, sulphur and mithril, bodies into meat. <b>Living ones too.</b>')),
    warn(('Gyromat, вставлений у машину, прискорює її.', 'Gyromat, вставленный в машину, ускоряет её.', 'A Gyromat inserted into a machine speeds it up.')),
    h(('Лінія збирання UPF', 'Сборочная линия UPF', 'UPF assembly line')),
    p(('Потребує креслення <b>Advanced Automation</b>. Сама складає:', 'Требует чертёж <b>Advanced Automation</b>. Сама собирает:', 'Needs the <b>Advanced Automation</b> blueprint. It assembles:')),
    table([('Виходить', 'Выход', 'Output'), ('Штук', 'Штук', 'Count'), COST], [
        [m(b), str(n), q(*c)] for b, n, c in [
            ('fuger', 2, [('mat_ironingot', 8)]), ('beagle', 1, [('mat_steelingot', 6)]), ('uzi', 1, [('mat_steelingot', 6), ('mat_ironingot', 12)]),
            ('assaultrifle', 1, [('mat_steelingot', 32), ('mat_ironingot', 24)]), ('sniper', 1, [('mat_steelingot', 32), ('mat_ironingot', 32)]),
            ('silencedrifle', 1, [('mat_steelingot', 24), ('mat_ironingot', 24)]), ('sar', 1, [('mat_steelingot', 24), ('mat_ironingot', 12)]),
            ('msgl', 1, [('mat_steelingot', 64), ('mat_ironingot', 24)]), ('mat_sammissile', 3, [('mat_ironingot', 4), ('mat_methane', 25)]),
            ('incendiarymortar', 1, [('mat_steelingot', 72)]), ('cruisemissile', 1, [('mat_ironingot', 16), ('mat_methane', 50), ('mat_sulphur', 50)]),
            ('mat_battery', 100, [('mat_ironingot', 10), ('mat_copperingot', 10), ('mat_mithril', 50), ('mat_sulphur', 150)])]]),
])

page('automation', ('Логістика й склади', 'Логистика и склады', 'Logistics and storage'),
     ('Конвеєри, фільтри, телепорти, сейфи', 'Конвейеры, фильтры, телепорты, сейфы', 'Conveyors, filters, storage, safes'), [
    h(('Логістика', 'Логистика', 'Logistics')),
    table([ITEM, WHAT], [[m(b), (u, r, e)] for b, u, r, e in [
        ('conveyorold', 'Возить предмети по стрічці', 'Возит предметы по ленте', 'Carries items along a belt'),
        ('launcherold', 'Підкидає предмети', 'Подбрасывает предметы', 'Launches items'),
        ('filterold', 'Пропускає вибрані предмети', 'Пропускает выбранные предметы', 'Passes chosen items'),
        ('separatorold', 'Відсіює вибрані предмети', 'Отсеивает выбранные предметы', 'Sorts out chosen items'),
        ('inserter', 'Перекладає між спорудами', 'Перекладывает между постройками', 'Moves items between structures'),
        ('rextractor', 'Витягує зі складів', 'Достаёт из складов', 'Pulls items out of storage'),
        ('rhoppacker', 'Пакує предмети в споруду', 'Складывает предметы в постройку', 'Feeds items into a structure'),
        ('stackseparator', 'Ділить стаки', 'Делит стаки', 'Splits stacks'),
        ('fetcher', 'Приносить задані предмети', 'Приносит заданные предметы', 'Fetches set items'),
        ('invcleaner', 'Чистить інвентар споруд', 'Чистит инвентарь построек', 'Cleans inventories'),
        ('itemtrasher', 'Знищує предмети', 'Уничтожает предметы', 'Destroys items'),
        ('teleporter', 'Пара телепортів на мітрилі', 'Пара телепортов на мифриле', 'Teleporter pair on mithril'),
    ]]),
    h(('Склади', 'Склады', 'Storage')),
    table([ITEM, WHAT], [[m(b), (u, r, e)] for b, u, r, e in [
        ('woodchest', 'Дерев’яна скриня', 'Деревянный сундук', 'Wooden chest'),
        ('storage', 'Великий командний склад', 'Большой командный склад', 'Big team storage'),
        ('smartstorage', 'Склад з обліком матеріалів', 'Склад с учётом материалов', 'Smart material storage'),
        ('rcompactor', 'Стискає один матеріал у великій кількості', 'Уплотняет один материал в большом количестве', 'Holds a huge amount of one material'),
        ('stonepile', 'Силос каменю', 'Силос камня', 'Stone silo'),
        ('oiltank', 'Бак нафти', 'Бак нефти', 'Oil tank'),
        ('gastank', 'Бак газів', 'Бак газов', 'Gas tank'),
        ('cargocontainer', 'Рухомий контейнер', 'Перевозимый контейнер', 'Movable container'),
        ('ironlocker', 'Особиста шафка', 'Личный шкафчик', 'Personal locker'),
        ('safe', 'Особистий сейф', 'Личный сейф', 'Personal safe'),
    ]]),
    note(('Споруди в меню будівельника з приміткою «лише адмін» (стрічки-лаунчери, сепаратори, баки, компактор, реактори тощо) ставить інженер.',
          'Постройки, закрытые в меню строителя (лаунчеры, сепараторы, баки, компактор, реакторы и т. п.), ставит инженер.',
          'Structures locked in the builder menu (launchers, separators, tanks, compactor, reactors) are placed by the engineer.')),
])

page('nuclear', ('Мітрил і ядерка', 'Мифрил и ядерка', 'Mithril and nuclear'),
     ('Радіація, реактори, боєголовки', 'Радиация, реакторы, боеголовки', 'Radiation, reactors, warheads'), [
    gallery('mat_mithril', 'mat_mithrilenriched', 'mat_mithrilingot', 'mithrilreactor', 'nuclearreactor'),
    warn(('Мітрил радіоактивний і отруює того, хто його носить. Захист: <b>Mithril-B-Gone</b> (частково), костюм Hazmat, екзокостюми.',
          'Мифрил радиоактивен и травит того, кто его носит. Защита: <b>Mithril-B-Gone</b> (частично), костюм Hazmat, экзокостюмы.',
          'Mithril is radioactive and poisons its carrier. Protection: <b>Mithril-B-Gone</b> (partial), the Hazmat suit, powered suits.')),
    h('Mithril Reactor'),
    p(('Опромінює матеріали: множить мітрил і дає збагачений мітрил (20 сталі, 100 мітрилу, 5 мітрилових зливків).', 'Облучает материалы: приумножает мифрил и даёт обогащённый (20 стали, 100 мифрила, 5 мифриловых слитков).', 'Irradiates materials: multiplies mithril and yields enriched mithril (20 steel, 100 mithril, 5 mithril ingots).')),
    h('Nuclear Reactor'),
    ul(('Паливо — збагачений мітрил; реактор синтезує різні матеріали.', 'Топливо — обогащённый мифрил; реактор синтезирует разные материалы.', 'Fuelled by enriched mithril, it synthesises various materials.'),
       ('Має консоль із паролем; забутий пароль скидає <b>Codebreaker</b> за 15 с.', 'Имеет консоль с паролем; забытый пароль сбрасывает <b>Codebreaker</b> за 15 с.', 'Has a password console; a <b>Codebreaker</b> resets it in 15 s.'),
       ('<b>Catalyzer</b> піднімає опромінення, <b>Refrigerant</b> знижує й стабілізує.', '<b>Catalyzer</b> повышает облучение, <b>Refrigerant</b> снижает и стабилизирует.', '<b>Catalyzer</b> raises irradiation, <b>Refrigerant</b> lowers and stabilises it.'),
       ('Перегрів — вибух величезної сили.', 'Перегрев — взрыв огромной силы.', 'Overheating causes an enormous explosion.')),
    shop_table('NuclearReactor.as', __import__('notes').N),
    h(('Боєголовки', 'Боеголовки', 'Warheads')),
    p(('Де брати й чим пускати — на сторінці <a href="bombs.html">бомб і ракет</a>. Ядерні вибухи лишають радіоактивні опади (Mithril Gas).', 'Где брать и чем запускать — на странице <a href="bombs.html">бомб и ракет</a>. Ядерные взрывы оставляют радиоактивные осадки (Mithril Gas).', 'Sources and launchers are on the <a href="bombs.html">bombs</a> page. Nuclear blasts leave fallout (Mithril Gas).')),
])

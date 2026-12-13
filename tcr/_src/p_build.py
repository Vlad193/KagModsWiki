"""Building menus and every shop."""
import html, os, re
from gen import *
from notes import N

# ---- the engineer's build menu, read from the extracted list ----
MENU = json.load(open(os.path.join(HERE, 'blocks.json'), encoding='utf-8'))


def menu_rows(keys):
    by = {k: (label, reqs) for k, label, reqs in MENU}
    rows = []
    for k, note_ in keys:
        label, reqs = by[k]

        def name(l, k=k, label=label):
            return '%s <b>%s</b>' % (pic(k), html.escape(label))

        def price(l, reqs=reqs):
            return cost([r for r in reqs if r[1] != 'adminbuilder'], l) or t(('безкоштовно', 'бесплатно', 'free'), l)

        rows.append([name, price, note_])
    return table([ITEM, COST, WHAT], rows)


def keys(*ks):
    out = []
    for k in ks:
        out.append((k, N.get(k, BUILD_NOTES.get(k, ('', '', '')))))
    return menu_rows(out)


BUILD_NOTES = {k: tuple(v.split('|')) for k, v in (line.split('=', 1) for line in """
quarters=Напої та їжа, ліжко|Напитки и еда, кровать|Drinks and food, a bed
buildershop=Меблі, декор, інструменти|Мебель, декор, инструменты|Furniture, decor, tools
tinkertable=Бури, інструменти, пристрої|Буры, инструменты, устройства|Drills, tools, devices
armory=Броня й арбалет|Броня и арбалет|Armour and crossbow
gunsmith=Базова вогнепальна зброя|Базовый огнестрел|Basic firearms
advancedweaponshop=Сильна зброя за ресурси|Сильное оружие за ресурсы|Stronger guns for resources
upfweaponshop=Покращення зброї UPF (треба креслення)|Улучшения оружия UPF (нужен чертёж)|UPF gun upgrades (blueprint)
bombshop=Бомби, гранати, ракети|Бомбы, гранаты, ракеты|Bombs, grenades, rockets
construction_yard=Техніка й гармати|Техника и орудия|Vehicles and cannons
construction_yard_metal=Важка металева техніка|Тяжёлая металлическая техника|Heavy metal vehicles
storage=Командний склад|Командный склад|Team storage
library=Креслення|Чертежи|Blueprints
classchange=Зміна класу|Смена класса|Class change
camp=База фракції|База фракции|Faction base
forge=Плавка зливків|Плавка слитков|Smelting
nursery=Насіння й продаж урожаю|Семена и продажа урожая|Seeds and crop sales
hatshop=Головні убори|Головные уборы|Hats
discshop=Платівки|Пластинки|Records
gunsell=Виставити зброю на продаж|Выставить оружие на продажу|Put guns up for sale
tavern=Відродження нейтралів, напої|Возрождение нейтралов, напитки|Neutral respawn, drinks
altar=Вівтар для богів|Алтарь для богов|Altar for the gods
fireplace=Багаття|Костёр|Campfire
siren=Сирена тривоги|Сирена тревоги|Air raid siren
securitystation=Пропускна система з картками|Пропускная система с картами|Security cards
metaldetector=Виявляє небезпечне|Обнаруживает опасное|Detects danger
barbedwire=Колючий дріт|Колючая проволока|Barbed wire
shifter=Перемикач на дроті|Переключатель на проводе|Wired shifter
glider=Планер|Планёр|Glider
woodengate=Великі ворота|Большие ворота|Big gate
1x5blastdoor=Броньовані ворота|Бронированные ворота|Blast door
patreonshop=Меблі, корони, статуї|Мебель, короны, статуи|Gift shop
beamtower=Сонячний промінь смерті (батареї)|Солнечный луч смерти (батареи)|Solar death ray (batteries)
launchpadmini=Запуск харвестера астероїдів|Запуск харвестера астероидов|Asteroid harvester pad
launchpad=Ракета по інопланетні технології|Ракета за инопланетными технологиями|Rocket for alien tech
smallsign=Табличка|Табличка|Sign
textsign=Табличка з текстом|Табличка с текстом|Text sign
banner=Прапор клану|Знамя клана|Clan banner
teamlamp=Командна лампа|Командная лампа|Team lamp
industriallamp=Яскрава лампа|Яркая лампа|Bright lamp
teamlampmk2=Потужна командна лампа|Мощная командная лампа|Stronger team lamp
industriallampmk2=Потужна лампа|Мощная лампа|Stronger lamp
ceilinglamp=Стельова лампа|Потолочная лампа|Ceiling lamp
lamppost=Ліхтарний стовп|Фонарный столб|Lamp post
assembler=Складальна машина|Сборочная машина|Assembler
chickenassembler=Виробництво зброї UPF|Производство оружия UPF|UPF gun production
autoforge=Автоплавка|Автоплавка|Auto smelting
electricfurnace=Електропіч|Электропечь|Electric furnace
inductionfurnace=Індукційна піч|Индукционная печь|Induction furnace
crusher=Бетон і сірка з каменю|Бетон и сера из камня|Concrete and sulphur
grinder=Подрібнювач|Измельчитель|Shredder
druglab=Ручна хімія|Ручная химия|Manual chemistry
chemlab=Автоматична хімія|Автоматическая химия|Automatic chemistry
liquificator=Препарати в гази|Препараты в газы|Drugs into gases
lgenerator=Генератор на рідкому паливі|Генератор на жидком топливе|Liquid fuel generator
mithrilreactor=Збагачення мітрилу|Обогащение мифрила|Mithril enrichment
nuclearreactor=Ядерний синтез|Ядерный синтез|Nuclear synthesis
drillrig=Автобур|Автобур|Auto drill
treecapitator=Авторубка дерев|Авторубка деревьев|Auto lumber
""".strip().split('\n'))}

GLASS = ('для краси й світла', 'для красоты и света', 'looks and light')


def block(k, ua, ru, en):
    BUILD_NOTES[k] = (ua, ru, en)


for k in ('stone_block', 'back_stone_block', 'wood_block', 'back_wood_block'):
    block(k, 'базовий блок', 'базовый блок', 'basic block')
block('glass_block', *GLASS)
block('bglass_block', *GLASS)
block('concrete_block', 'міцніший за камінь', 'крепче камня', 'tougher than stone')
block('bconcrete_block', 'задня стіна', 'задняя стена', 'background wall')
block('iron_block', 'металеві стіни', 'металлические стены', 'metal walls')
block('biron_block', 'задня стіна', 'задняя стена', 'background wall')
block('reinforcedconcrete_block', 'дуже міцний', 'очень крепкий', 'very strong')
block('plasteel_block', 'найсучасніший матеріал', 'самый современный материал', 'the most advanced material')
block('bplasteel_block', 'задня стіна', 'задняя стена', 'background wall')
for k in ('stone_door', 'wooden_door', 'iron_door', 'plasteel_door'):
    block(k, 'командні двері', 'командная дверь', 'team door')
for k in ('ladder', 'ironladder'):
    block(k, 'драбина', 'лестница', 'ladder')
for k in ('wooden_platform', 'iron_platform'):
    block(k, 'платформа', 'платформа', 'platform')
block('spikes', 'шипи', 'шипы', 'spikes')
for k in ('trap_block', 'iron_trap_block'):
    block(k, 'пропускає своїх', 'пропускает своих', 'lets teammates through')
for k in ('wood_triangle', 'stone_triangle', 'concrete_triangle', 'iron_triangle'):
    block(k, 'скіс', 'скос', 'slope')

page('blocks', ('Блоки', 'Блоки', 'Blocks'),
     ('Стіни, двері, платформи, пастки', 'Стены, двери, платформы, ловушки', 'Walls, doors, platforms, traps'), [
    keys('wood_block', 'back_wood_block', 'stone_block', 'back_stone_block', 'glass_block', 'bglass_block', 'concrete_block', 'bconcrete_block',
         'iron_block', 'biron_block', 'reinforcedconcrete_block', 'plasteel_block', 'bplasteel_block',
         'wood_triangle', 'stone_triangle', 'concrete_triangle', 'iron_triangle'),
    h(('Двері, драбини, пастки', 'Двери, лестницы, ловушки', 'Doors, ladders, traps')),
    keys('wooden_door', 'stone_door', 'iron_door', 'plasteel_door', 'ladder', 'ironladder', 'wooden_platform', 'iron_platform', 'trap_block', 'iron_trap_block', 'spikes'),
    p(('Є ще декоративні блоки зі зливків, кудзу, мохова кладка, цегла та ґрунт.', 'Есть ещё декоративные блоки из слитков, кудзу, мшистая кладка, кирпич и грунт.', 'There are also decorative ingot blocks, kudzu, mossy stone, bricks and ground.')),
])

page('building', ('Споруди', 'Постройки', 'Structures'),
     ('Повне меню будівництва інженера з цінами', 'Полное меню строительства инженера с ценами', 'The engineer build menu with prices'), [
    note(('Будівельник бачить майже те саме; частина заводів у нього заблокована — їх ставить інженер. Техніку, бурі та ракети див. на відповідних сторінках.',
          'Строитель видит почти то же; часть заводов у него закрыта — их ставит инженер.',
          'The builder menu is nearly the same; some factories are locked there and the engineer places them.')),
    h(('Майстерні', 'Мастерские', 'Workshops')),
    keys('camp', 'quarters', 'buildershop', 'tinkertable', 'armory', 'gunsmith', 'bombshop', 'construction_yard', 'forge', 'storage', 'nursery', 'discshop', 'tavern'),
    h(('Заводи', 'Заводы', 'Industry')),
    keys('assembler', 'autoforge', 'electricfurnace', 'grinder', 'druglab', 'chemlab', 'chickenassembler', 'drillrig', 'treecapitator', 'mithrilreactor', 'nuclearreactor'),
    h(('Захист, світло, різне', 'Защита, свет, разное', 'Defence, light, misc')),
    keys('1x5blastdoor', 'woodengate', 'barbedwire', 'siren', 'metaldetector', 'teamlamp', 'industriallamp', 'ceilinglamp', 'lamppost', 'fireplace',
         'altar', 'banner', 'smallsign', 'textsign', 'shifter'),
])


def shop(pid, title, blurb, script, blob, intro, skip=(), extra=()):
    blocks = []
    if blob and has('b_%s.png' % blob):
        blocks.append(figures(('b_%s.png' % blob, name_of(blob) if blob in BLOBS else blob)))
    blocks.append(p(intro))
    blocks.append(shop_table(script, N, skip))
    page(pid, title, blurb, blocks + list(extra))


shop('gunsmith', "Gunsmith's Workshop", ('Базова зброя й набої', 'Базовое оружие и патроны', 'Basic guns and ammo'), 'Gunsmith.as', 'gunsmith',
     ('Крім крамниці, майстерня сама потроху виробляє набої в свій інвентар.', 'Кроме лавки, мастерская сама понемногу делает патроны в свой инвентарь.', 'The workshop also slowly produces ammo into its inventory.'))
shop('advancedws', 'Advanced Weapon Shop', ('Сильна зброя за ресурси', 'Сильное оружие за ресурсы', 'Stronger guns for resources'), 'AdvancedWS.as', 'advancedweaponshop',
     ('Ціна: 350 каменю, 200 дерева, 16 залізних і 6 мідних зливків. Ставиться з меню адмін-будівельника; на картах може стояти готовою.',
      'Цена: 350 камня, 200 дерева, 16 железных и 6 медных слитков. Есть в меню админ-строителя; на картах может стоять готовой.',
      'Costs 350 stone, 200 wood, 16 iron and 6 copper ingots. Listed in the admin builder menu; maps may place it.'))
shop('upfshop', 'UPF Weapon Shop', ('Покращення зброї курей', 'Улучшения оружия кур', 'Upgrades of chicken guns'), 'UPFWeaponShop.as', 'upfweaponshop',
     ('Потребує креслення Weapons (див. <a href="library.html">бібліотеку</a>). Більшість позицій вимагають стару зброю як деталь.',
      'Требует чертёж Weapons (см. <a href="library.html">библиотеку</a>). Большинство позиций требуют старое оружие как деталь.',
      'Needs the Weapons blueprint (see the <a href="library.html">library</a>). Most entries consume older guns as parts.'))
shop('armory', 'Armory', ('Броня, шоломи, берці, арбалет', 'Броня, шлемы, берцы, арбалет', 'Armour, helmets, boots, crossbow'), 'Armory.as', 'armory',
     ('Броня зношується; ремонтуйте тут же.', 'Броня изнашивается; чините здесь же.', 'Armour wears out; repair it here.'))
shop('tinkertable', "Mechanist's Workshop", ('Інструменти та пристрої', 'Инструменты и устройства', 'Tools and devices'), 'TinkerTable.as', 'tinkertable',
     ('Все, що з шестерень.', 'Всё, что из шестерёнок.', 'Everything with gears in it.'))
shop('bombshop', "Demolitionist's Workshop", ('Бомби, гранати, міни, ракети', 'Бомбы, гранаты, мины, ракеты', 'Bombs, grenades, mines, rockets'), 'BombShop.as', 'bombshop',
     ('Деталі — на сторінках <a href="explosives.html">вибухівки</a> та <a href="bombs.html">бомб</a>.', 'Подробности — на страницах <a href="explosives.html">взрывчатки</a> и <a href="bombs.html">бомб</a>.', 'Details on the <a href="explosives.html">explosives</a> and <a href="bombs.html">bombs</a> pages.'))
shop('buildershop', 'Builder Workshop', ('Меблі, декор, дрібниці', 'Мебель, декор, мелочи', 'Furniture, decor, odds and ends'), 'BuilderShop.as', 'buildershop',
     ('Стоїть 100 дерева.', 'Стоит 100 дерева.', 'Costs 100 wood.'))
shop('construction', 'Construction Yard', ('Дерев’яна техніка, човни, гармати', 'Деревянная техника, лодки, орудия', 'Wooden vehicles, boats, cannons'), 'ConstructionYard.as', 'construction_yard',
     ('Описи техніки — на сторінці <a href="vehicles.html">техніки</a>.', 'Описания техники — на странице <a href="vehicles.html">техники</a>.', 'See the <a href="vehicles.html">vehicles</a> page.'))
shop('metalyard', 'Metal Construction Yard', ('Важка техніка з металу', 'Тяжёлая техника из металла', 'Heavy metal vehicles'), 'ConstructionYardMetal.as', 'construction_yard',
     ('Ціна споруди: 8 залізних і 8 сталевих зливків (меню адмін-будівельника; на картах може стояти готовою).', 'Цена: 8 железных и 8 стальных слитков (меню админ-строителя; на картах может стоять готовой).', 'Costs 8 iron and 8 steel ingots (admin builder menu; maps may place it).'))
shop('hatshop', 'Hat Shop', ('Капелюхи', 'Шляпы', 'Hats'), 'HatShop.as', 'hatshop', ('150 каменю + 150 дерева.', '150 камня + 150 дерева.', '150 stone + 150 wood.'))
shop('library', 'Library', ('Креслення та їх продаж', 'Чертежи и их продажа', 'Blueprints, bought and sold'), 'Library.as', 'library',
     ('Креслення потрібні для крамниці UPF, лінії збирання, хімічної машини та вежі променя. Бібліотека є в меню адмін-будівельника; на картах може стояти готовою.',
      'Чертежи нужны для оружейной UPF, сборочной линии, химической машины и башни луча. Библиотека есть в меню админ-строителя; на картах может стоять готовой.',
      'Blueprints unlock the UPF shop, the assembly line, the chemical machine and the beam tower. The library is in the admin builder menu; maps may place it.'))
shop('wardrobe', 'Wardrobe', ('Зміна класу', 'Смена класса', 'Changing class'), 'ClassChange.as', 'classchange',
     ('Предмет класу купується тут, а потім «одягається». Перетворення на курей — лише для нейтралів і потребує тіла відповідної курки.',
      'Предмет класса покупается здесь, а потом «надевается». Превращения в кур — только для нейтралов и требуют тело соответствующей курицы.',
      'Buy the class item here, then use it. Chicken transformations are for neutrals and need the matching chicken’s body.'))
shop('nursery', 'Nursery', ('Насіння та продаж урожаю', 'Семена и продажа урожая', 'Seeds and selling crops'), 'Nursery.as', 'nursery',
     ('Насіння садять у ґрунт.', 'Семена сажают в грунт.', 'Plant seeds in soil.'))
page('tavern', 'Quarters & Tavern', ('Їжа, напої, лікування', 'Еда, напитки, лечение', 'Food, drinks, healing'), [
    figures(('b_quarters.png', 'Quarters'), ('b_tavern.png', 'Tavern')),
    h('Quarters'), shop_table('Quarters.as', N),
    h('Tavern'), shop_table('Tavern.as', N),
    p(('Ціни в Quarters беруться з налаштувань режиму (типово 5, 10 і 20 монет).', 'Цены в Quarters берутся из настроек режима (обычно 5, 10 и 20 монет).', 'Quarters prices come from the mode settings (typically 5, 10 and 20 coins).')),
])
shop('giftshop', 'Gift Shop', ('Дорогі прикраси', 'Дорогие украшения', 'Expensive decorations'), 'PatreonShop.as', 'patreonshop',
     ('Коштує 75 каменю, 200 дерева та 200 зливків золота.', 'Стоит 75 камня, 200 дерева и 200 слитков золота.', 'Costs 75 stone, 200 wood and 200 gold ingots.'))

# ---- merchants ----
page('merchants', ('Торговці', 'Торговцы', 'Merchants'), ('Крамниці на карті: купити й продати', 'Лавки на карте: купить и продать', 'Map shops: buy and sell'), [
    figures(('b_merchant.png', 'Merchant'), ('b_merchantchicken.png', 'Chicken Merchant'), ('b_coalmine.png', 'Coal Mine'), ('b_witchshack.png', "Witch's Shack"), ('b_banditshack.png', 'Bandit Shack')),
    p(('Ці будівлі стоять на картах. Захоплені своєю фракцією працюють на вас.', 'Эти постройки стоят на картах. Захваченные своей фракцией работают на вас.', 'These stand on maps; once captured they serve your faction.')),
    h('Merchant'), shop_table('Merchant.as', N),
    h('Chicken Merchant'), shop_table('Merchant_Chicken.as', N),
    h('Coal Mine'), shop_table('CoalMine.as', N),
    h("Witch's Dilapidated Shack"), shop_table('WitchShack.as', N),
    h('Bandit Shack'), shop_table('BanditShack.as', N),
    h('Pump Jack'), shop_table('PumpJack.as', N),
    note(('Де в коді ціна продажу залежить від умов, у таблиці її суму не вказано.', 'Там, где цена продажи зависит от условий, сумма в таблице не указана.', 'Where a selling price depends on conditions the amount is not shown.')),
])

page('wanderers', ('Мандрівні торговці', 'Бродячие торговцы', 'Wandering traders'), ('Трейдери, селяни, відьма, бомж', 'Трейдеры, жители, ведьма, бомж', 'Traders, villager, witch, hobo'), [
    figures(('b_trader.png', 'Trader'), ('b_traderrich.png', 'Richy Trader'), ('b_traderwitch.png', 'Witch'), ('b_villagermale.png', 'Lawyer'), ('b_hobo.png', 'Hobo'), ('b_masontrader.png', 'Mason Trader')),
    h('Trader'), shop_table('Trader.as', N),
    h('Richy Trader'), shop_table('TraderRich.as', N),
    h('Witch'), shop_table('TraderWitch.as', N),
    h(('Селянин / Lawyer', 'Житель / Lawyer', 'Villager / Lawyer')), shop_table('Villager.as', N),
    h('Mason Trader'), shop_table('MasonTrader.as', N),
    h('Hobo'),
    p(('Бомж бере випадкову ціну в межах діапазону й торгує сумнівним, зокрема нелегальними деталями. Назви товарів — його власні.', 'Бомж берёт случайную цену в пределах диапазона и торгует сомнительным, включая нелегальные детали. Названия товаров — его собственные.', 'The hobo charges a random price within a range and deals in shady goods, illegal parts included. Item names are his own.')),
    shop_table('Hobo.as', N),
])

page('upfstore', ('Магазин і радіо UPF', 'Магазин и радио UPF', 'UPF store and radio'), ('Покупки в курей і виклик підмоги', 'Покупки у кур и вызов подмоги', 'Buying from chickens and calling support'), [
    figures(('b_chickenmarket.png', 'UPF Department Store'), ('b_chickencoop.png', 'Chicken Coop'), ('b_phone.png', 'SpaceStar Transmitter')),
    h('UPF Department Store'), shop_table('ChickenMarket.as', N),
    h('Chicken Coop'), shop_table('ChickenCoop.as', N),
    h('SpaceStar Ordering Transmitter'),
    p(('Радіо продає Chicken Merchant за 4499 монет. Замовлення прилітає по повітрю.', 'Радио продаёт Chicken Merchant за 4499 монет. Заказ прилетает по воздуху.', 'The Chicken Merchant sells the radio for 4499 coins. Orders arrive by air.')),
    shop_table('Phone.as', N),
])

page('ancient', ('Стародавні машини', 'Древние машины', 'Ancient machines'), ('Фабрикатор і маніпулятор: прибулецькі технології', 'Фабрикатор и манипулятор: инопланетные технологии', 'Fabricator and manipulator: alien tech'), [
    gallery('ancientmanipulator', 'molecularfabricator', 'ancientcapsule', 'ancientship'),
    p(('<b>Ancient Manipulator</b> трапляється з уламків стародавнього корабля; <b>Portable Molecular Fabricator</b> можна відтворити. Це джерело енергозброї та пласталі.',
       '<b>Ancient Manipulator</b> встречается в обломках древнего корабля; <b>Portable Molecular Fabricator</b> можно воссоздать. Это источник энергооружия и пластали.',
       'The <b>Ancient Manipulator</b> comes from ancient wreckage and the <b>Portable Molecular Fabricator</b> can be rebuilt. They are the source of energy weapons and plasteel.')),
    h('Ancient Manipulator'), shop_table('AncientManipulator.as', N),
    h('Molecular Fabricator'), shop_table('MolecularFabricator.as', N),
])

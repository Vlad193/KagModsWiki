"""Drugs, plants, altars, creatures, events, appendix."""
from gen import *
from notes import N
import html

# ---- drugs ----
EFFECTS = [
    ('beer', ('Пиво / горілка', 'Пиво / водка', 'Beer / vodka'), ('Сп’яніння: що більше, то менше отримуєте шкоди (до −70%), але хитає екран і бувають оглушення', 'Опьянение: чем больше, тем меньше урона (до −70%), но качает экран и бывают оглушения', 'Drunk: the drunker, the less damage you take (up to −70%), but the screen sways and you may get stunned')),
    ('babby', 'Babby', ('Прискорення та вищий стрибок, що наростають із рівнем; від сильного удару — вибух тіла', 'Ускорение и высокий прыжок, растущие с уровнем', 'Speed and jump boost that grow with the level')),
    ('bobomax', 'Bobomax', ('Низька гравітація, великий стрибок, −75% шкоди; наприкінці (~108 с) — смерть і перетворення', 'Низкая гравитация, огромный прыжок, −75% урона; в конце (~108 с) смерть и превращение', 'Low gravity, huge jumps, −75% damage; after ~108 s you die and turn into a klaxon and pill')),
    ('bobongo', 'Bobongo', ('Повільніше, але шкода ділиться на силу дози; тримає праву кнопку натиснутою', 'Медленнее, но урон делится на силу дозы; зажимает правую кнопку', 'Slower, but damage is divided by the dose; holds right click for you')),
    ('boof', 'Boof', ('Повільно й смішно, отримуєте менше шкоди', 'Медленно и смешно, меньше урона', 'Slow and giggly, less damage taken')),
    ('crak', 'Crak', ('Дуже швидко й миттєве будування ~78 с; потім ломка: людина стає бомжем', 'Очень быстро и мгновенное строительство ~78 с; затем ломка: человек становится бомжом', 'Very fast, instant building for ~78 s; on withdrawal a human turns into a hobo')),
    ('domino', 'Domino', ('Спершу запаморочення й хибні натискання; коли «накриє» — швидкість, регенерація понад максимум і менше шкоди', 'Сначала головокружение; затем скорость, регенерация сверх максимума и меньше урона', 'Dizzy at first; once it kicks in: speed, overheal and less damage')),
    ('fiks', 'Fiks', ('Регенерація понад максимум і менше шкоди; передоз оглушує', 'Регенерация сверх максимума и меньше урона; передоз оглушает', 'Regenerates above max and reduces damage; too much stuns')),
    ('foof', 'Foof', ('Кожен удар будівельника руйнує велику ділянку; менше шкоди', 'Каждый удар строителя рушит большой участок; меньше урона', 'Each builder hit smashes a wide area; less damage')),
    ('fusk', 'Fusk', ('Хвороба: шкода з часом, судоми; заразна для тих, хто поряд', 'Болезнь: урон со временем, судороги; заразна', 'A disease: damage over time, twitching, contagious')),
    ('gooby', 'Gooby-635', ('Величезна регенерація (до +20 одиниць здоров’я понад максимум), потім наслідки', 'Огромная регенерация (до +20 единиц сверх максимума), потом расплата', 'Massive regeneration (up to +20 health above max), then the price')),
    ('love', 'Love', ('Отрута: не можете рухатись, здоров’я тане, смерть', 'Яд: не можете двигаться, здоровье тает, смерть', 'A poison: you cannot move, health drains, you die')),
    ('mat_paxilon', 'Paxilon', ('Снодійне: падаєте спати', 'Снотворное: засыпаете', 'A sedative: you fall asleep')),
    ('polymorphine', 'Polymorphine', ('Через ~12 с перетворює на випадкову істоту', 'Примерно через 12 с превращает в случайное существо', 'After ~12 s turns you into a random creature')),
    ('poot', 'Poot', ('Шалена швидкість, падіння не шкодить, удари об стіни ламають їх', 'Бешеная скорость, падения не вредят, столкновения ломают стены', 'Wild speed, no fall damage, crashing breaks walls')),
    ('propesko', 'Propesko', ('Накопичує силу; від смерті чи сильного удару — <b>ядерний вибух</b>', 'Копит силу; при смерти или сильном ударе — <b>ядерный взрыв</b>', 'Builds up charge; on death or a hard impact you <b>explode like a nuke</b>')),
    ('radpill', 'Mithril-B-Gone', ('Частковий захист від мітрилу', 'Частичная защита от мифрила', 'Partial mithril protection')),
    ('rippio', 'Rippio', ('Отрута: уповільнення, судоми, згодом смерть', 'Яд: замедление, судороги, затем смерть', 'A poison: slows, twitches, eventually kills')),
    ('schisk', 'Schisk', ('Галюцинації: лякаючі звуки й події', 'Галлюцинации: пугающие звуки', 'Hallucinations and scary sounds')),
    ('steroid', 'Steroid', ('Слабкість у русі, а коли дія мине — людина стає <b>Freak</b>', 'Слабость в движении, а после окончания человек становится <b>Freak</b>', 'Sluggish, and when it ends a human becomes a <b>Freak</b>')),
    ('stim', 'Stim', ('Швидкість ×2 і вище, високий стрибок; руки самі клацають', 'Скорость ×2 и выше, высокий прыжок; руки сами кликают', '2× speed or more, high jumps; your hands click on their own')),
    ('sturd', 'Sturd', ('Дуже високий стрибок', 'Очень высокий прыжок', 'Very high jumps')),
    ('tea', 'Ganja Tea', ('Знімає дію препаратів і половину передозування (Bobomax при цьому вбиває)', 'Снимает действие препаратов и половину передозировки (с Bobomax это смертельно)', 'Removes drug effects and half the overdose (with Bobomax it kills you)')),
]

page('drugs', ('Препарати', 'Препараты', 'Drugs'), ('Ефекти, ризики, передозування', 'Эффекты, риски, передозировка', 'Effects, risks, overdose'), [
    table([('Речовина', 'Вещество', 'Substance'), ('Дія', 'Действие', 'Effect')], [
        [lambda l, b=b, n=n: '%s <b>%s</b>' % (pic(b) or pic('mat_' + b), t(n, l)), d] for b, n, d in EFFECTS]),
    h(('Як уживати', 'Как употреблять', 'How to take them')),
    ul(('З’їсти чи вколоти самому, нагодувати іншого, дротикометом здалеку, або вдихнути газ (Boof, Crak, Fusk, Love, Paxilon, Rippio, Polymorphine, Gae).',
        'Съесть или уколоть себе, накормить другого, дротикомётом издалека, или вдохнуть газ.',
        'Take it yourself, force-feed someone, shoot it with the dart gun, or breathe the gas version.')),
    warn(('<b>Передозування</b>: суміш ефектів накопичується. Спершу сповільнює, далі б’є по здоров’ю, затуманює зір і оглушує.', '<b>Передозировка</b> накапливается: замедление, урон, помутнение зрения, оглушение.', '<b>Overdose</b> builds up: slowing, damage, blurred view and stuns.')),
    h(('Де взяти', 'Где взять', 'Where to get them')),
    p(('<a href="druglab.html">Лабораторії</a>, <a href="wanderers.html">бомж і торговці</a>, <a href="tavern.html">таверна</a>, ящики з лутом.', '<a href="druglab.html">Лаборатории</a>, <a href="wanderers.html">бомж и торговцы</a>, <a href="tavern.html">таверна</a>, ящики.', '<a href="druglab.html">Labs</a>, <a href="wanderers.html">the hobo and traders</a>, the <a href="tavern.html">tavern</a>, loot boxes.')),
])

page('food', ('Їжа та рослини', 'Еда и растения', 'Food and plants'), ('Фермерство, їжа, дерева', 'Фермерство, еда, деревья', 'Farming, food, trees'), [
    h(('Рослини', 'Растения', 'Plants')),
    table([('Рослина', 'Растение', 'Plant'), ('Урожай і користь', 'Урожай и польза', 'Harvest and use')], [
        [lambda l: item('grain_plant', 'Grain'), ('зерно: продаж, горілка, насіння', 'зерно: продажа, водка, семена', 'grain: sale, vodka, seeds')],
        [lambda l: item('ganja_plant', 'Ganja'), ('листя й стручки: чай, Boof, продаж', 'листья и стручки: чай, Boof, продажа', 'leaves and pods: tea, Boof, sale')],
        [lambda l: item('pumpkin_plant', 'Pumpkin'), ('гарбуз: продаж, ліхтар, сидр', 'тыква: продажа, светильник, сидр', 'pumpkin: sale, lantern, cider')],
        [lambda l: item('protopopov_plant', 'Protopopov'), ('листя та бульби: реагент лабораторій', 'листья и бульбы: реагент лабораторий', 'leaves and bulbs: lab reagent')],
        [lambda l: item('ivy', 'Ivy / Kudzu'), ('повзучі рослини; кудзу шкодить спорудам', 'ползучие растения; кудзу вредит постройкам', 'creepers; kudzu damages structures')],
    ]),
    p(('Насіння — у <a href="nursery.html">Nursery</a>. Кожна з рослин росте з часом на ґрунті.', 'Семена — в <a href="nursery.html">Nursery</a>.', 'Seeds come from the <a href="nursery.html">Nursery</a>; plants grow over time on soil.')),
    h(('Їжа', 'Еда', 'Food')),
    table([ITEM, WHAT], [[lambda l, b=b: '%s <b>%s</b>' % (pic(b), name_of(b)), N.get(b, ('', '', ''))] for b in ('cake', 'icecream', 'ratburger', 'ratfood', 'foodcan')]
          + [[lambda l: item('bigfoodcan'), ('Велика консерва, дорожче продається', 'Большая консерва, дороже продаётся', 'Bigger can, sells for more')],
             [lambda l: item('cider'), ('Гарбузовий сидр', 'Тыквенный сидр', 'Pumpkin cider')]]),
])

# ---- altars ----
GODS = [
    ('altar_tflippy', 'AltarTFlippy.as', 'TFlippy, The Creator', ('Дає ретро-зброю в обмін на сучасну.', 'Даёт ретро-оружие в обмен на современное.', 'Trades modern guns for retro ones.')),
    ('altar_mithrios', 'AltarMithrios.as', 'Mithrios, God of Death', ('Бог смерті: жертви людьми, пристрій Mithrios.', 'Бог смерти: человеческие жертвы, устройство Mithrios.', 'God of death: human sacrifices, the Mithrios Device.')),
    ('altar_ivan', 'AltarIvan.as', 'Ivan, God of Ivan', ('Бог анархістів і пияків: АК, бомжі, машина з борсуків. Послідовники відроджуються будівельниками.', 'Бог анархистов и пьяниц: АК, бомжи, машина из барсуков. Последователи возрождаются строителями.', 'God of anarchists and drinkers: AKs, hobos, the badger car. Neutral followers respawn as builders.')),
    ('altar_gregor', 'AltarGregor.as', 'Gregor Builder, God of Destruction', ('Винахідник-руйнівник: інфернальний камінь, дрон.', 'Изобретатель-разрушитель: инфернальный камень, дрон.', 'A deranged inventor: the Infernal Stone, a drone.')),
    ('altar_mason', 'AltarMason.as', 'Grand Mason, God of Masonry', ('Бог будівельників: посібник, інструменти, камнеремонт; біля вівтаря видаються матеріали.', 'Бог строителей: пособие, инструменты, ремонт камня; у алтаря выдаются материалы.', 'God of builders: manual, tools, stone mender; materials are handed out near it.')),
    ('altar_cocok', 'AltarCocok.as', 'Cocok', ('Нелегальна зброя; невіруючі біля вівтаря важчі.', 'Нелегальное оружие; неверующие рядом тяжелеют.', 'Illegal weaponry; non-believers feel heavier nearby.')),
    ('altar_swaglag', 'AltarSwagLag.as', 'SwagLag, God of Swag', ('Підсилює шкоду зброї до +200%; MLG, Mountain Dew.', 'Усиливает урон оружия до +200%; MLG, Mountain Dew.', 'Boosts gun damage up to +200%; MLG, Mountain Dew.')),
    ('altar_dragonfriend', 'AltarDragonfriend.as', 'Dragonfriend, God of Greed', ('Stonks, вогнестійкість до 100%, виклик метеора.', 'Stonks, огнестойкость до 100%, вызов метеора.', 'Stonks, up to 100% fire resistance, meteor summoning.')),
    ('altar_foghorn', 'AltarFoghorn.as', 'Foghorn', ('Пов’язаний із курми UPF.', 'Связан с курами UPF.', 'Tied to the UPF chickens.')),
    ('altar_leutnant', 'AltarLeutnant.as', 'Skemonde the Leutnant', ('Бог воєнних злочинів: очки за жертви, шолом, газова зброя, захист від гірчичного газу.', 'Бог военных преступлений: очки за жертвы, шлем, газовое оружие.', 'God of war crimes: points for kills, a helmet, gas weapons.')),
    ('altar_troll', 'AltarTroll.as', 'trollbird', ('Бог тролінгу.', 'Бог троллинга.', 'God of trolling.')),
]
altar_blocks = [
    p(('Спершу побудуйте <b>Altar</b> (2000 каменю), потім присвятіть його богу за вказану жертву. Стати послідовником — окремий обряд; після цього в сили бога можна вкладати жертви.',
       'Сначала постройте <b>Altar</b> (2000 камня), потом посвятите богу за указанную жертву. Стать последователем — отдельный обряд.',
       'Build an <b>Altar</b> (2000 stone), then dedicate it to a god with the listed offering. Becoming a follower is a separate rite.')),
    h(('Присвяти вівтаря', 'Посвящение алтаря', 'Dedicating the altar')),
    shop_table('Altar.as', N),
]
for blob, script, name, text in GODS:
    altar_blocks += [h(name), lambda l, b=blob, x=text: '<p>%s %s</p>' % (pic(b), t(x, l)), shop_table(script, N)]
page('altars', ('Боги та вівтарі', 'Боги и алтари', 'Gods and altars'), ('Одинадцять божеств, їхні дари й ціни', 'Одиннадцать божеств, их дары и цены', 'Eleven deities, their gifts and prices'), altar_blocks)


# ---- creatures ----
def crew(rows):
    return table([('Істота', 'Существо', 'Creature'), ('Серця', 'Сердца', 'Hearts'), ('Хто це', 'Кто это', 'Who')], [
        [lambda l, b=b, n=n: '%s <b>%s</b>' % (pic(b), n),
         '%g' % (float(BLOBS[b]['hp'].rstrip('f') or 1) * 2) if b in BLOBS and BLOBS[b]['hp'] else '—', d] for b, n, d in rows])


page('upf', ('Кури UPF', 'Куры UPF', 'The UPF chickens'), ('Корпорація, загони, захоплення баз', 'Корпорация, отряды, захват баз', 'The corporation, squads, base takeover'), [
    p(('United Poultry Federation — озброєні кури зі своїми фортецями, крамницями та артилерією.', 'United Poultry Federation — вооружённые куры со своими крепостями, лавками и артиллерией.', 'The United Poultry Federation: armed chickens with their own forts, shops and artillery.')),
    crew([('scoutchicken', 'UPF Scout', ('розвідник', 'разведчик', 'scout')), ('soldierchicken', 'UPF Soldier', ('солдат', 'солдат', 'soldier')),
          ('commanderchicken', 'UPF Officer', ('офіцер, має радіо', 'офицер с радио', 'officer with a radio')), ('heavychicken', 'UPF Special Heavy', ('важкий боєць', 'тяжёлый боец', 'heavy trooper')),
          ('ambassadorchicken', 'UPF Ambassador', ('посол', 'посол', 'ambassador')), ('civillianchicken', 'UPF Civillian', ('цивільна', 'гражданская', 'civilian'))]),
    h(('Ви можете стати куркою', 'Вы можете стать курицей', 'You can become a chicken')),
    p(('Нейтрали при відродженні іноді з’являються курми на базах UPF. Що довше триває раунд, то сильніші: після 10 хв трапляються солдати й офіцери, після 40 хв — важкі, а після 80 хв важкі й офіцери переважають.',
       'Нейтралы иногда возрождаются курами на базах UPF. Чем дольше раунд, тем сильнее: после 10 минут появляются солдаты и офицеры, после 40 — тяжёлые, после 80 они преобладают.',
       'Neutrals sometimes respawn as chickens at UPF bases. The longer the round, the stronger: soldiers and officers after 10 minutes, heavies after 40, mostly heavies and officers after 80.')),
    h(('Споруди курей', 'Постройки кур', 'Chicken structures')),
    gallery('chickencamp', 'chickenfortress', 'chickenstronghold', 'chickencitadel', 'chickenconvent', 'chickencoop'),
    ul(('Кури, захопивши базу гравців, перетворюють її на UPF Conquered.', 'Захватив базу игроков, куры превращают её в UPF Conquered.', 'A captured player base turns into a UPF Conquered one.'),
       ('Кашкет офіцера (Villain Cap) робить солдатів дружніми.', 'Фуражка офицера (Villain Cap) делает солдат дружелюбными.', 'The Villain Cap makes chicken soldiers friendly.')),
    gallery('train', 'wagon', 'cowboygull', 'pirategull', 'heavypirategull'),
    p(('Ще трапляються вантажний потяг UPF та чайки-пірати Seagull Co.', 'Ещё встречаются грузовой поезд UPF и чайки-пираты Seagull Co.', 'There are also the UPF freight train and the Seagull Co. pirates.')),
])

page('creatures', ('Істоти', 'Существа', 'Creatures'), ('Тварини, монстри, персонажі', 'Животные, монстры, персонажи', 'Animals, monsters, characters'), [
    h(('Мирні', 'Мирные', 'Peaceful')),
    crew([('chicken', 'Chicken', ('несе яйця', 'несёт яйца', 'lays eggs')), ('chick', 'Chick', ('курча', 'цыплёнок', 'chick')), ('piglet', 'Piglet', ('порося', 'поросёнок', 'piglet')),
          ('bison', 'Wisent', ('зубр', 'зубр', 'wisent')), ('fishy', 'Fishy', ('рибка', 'рыбка', 'fish')), ('kitten', 'Kitten', ('кошеня', 'котёнок', 'kitten')),
          ('landfish', 'Landfish', ('сухопутна риба', 'сухопутная рыба', 'land fish')), ('jellyfish', 'Jellyfish', ('медуза', 'медуза', 'jellyfish'))]),
    h(('Небезпечні', 'Опасные', 'Dangerous')),
    crew([('badger', 'Badger', ('сердитий борсук', 'сердитый барсук', 'an upset badger')), ('badgerbomb', 'Defiled Badger', ('борсук із вибухівкою', 'барсук со взрывчаткой', 'explodes')),
          ('shark', 'Shark', ('акула', 'акула', 'shark')), ('centipede', 'Centipede', ('велетенська багатоніжка', 'гигантская многоножка', 'giant centipede')),
          ('bagel', 'Diseased Bagel', ('заразний бублик', 'заразный бублик', 'diseased bagel')), ('pigger', 'Pigger', ('свиноподібна істота', 'свиноподобное существо', 'pig creature')),
          ('hoob', 'Fetid Hoob', ('смердюче чудовисько', 'вонючее чудище', 'fetid monster')), ('boowb', 'Big Boowb', ('велика істота', 'крупное существо', 'big creature')),
          ('pus', 'Pus', ('згусток гною', 'сгусток гноя', 'blob of pus')), ('cuck', 'Cuck', ('монстр', 'монстр', 'monster')), ('cowo', 'Cowo', ('монстр', 'монстр', 'monster')),
          ('mithrilman', 'Mithril Man', ('мітриловий мутант', 'мифриловый мутант', 'mithril mutant')), ('mithrilguy', 'Mithril Guy', ('великий мутант', 'крупный мутант', 'bigger mutant')),
          ('scyther', 'Scyther', ('бойовий робот', 'боевой робот', 'combat mech')), ('drone', 'Drone', ('дрон', 'дрон', 'drone')),
          ('greg', 'Greg', ('летюча тварюка', 'летающая тварь', 'flying beast')), ('yippe', 'YIPPE', ('дивна істота', 'странное существо', 'a strange one'))]),
    h(('Люди', 'Люди', 'People')),
    crew([('trader', 'Trader', ('торговець', 'торговец', 'trader')), ('traderrich', 'Richy Trader', ('багатий торговець', 'богатый торговец', 'rich trader')),
          ('traderwitch', 'Witch', ('відьма', 'ведьма', 'witch')), ('villagermale', 'Lawyer', ('селянин-крамар', 'житель-лавочник', 'villager shopkeeper')),
          ('hobo', 'Hobo', ('бомж', 'бомж', 'hobo')), ('realprincess', 'Princess', ('принцеса', 'принцесса', 'princess')),
          ('automat', 'Autonomous Activator', ('магічний помічник', 'магический помощник', 'magic helper'))]),
    gallery('badgerden'),
    p(('<b>Badger Den</b>: продайте стейк за 100 монет або купіть «друга» (6666 монет, 3 стейки, 2 серця, булочка).', '<b>Badger Den</b>: продайте стейк за 100 монет или купите «друга» (6666 монет, 3 стейка, 2 сердца, булочка).', '<b>Badger Den</b>: sell a steak for 100 coins or buy a “friend” (6666 coins, 3 steaks, 2 hearts, a bun).')),
    h(('Мейсон', 'Мейсон', 'The Masons')),
    gallery('masonkitten', 'masonpus', 'masonhoob', 'masonnanobot', 'masoncar', 'masoncopter', 'masonboat', 'masontrader'),
    p(('Окрема родина жартівливих істот і техніки; частину продає Mason Trader.', 'Отдельное семейство шуточных существ и техники; часть продаёт Mason Trader.', 'A family of joke creatures and vehicles; the Mason Trader sells some.')),
])

page('events', ('Події', 'События', 'Events'), ('Метеорити, уламки, обстріли', 'Метеориты, обломки, обстрелы', 'Meteors, wreckage, shelling'), [
    h(('Метеорити', 'Метеориты', 'Meteors')),
    p(('Не частіше ніж раз на ~3,5 хв і випадково; в середньому що довше не було, то ймовірніше. Малі (55%), середні (30%), великі (15%). Падають у випадкове місце й приносять ресурси.',
       'Не чаще раза в ~3,5 мин, случайно; чем дольше не было, тем вероятнее. Малые (55%), средние (30%), большие (15%). Приносят ресурсы.',
       'At least ~3.5 minutes apart, random and increasingly likely. Small (55%), medium (30%), large (15%). They bring resources.')),
    gallery('meteor', 'meteormedium0', 'meteorbig0'),
    h(('Стародавні уламки', 'Древние обломки', 'Ancient wreckage')),
    p(('Рідко, не раніше ніж через ~17 хв після попередніх: капсула, отруйний корабель чи великий стародавній корабель. Там трапляються прибулецькі машини та речі.',
       'Редко, не раньше чем через ~17 минут: капсула, ядовитый корабль или большой древний корабль с инопланетными вещами.',
       'Rarely, at least ~17 minutes apart: a capsule, a poison ship or a big ancient ship with alien gear.')),
    gallery('ancientcapsule', 'poisonship', 'ancientship'),
    h(('Ящики та скрині', 'Ящики и сундуки', 'Crates and chests')),
    gallery('mysterybox', 'animalbox', 'lootchest', 'cacrate', 'steelcrate'),
    ul(('<b>Mystery Box</b> (75 монет у відьми): від жмені каменю до танка, радіо, сувою ніндзя чи дуже рідкісного Scyther.', '<b>Mystery Box</b> (75 монет у ведьмы): от горсти камня до танка, радио, свитка ниндзя или редчайшего Scyther.', '<b>Mystery Box</b> (75 coins from the witch): anything from stone to a tank, the radio, a ninja scroll or, very rarely, a Scyther.'),
       ('<b>Companion Box</b>: випадкова істота.', '<b>Companion Box</b>: случайное существо.', '<b>Companion Box</b>: a random creature.')),
    h(('Обстріли', 'Обстрелы', 'Shelling')),
    p(('Артилерійський удар замовляють по <a href="upfstore.html">радіо UPF</a>.', 'Артудар заказывают по <a href="upfstore.html">радио UPF</a>.', 'Order a barrage over the <a href="upfstore.html">UPF radio</a>.')),
])

page('weather', ('Погода й біоми', 'Погода и биомы', 'Weather and biomes'), ('Дощ, буревії, типи карт', 'Дождь, бури, типы карт', 'Rain, storms, map types'), [
    p(('Погода приходить хвилями: триває від 1 до 5 хвилин, а пауза між ними кілька хвилин або більше. Залежно від карти: дощ, хуртовина, піщана буря, торнадо, блискавки.',
       'Погода приходит волнами по 1–5 минут с долгими паузами: дождь, метель, песчаная буря, торнадо, молнии — зависит от карты.',
       'Weather comes in waves of 1 to 5 minutes with long pauses: rain, blizzard, sandstorm, tornado, lightning, depending on the map.')),
    h(('Біоми', 'Биомы', 'Biomes')),
    table([('Біом', 'Биом', 'Biome'), ('Ознака', 'Признак', 'Note')], [
        ['Default / Forest', ('звичайна', 'обычная', 'normal')], ['Arctic', ('сніг і хуртовини', 'снег и метели', 'snow and blizzards')],
        ['Desert', ('пустеля, піщані бурі', 'пустыня, песчаные бури', 'desert, sandstorms')], ['Jungle', ('джунглі', 'джунгли', 'jungle')],
        ['Dead', ('мертва земля', 'мёртвая земля', 'dead land')], ['Magma Core', ('розпечені надра', 'раскалённые недра', 'molten depths')],
        ['Amogus', ('особлива тема', 'особая тема', 'special theme')],
    ]),
    note(('Під час гри є цикл дня й ночі; темряву розганяють лампи, ліхтарі та прилад нічного бачення.', 'Есть смена дня и ночи; помогают лампы, фонари и ПНВ.', 'There is a day–night cycle; lamps, lanterns and night vision help.')),
])

MAPS = ('TFlippy_TC_Bobox TFlippy_TC_Derpo TFlippy_TC_Fug TFlippy_TC_Tenshi_Lakes Vamfistorio_Noah Xeno_Plains&Hills Xeno_TC_Graveyard Xeno_TC_Graveyard_v2 '
        'Tenshi_TC_DeadEchoSeven_v1 Imbalol_TC_OilRig Imbalol_TC_UPFCargo Ginger_TC_Bridge Ginger_TC_Ridgelands_V2 Ginger_TC_Royale_V3 Ginger_Tenshi_TC_Generations_V1 '
        'Ginger_TC_Drudgen Ginger_TC_Bombardment_V2 Ginger_TC_Dehydration Ginger_TC_Murderholes_V2 Ginger_TC_Aether Ginger_TC_Royale Ginger_TC_Highlands_V4 Ginger_TC_Samurai '
        'Ginger_TC_Cove_v2 Ginger_TC_Equinox Goldy_TC_Propesko Tenshi_TC_WellOiledMachine_v2 Goldy_TC_Sewers_v2 Goldy_TC_Netherland_v2 Skemonde_TC_Gooby_v3fM Goldy_TC_Hollows Ginger_TC_Lagoon').split()

page('maps', ('Карти та голосування', 'Карты и голосования', 'Maps and votes'), ('Ротація та як змінити карту', 'Ротация и смена карты', 'Rotation and changing the map'), [
    p(('Карту змінюють голосуванням «наступна карта». Голосуванням також виганяють гравців.', 'Карту меняют голосованием «следующая карта». Голосованием также кикают игроков.', 'The map changes by a “next map” vote; players can also be vote-kicked.')),
    h(('Ротація', 'Ротация', 'Rotation')),
    ul(*[html.escape(m) for m in MAPS]),
])

page('unknown', ('Чого тут немає', 'Чего здесь нет', 'Open questions'), ('Не перевірено та невідоме', 'Не проверено и неизвестно', 'Unverified and unknown'), [
    p(('Вікі складена з коду та конфігів мода; у грі нічого не перевірялося. Ось що свідомо лишилося без відповіді:', 'Вики составлена по коду и конфигам; в игре ничего не проверялось. Что осталось без ответа:', 'This wiki is built from the mod’s code and configs; nothing was tested in game. Open points:')),
    ul(('Бойові прийоми класів (комбо, таймінги) не описані.', 'Боевые приёмы классов (комбо, тайминги) не описаны.', 'Class combat moves (combos, timings) are not covered.'),
       ('Фактична шкода з урахуванням броні та бонусів не виміряна.', 'Фактический урон с учётом брони и бонусов не измерен.', 'Effective damage with armour and bonuses was not measured.'),
       ('Які саме споруди стоять на кожній карті — не перевірено.', 'Какие постройки стоят на каждой карте — не проверено.', 'Which structures each map contains was not checked.'),
       ('Виходи ядерного реактора залежно від опромінення не розписані.', 'Выходы ядерного реактора в зависимости от облучения не расписаны.', 'Nuclear reactor outputs by irradiation level are not listed.'),
       ('Крамничні описи деяких товарів жартівливі й можуть не відповідати дії.', 'Описания некоторых товаров шуточные и могут не соответствовать действию.', 'Some in-game item descriptions are jokes and may not match behaviour.'),
       ('Адмінські команди й інструменти сюди не включені.', 'Админские команды и инструменты сюда не включены.', 'Admin commands and tools are left out.')),
])

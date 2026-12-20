HEAD = (('Що', 'Что', 'What'), ('Ціна', 'Цена', 'Cost'), ('Для чого', 'Для чего', 'Use'))
W = '{i_mat_wood}'
S = '{i_mat_stone}'


@page('build', ('Бази, меблі й модулі', 'Базы, мебель и модули', 'Bases, furniture and modules'),
      ('Усі споруди та їхні ціни', 'Все постройки и их цены', 'Every structure and its price'), ('Споруди', 'Постройки', 'Buildings'))
def build(b):
    b.p(('Споруди ставляться у два кроки: молотком ви ставите <b>базу</b>, а потім, підійшовши, обираєте, на що її перетворити. '
         'Киянка будує дерев\'яне, кам\'яний молот — ще й кам\'яне, металевий і золотий — усе.',
         'Постройки ставятся в два шага: молотком вы ставите <b>базу</b>, а затем, подойдя, выбираете, во что её превратить. '
         'Киянка строит деревянное, каменный молот — ещё и каменное, металлический и золотой — всё.',
         'Buildings go up in two steps: place a <b>base</b> with a hammer, then walk up and choose what it becomes. '
         'A mallet builds wood, a stone hammer also stone, metal and gold hammers everything.'))
    b.h(('Дерев\'яна база', 'Деревянная база', 'Wooden base'))
    b.p(('{b_wood_base} 50 дерева.', '{b_wood_base} 50 дерева.', '{b_wood_base} 50 wood.'))
    b.table(HEAD, (
        ('{b_table} Table', '50 ' + W, ('крафт, ліжко для операцій, склад; @recipes', 'крафт, стол для операций, склад; @recipes', 'crafting, operating table, storage; @recipes')),
        ('{b_bed} Bed', '2 {i_cloth}', ('лежати, оперувати; з м\'ясом у шлунку лікує', 'лежать, оперировать; с мясом в желудке лечит', 'rest and surgery; heals if you have eaten meat')),
        ('{b_shelf} Shelf', '50 ' + W, ('склад, бібліотека; технології з полиці діють поруч (96 px)', 'склад, библиотека; технологии с полки действуют рядом (96 px)', 'storage and library; tech stored on it works nearby (96 px)')),
        ('{b_chest} Chest', '50 ' + W, ('склад; сама забирає речі з підлоги, кнопка Store; чужим не відчиняється', 'склад; сама подбирает вещи, кнопка Store; чужим не открывается', 'storage that picks items up, "Store" button; locked to non-allies')),
        ('{b_kitchen} Kitchen', '50 ' + W, ('@food', '@food', '@food')),
    ))
    b.h(('Кам\'яна база', 'Каменная база', 'Stone base'))
    b.p(('{b_stone_base} 25 каменю.', '{b_stone_base} 25 камня.', '{b_stone_base} 25 stone.'))
    b.table(HEAD, (
        ('{altar_plain} Altar', '100 ' + S, ('@altar', '@altar', '@altar')),
        ('{b_heat_stack} Heat Stack', '25 ' + S, ('стовп, у який ставлять топку, димар і горно (@metal)', 'столб, в который ставят топку, трубу и горн (@metal)', 'a shaft for hearth, chimney and smelter (@metal)')),
        ('{b_anvil} Anvil', ('2 {i_metal_bar_large} + Smithing Tek', '2 {i_metal_bar_large} + Smithing Tek', '2 {i_metal_bar_large} + Smithing Tek'), ('@anvil', '@anvil', '@anvil')),
    ))
    b.h(('Модулі', 'Модули', 'Modules'))
    b.p(('Стіл, полиця, кухня, горно й алхімічна станція мають кнопку <b>Build Module</b> (якщо збоку вільно). Набір модулів залежить від споруди; з кожного боку лише один модуль, а якщо місця немає, кнопка показує «no space».',
         'У стола, полки, кухни, горна и алхимической станции есть кнопка <b>Build Module</b> (если сбоку свободно). Набор модулей зависит от постройки; с каждой стороны только один модуль, а если места нет, кнопка показывает «no space».',
         'Tables, shelves, kitchens, smelters and alchemy stations have a <b>Build Module</b> button when the side is clear. What you can fit depends on the structure; each side takes one module, and a blocked side shows "no space".'))
    b.table((('Модуль', 'Модуль', 'Module'), ('Біля чого', 'У чего', 'Next to'), ('Ціна', 'Цена', 'Cost'), ('Для чого', 'Для чего', 'Use')), (
        ('{b_chair} Chair', ('усі п\'ять', 'все пять', 'all five'), '25 ' + W, ('сидіти', 'сидеть', 'sit')),
        ('{b_loom} Loom', ('стіл', 'стол', 'table'), '50 ' + W, ('волокно {i_fibre} → тканина {i_cloth}', 'волокно {i_fibre} → ткань {i_cloth}', 'fibre {i_fibre} → cloth {i_cloth}')),
        ('{b_leather_rack} Leather Rack', ('стіл', 'стол', 'table'), '50 ' + W, ('труп чи курка → шкіра → сорочка або шапка', 'труп или курица → кожа → рубаха или шапка', 'corpse or chicken → leather → shirt or hat')),
        ('{b_washbasin} Wash Basin', ('стіл, горно, алхімія', 'стол, горн, алхимия', 'table, smelter, alchemy'), '25 ' + W + ' + {i_bucket}', ('мити руду в шматки, 10 землі → 10 піску, гасити речі, наповнювати відро', 'мыть руду в куски, 10 земли → 10 песка, тушить вещи, наполнять ведро', 'wash ore into chunks, 10 dirt → 10 sand, quench items, refill a bucket')),
        ('{b_astrolabe} Astrolabe', ('полиця', 'полка', 'shelf'), '1 {i_gold_bar}', ('@books', '@books', '@books')),
        ('{b_research} Research Desk', ('полиця', 'полка', 'shelf'), '1 {i_chicken_leather}', ('@research', '@research', '@research')),
        ('{b_seedmaker} Seedmaker', ('кухня', 'кухня', 'kitchen'), '50 ' + W, ('колосся, квіти, волокно чи сирий гриб → 2 насінини', 'колосья, цветы, волокно или сырой гриб → 2 семени', 'grain, flowers, fibre or a raw mushroom → 2 seeds')),
        ('{b_fishbowl} Fishbowl', ('кухня, алхімія', 'кухня, алхимия', 'kitchen, alchemy'), '{i_bucket} + 2 {c_fishy} + 1 {i_glass_drop}', ('риба щохвилини, до 5', 'рыба каждую минуту, до 5', 'a fish a minute, up to 5')),
        ('{b_alchemy_cage} Cage', ('алхімія', 'алхимия', 'alchemy'), '50 ' + W, ('курка дає кров, вогник — банку вогника: @alchemy', 'курица даёт кровь, огонёк — банку огонька: @alchemy', 'a chicken gives blood, a wisp a wisp jar: @alchemy')),
    ))
    b.note(('{i_bucket} — повне відро води: відро за 10 дерева зі столу, занурене у воду.', '{i_bucket} — полное ведро воды: ведро за 10 дерева со стола, опущенное в воду.', '{i_bucket} means a full water bucket: a 10-wood bucket from the table, dipped in water.'))
    b.h(('Стійка для шкіри', 'Стойка для кожи', 'Leather rack'))
    b.table((('Покладіть', 'Положите', 'Load'), ('Шкіра', 'Кожа', 'Leather'), ('Сорочка', 'Рубаха', 'Shirt'), ('Шапка', 'Шапка', 'Hat')), (
        (('{c_bison} шкіра бізона', '{c_bison} кожа бизона', '{c_bison} bison leather'), '{i_bison_leather}', '{i_bison_shirt}', '{i_bison_hat}'),
        (('труп чи {i_flesh_limb}', 'труп или {i_flesh_limb}', 'a corpse or {i_flesh_limb}'), '{i_human_leather}', '{i_human_shirt}', '{i_western_hat}'),
        (('{c_chicken} мертва курка', '{c_chicken} мёртвая курица', '{c_chicken} dead chicken'), '{i_chicken_leather}', '{i_chicken_shirt}', '{i_chicken_hat}'),
    ))


@page('recipes', ('Крафт руками та на столі', 'Крафт руками и на столе', 'Hand and table crafting'),
      ('Палиця, колода, стіл, багаття', 'Палка, бревно, стол, костёр', 'Stick, log, table, campfire'), ('Крафт', 'Крафт', 'Crafting'))
def recipes(b):
    head = (('Результат', 'Результат', 'Result'), ('Ціна', 'Цена', 'Cost'))
    b.h(('З палиці {i_stick}', 'Из палки {i_stick}', 'From a stick {i_stick}'))
    b.p(('Візьміть палицю в руки: кнопка «Create». Палиця витрачається.', 'Возьмите палку в руки: кнопка «Create». Палка тратится.',
         'Hold the stick and press "Create". The stick is used up.'))
    b.table(head, (('{i_hachet} Hatchet', '25 ' + S), ('{i_mallet} Mallet', '1 {i_log}'), ('{i_spear} Spear', '25 ' + S),
                   ('{i_staff} Staff', '—'), ('{ward_none} Ward', '—'), (('{b_stickfire} Багаття', '{b_stickfire} Костёр', '{b_stickfire} Campfire'), '—'),
                   ('{i_wood_spade} Wooden Spade', '—'), ('{i_torch} Torch', '—'), ('{i_stone_knife} Stone Knife', '10 ' + S)))
    b.h(('З колоди {i_log}', 'Из бревна {i_log}', 'From a log {i_log}'))
    b.table(head, (('{b_cage} Cage', ('— (ловить вогника, курку, рибу)', '— (ловит огонька, курицу, рыбу)', '— (catches a wisp, chicken or fish)')),
                   ('{i_core} Core', '—')))
    b.note(('Колода сама зникає за хвилину, якщо її не використати.', 'Бревно само исчезает через минуту, если его не использовать.', 'A log left lying disappears after a minute.'))
    b.h(('На столі', 'На столе', 'At a table'))
    masonry = '{i_tek_grand_masonry} Grand Masonry + 20 ' + W + ' 25 ' + S
    b.table(head, (
        ('{i_stone_hammer} Stone Hammer', masonry), ('{i_spade} Spade', masonry),
        ('{i_stone_knife} Stone Knife', '20 ' + W + ' 10 ' + S), ('{i_bow} Bow', '40 ' + W + ' 2 {i_fibre}'),
        ('{i_lantern} Lantern', '50 ' + W + ' 1 {i_glass_drop}'), ('{i_jar} Glass Jar', '1 {i_glass_drop}'),
        ('{i_herb} Herbs', '1 {i_flower_bundle}'), ('{i_bucket} Bucket', '10 ' + W),
        ('{i_cloth_shirt} Cloth Shirt', '1 {i_cloth}'), ('{i_cloth_hat} Beanie', '1 {i_cloth}'),
        ('{i_eastern_hat} Eastern Hat', '1 {i_grain}'), ('{i_santa_hat} Santa Hat', '1 {i_cloth} 1 {i_chicken_leather}'),
        ('{i_sponge} Sponge', '1 {i_cloth}'), (('Wooden Frame (тулуб голема)', 'Wooden Frame (туловище голема)', 'Wooden Frame (golem torso)'), '50 ' + W),
        (('Stone Frame (тулуб голема)', 'Stone Frame (туловище голема)', 'Stone Frame (golem torso)'), '100 ' + S), ('{i_core} Core', '40 ' + W),
    ))
    b.h(('Багаття', 'Костёр', 'Campfire'))
    b.ul(('Горить, поки є паливо: палиці, колоди, дошки, тканина, волокно, ліхтар, киянка, порожнє осердя.',
          'Горит, пока есть топливо: палки, брёвна, доски, ткань, волокно, фонарь, киянка, пустое ядро.',
          'Burns while it has fuel: sticks, logs, wood, cloth, fibre, a lantern, a mallet, an empty core.'),
         ('{c_fishy} Риба → {i_fish_stick}; {i_ectoplasm_jar} банка ектоплазми → {i_ectoplasma_jar} ectoplasma.',
          '{c_fishy} Рыба → {i_fish_stick}; {i_ectoplasm_jar} банка эктоплазмы → {i_ectoplasma_jar} ectoplasma.',
          '{c_fishy} Fish → {i_fish_stick}; {i_ectoplasm_jar} jar of ectoplasm → {i_ectoplasma_jar} ectoplasma.'),
         ('Вода гасить його назовсім.', 'Вода гасит его насовсем.', 'Water puts it out for good.'))


@page('metal', ('Метал, скло й топка', 'Металл, стекло и топка', 'Metal, glass and the furnace'),
      ('Руда, горно, температури та злитки', 'Руда, горн, температуры и слитки', 'Ore, smelter, temperatures and bars'), ('Метал', 'Металл', 'Metal'))
def metal(b):
    b.h(('Піч із трьох частин', 'Печь из трёх частей', 'A furnace in three parts'))
    b.figs(('b_hearth', ('Топка (внизу)', 'Топка (внизу)', 'Hearth (bottom)')), ('b_smelter', ('Горно (над нею)', 'Горн (над ней)', 'Smelter (above)')), ('b_chimney', ('Димар', 'Труба', 'Chimney')))
    b.ul(('Кожна частина ставиться в Heat Stack: топка й горно по 50 каменю, димар 25. Жар піднімається знизу вгору; горно отримує половину жару топки.',
          'Каждая часть ставится в Heat Stack: топка и горн по 50 камня, труба 25. Жар поднимается снизу вверх; горн получает половину жара топки.',
          'Each part goes into a Heat Stack: hearth and smelter 50 stone, chimney 25. Heat rises; the smelter gets half the heat below it.'),
         ('Паливо для топки: {i_log} +25, {i_stick} +15, дерево +1 за штуку, {i_mat_fizz} Fizz +30. Топка добирає паливо, доки жар менший за 500.',
          'Топливо: {i_log} +25, {i_stick} +15, дерево +1 за штуку, {i_mat_fizz} Fizz +30. Топка берёт топливо, пока жар меньше 500.',
          'Fuel: {i_log} +25, {i_stick} +15, wood +1 each, {i_mat_fizz} Fizz +30. The hearth keeps feeding until heat reaches 500.'),
         ('Жар понад 2000 — вибух.', 'Жар выше 2000 — взрыв.', 'Heat above 2000 explodes.'),
         ('<b>Дим.</b> Поставте над горном димар (25 каменю) і не закривайте його вихід: інакше стовп заповнюється димом і топка гасне. Fizz горить без диму.',
          '<b>Дым.</b> Поставьте над горном трубу (25 камня) и не перекрывайте выход: иначе столб заполняется дымом и топка гаснет. Fizz горит без дыма.',
          '<b>Smoke.</b> Put a chimney (25 stone) above and keep its outlet clear, or the stack fills with smoke and the fire dies. Fizz powder burns without smoke.'))
    b.h(('Замовлення горна', 'Заказы горна', 'Smelter orders'))
    b.p(('Покладіть сировину в горно, відкрийте інвентар і виберіть замовлення. Готове, зокрема скло, лишається в інвентарі горна.',
         'Положите сырьё в горн, откройте инвентарь и выберите заказ. Готовое, включая стекло, остаётся в инвентаре горна.',
         'Put the material in the smelter, open it and pick an order. The result, glass included, stays in the smelter\'s inventory.'))
    b.table((('Отримуєте', 'Получаете', 'You get'), ('З чого', 'Из чего', 'From'), ('Температура', 'Температура', 'Temperature')), (
        ('{i_metal_bar} Metal Bar', '{i_metal_ore} 1', '500 °C'), ('{i_metal_bar} Metal Bar', '{i_metal_drop} 1', '400 °C'),
        ('{i_gold_bar} Gold Bar', '{i_gold_ore} 1', '250 °C'), ('{i_gold_bar} Gold Bar', '{i_gold_drop} 1', '200 °C'),
        ('{i_glass_drop} Glass', '{i_mat_sand} 10', '200 °C'), ('{i_mat_bullet} ×6', '{i_metal_bar} 1', '500 °C'),
        ('{i_lecit_bar} Lecit Bar', '{i_metal_bar} 1 + {i_gold_bar} 1', '550 °C'),
    ))
    b.note(('Плавлення руди в половині випадків дає ще й шлак {i_metal_drop_dirty}.', 'Плавка руды в половине случаев даёт ещё и шлак {i_metal_drop_dirty}.',
            'Smelting ore also yields slag {i_metal_drop_dirty} half the time.'))
    b.h(('Без горна: рідкий метал', 'Без горна: жидкий металл', 'Without a smelter: molten metal'))
    b.ul(('Руда чи злиток у вогні розплавляються. Рідкий метал між двома твердими блоками застигає злитком, інакше — деформованим шматком.',
          'Руда или слиток в огне плавятся. Жидкий металл между двумя твёрдыми блоками застывает слитком, иначе — деформированным куском.',
          'Ore or a bar left in fire melts. Molten metal between two solid blocks sets as a bar, otherwise as a deformed chunk.'),
         ('<b>Lecit</b> {i_lecit_bar}: злийте рідкий метал із рідким золотом (виходить удвічі більше, ніж у горні).',
          '<b>Lecit</b> {i_lecit_bar}: слейте жидкий металл с жидким золотом (выходит вдвое больше, чем в горне).',
          '<b>Lecit</b> {i_lecit_bar}: pour molten metal into molten gold (twice the yield of the smelter).'),
         ('<b>Duram</b> {i_duram_bar}: киньте слабкий самоцвіт {i_weak_gem} у рідкий метал. Іншого способу немає.',
          '<b>Duram</b> {i_duram_bar}: бросьте слабый самоцвет {i_weak_gem} в жидкий металл. Другого способа нет.',
          '<b>Duram</b> {i_duram_bar}: drop a weak gem {i_weak_gem} into molten metal. There is no other way.'),
         ('На землі рідкий метал псується в брудний.', 'На земле жидкий металл портится в грязный.', 'Molten metal touching soil turns dirty.'),
         ('{i_metal_ore} Руду можна просто «вимити» у воді чи в Wash Basin у {i_metal_drop} шматки.', '{i_metal_ore} Руду можно просто «вымыть» в воде или в Wash Basin в {i_metal_drop} куски.',
          '{i_metal_ore} Ore can simply be washed, in water or a Wash Basin, into chunks {i_metal_drop}.'))


@page('alchemy', ('Алхімія', 'Алхимия', 'Alchemy'), ('Станція, клітки, банки та сухопутна риба', 'Станция, клетки, банки и сухопутная рыба', 'The station, cages, jars and the landfish'),
      ('Алхімія', 'Алхимия', 'Alchemy'))
def alchemy(b):
    b.figs(('b_alchemy', ('Станція', 'Станция', 'Station')), ('b_alchemy_cage', ('Клітка', 'Клетка', 'Cage')), ('b_fishbowl', ('Акваріум', 'Аквариум', 'Fishbowl')), ('c_landfish', 'LandFish'))
    b.p(('Alchemy Station ставиться в Heat Stack: теорія {i_tek_alchemy} Alchemy (@research), 2 {i_lecit_bar}, 2 {i_glass_drop} і 50 {i_mat_stone}. «Гарячі» рецепти потребують топки знизу.',
         'Alchemy Station ставится в Heat Stack: теория {i_tek_alchemy} Alchemy (@research), 2 {i_lecit_bar}, 2 {i_glass_drop} и 50 {i_mat_stone}. «Горячие» рецепты требуют топки снизу.',
         'The Alchemy Station goes into a Heat Stack: the {i_tek_alchemy} Alchemy theory (@research), 2 {i_lecit_bar}, 2 {i_glass_drop} and 50 {i_mat_stone}. "Hot" recipes need a hearth below.'))
    b.p(('Покладіть у станцію порожні банки {i_jar} чи скло {i_glass_drop}: вона тримає їх про запас. Інгредієнт беріть у руку або кладіть у станцію.',
         'Положите в станцию пустые банки {i_jar} или стекло {i_glass_drop}: она держит их про запас. Ингредиент берите в руку или кладите в станцию.',
         'Put empty jars {i_jar} or glass {i_glass_drop} into the station; it keeps them in stock. Hold the ingredient or store it in the station.'))
    b.table((('Отримуєте', 'Получаете', 'You get'), ('З чого', 'Из чего', 'From'), ('Банки', 'Банки', 'Jars'), ('Жар', 'Жар', 'Heat')), (
        ('{i_blood_jar} Blood', '{i_steak}', '1', '—'),
        ('3 × {i_blood_jar} Blood', ('{c_chicken} мертва курка', '{c_chicken} мёртвая курица', '{c_chicken} a dead chicken'), '3', '✔'),
        ('{i_oil_jar} Oil', '{c_fishy}', '1', '—'),
        ('{i_dye_jar} Dye', '{i_flower_bundle}', '1', '—'),
        ('{i_ectoplasm_jar} Ectoplasm', '{i_loose_ectoplasm}', '1', '—'),
        ('{i_wisp_jar} Wisp', '{c_wisp}', '1', '—'),
        ('2 × {i_life_oil_jar} Life oil', '{i_oil_jar} + {i_wisp_jar}', '—', '✔'),
        ('{i_ectoplasma_jar} Ectoplasma', '{i_ectoplasm_jar}', '—', '✔'),
        ('{i_mat_fizz} Fizz Powder', '10 {i_mat_dirt} + 10 {i_mat_sand}', '—', '—'),
        ('{c_landfish} LandFish', ('курка в клітці з одного боку, вогник — з другого, {c_fishy} у станції', 'курица в клетке с одной стороны, огонёк — с другой, {c_fishy} в станции', 'a caged chicken on one side, a caged wisp on the other, a {c_fishy} in the station'), '—', '—'),
    ))
    b.h(('Клітки', 'Клетки', 'Cages'))
    b.p(('Клітка збоку станції тримає курку або вогника. Раз на хвилину заберіть із неї банку крові чи банку вогника: витрачається одна банка зі станції, тварина лишається жива.',
         'Клетка сбоку станции держит курицу или огонька. Раз в минуту забирайте из неё банку крови или банку огонька: тратится одна банка из станции, животное остаётся живым.',
         'A cage beside the station holds a chicken or a wisp. Once a minute collect a blood jar or wisp jar from it; one stored jar is used and the creature lives.'))
    b.h('LandFish')
    b.p(('Сухопутна риба кожні 5 хвилин дає слабкий самоцвіт {i_weak_gem}, ще один лишає після смерті. Сісти на неї можуть лише тіла з тулубом феї чи гобліна, яких у грі немає. Кажани вважають її здобиччю.',
         'Сухопутная рыба каждые 5 минут даёт слабый самоцвет {i_weak_gem}, ещё один оставляет после смерти. Сесть на неё могут лишь тела с туловищем феи или гоблина, которых в игре нет. Летучие мыши считают её добычей.',
         'The landfish drops a weak gem {i_weak_gem} every 5 minutes and one more when it dies. Only fairy or goblin torsos can ride it, and no such body exists in the game. Bats hunt it.'))


@page('anvil', ('Ковадло', 'Наковальня', 'Anvil'), ('Що кують із кожного злитка', 'Что куют из каждого слитка', 'What each bar can be forged into'))
def anvil(b):
    b.p(('{b_anvil} Покладіть злиток («Place Item»), виберіть виріб («Smith») і бийте по ковадлу молотом, доки смужка не заповниться. Молот має завдавати щонайменше 1.',
         '{b_anvil} Положите слиток («Place Item»), выберите изделие («Smith») и бейте по наковальне молотом, пока полоска не заполнится. Молот должен наносить хотя бы 1.',
         '{b_anvil} Put a bar on it ("Place Item"), choose the product ("Smith") and strike with a hammer until the bar fills. The hammer must deal at least 1.'))
    b.table((('Виріб', 'Изделие', 'Product'), '{i_metal_bar} Metal', '{i_gold_bar} Gold', '{i_metal_bar_large} Large', ('Інше', 'Другое', 'Other')), (
        ('Pick', '{i_metal_pick}', '{i_gold_pick}', '{i_metal_spade}', '—'),
        ('Axe', '{i_metal_axe}', '{i_gold_axe}', '—', '—'),
        ('Hammer', '{i_metal_hammer}', '{i_gold_hammer}', '—', '—'),
        ('Knife', '{i_metal_knife}', '—', '—', '{i_metal_drop_dirty} → {i_dirty_knife}'),
        ('Sword', '{i_metal_sword}', '{i_gold_sword}', '—', '{i_dark_pearl} → {i_dark_sword}'),
        ('Blade', '{i_metal_blade}', '{i_gold_blade}', '—', '—'),
        ('Shield', '{i_metal_shield}', '—', '—', '—'),
        ('Armour ({i_tek_armour})', '{i_metal_armour}', '{i_gold_armour}', '—', '—'),
        ('Helmet ({i_tek_armour})', '{i_metal_hat}', '—', '—', '—'),
        ('Polearm', '{i_pike}', '—', '{i_halberd}', '—'),
        (('Torso (тулуб конструкта)', 'Torso (туловище конструкта)', 'Torso (for a construct)'), '—', ('золотий тулуб', 'золотое туловище', 'gold torso'), ('металевий тулуб', 'металлическое туловище', 'metal torso'), '—'),
        ('Split', '—', '—', '2 × {i_metal_bar}', '—'),
        ('Warhammer', '{i_metal_warhammer}', '{i_gold_warhammer}', '—', '{i_log} → {i_wooden_warhammer}, {i_duram_bar} → {i_duram_warhammer}'),
    ))
    b.note(('Замість ударів ковадло можна гріти топкою знизу: робота йде сама. Armour Tek потрібна лише для обладунків і шоломів.',
            'Вместо ударов наковальню можно греть топкой снизу: работа идёт сама. Armour Tek нужна только для доспехов и шлемов.',
            'Instead of hammering you can heat the anvil from a hearth below and the work does itself. Armour Tek is needed only for armour and helmets.'))


@page('blocks', ('Блоки, двері, пастки', 'Блоки, двери, ловушки', 'Blocks, doors, traps'), ('Меню молота: ціни та рівні', 'Меню молота: цены и уровни', 'The hammer menu: prices and tiers'),
      ('Блоки', 'Блоки', 'Blocks'))
def blocks(b):
    wood = ('киянка', 'киянка', 'mallet')
    stone = ('кам\'яний молот', 'каменный молот', 'stone hammer')
    metal_ = ('металевий молот', 'металлический молот', 'metal hammer')
    b.table((('Блок', 'Блок', 'Block'), ('Ціна', 'Цена', 'Cost'), ('Мінімальний молот', 'Минимальный молот', 'Lowest hammer')), (
        ('{t_wood_block} Wood Block', '5 ' + W, wood), ('{t_back_wood_block} Back Wood Wall', '2 ' + W, wood),
        ('Wooden Platform', '5 ' + W, wood), (('Door / драбина', 'Door / лестница', 'Door / Ladder'), '10 ' + W, wood),
        ('{t_ground_block} Dirt Block', '1 {i_mat_dirt}', wood), ('{t_gold_pile} Gold Pile', '1 {i_gold_bar}', wood),
        ('{t_stone_block} Stone Block', '10 ' + S, stone), ('{t_back_stone_block} Back Stone Wall', '2 ' + S, stone),
        ('Spikes', '30 ' + S, stone), ('Metal Door', '1 {i_metal_bar}', stone),
        ('{t_metal_block} Metal Block', '1 {i_metal_bar}', metal_), ('{t_metal_back} Back Metal Wall', '1 {i_metal_bar}', metal_),
        ('{t_metal_panel} Back Metal Panel', '1 {i_metal_bar}', metal_), ('{t_gold_brick} Gold Block', '1 {i_gold_bar}', metal_),
        ('{t_glass_back} {t_red_glass_back} {t_green_glass_back} {t_blue_glass_back} {t_yellow_glass_back} Glass Walls', '1 {i_glass_drop}', metal_),
    ))
    b.ul(('Шипи на камені ховаються й вискакують лише під ворогом.', 'Шипы на камне прячутся и выскакивают только под врагом.', 'Spikes set on stone hide and spring only under enemies.'),
         ('Золоті блоки й купи повертають золото, якщо їх розбити.', 'Золотые блоки и кучи возвращают золото, если их разбить.', 'Gold blocks and piles give the gold back when broken.'),
         ('Дерево біля води гниє, камінь поруч із рослинами заростає мохом (світло це спиняє).', 'Дерево у воды гниёт, камень рядом с растениями зарастает мхом (свет это останавливает).',
          'Wood rots next to water; stone near plants grows moss (light stops it).'))
    b.note(('Двері, дерев\'яні й металеві, тримаються за тверду опору в торця чи збоку й падають, коли її не лишається. Вони не пропускають воду.',
            'Двери, деревянные и металлические, держатся за твёрдую опору у торца или сбоку и падают, когда её не остаётся. Они не пропускают воду.',
            'Doors, wooden and metal, hold on to a solid block at an end or a side and fall when none is left. They also hold back water.'))

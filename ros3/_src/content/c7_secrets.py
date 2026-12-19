@page('altar', ('Вівтар', 'Алтарь', 'Altar'), ('Вісім видів, жертви та переходи', 'Восемь видов, жертвы и переходы', 'Eight kinds, sacrifices and travel'))
def altar(b):
    b.p(('Вівтар (100 каменю) — це ще й операційний стіл. Звичайний вівтар можна <b>один раз</b> наситити, і він назавжди стане одним із семи видів. На кожному вівтарі є кнопка «Set spawn point»: наступне нове життя почнеться на ньому (навіть якщо місце захаращене); знищений вівтар вибір скасовує.',
         'Алтарь (100 камня) — это ещё и операционный стол. Обычный алтарь можно <b>один раз</b> насытить, и он навсегда станет одним из семи видов. На каждом алтаре есть кнопка «Set spawn point»: следующая новая жизнь начнётся на нём (даже если место загромождено); разрушенный алтарь отменяет выбор.',
         'An altar (100 stone) is also an operating table. A plain altar can be infused <b>once</b> and becomes one of seven kinds for good. Every altar has a "Set spawn point" button: your next fresh life appears on it (even if the spot is obstructed); when it is destroyed, the choice is lost.'))
    b.table((('Вид', 'Вид', 'Kind'), ('Чим наситити', 'Чем насытить', 'Infuse with'), ('Що дає', 'Что даёт', 'What it does')), (
        ('{altar_plain} Plain', '—', ('операції', 'операции', 'surgery')),
        ('{altar_flow} Flow', '{i_tek_air} Air', ('дії в коді немає', 'действия в коде нет', 'no effect in the code')),
        ('{altar_nature} Nature', '{i_tek_flora} Flora / {i_tek_wood} Wood', ('збирає есенцію рослин і віддає по 20 тому, хто лежить', 'собирает эссенцию растений и отдаёт по 20 лежащему', 'gathers plant essence and gives up to 20 to whoever lies on it')),
        ('{altar_light} Light', '{i_tek_gold} Gold / {i_gold_bar}', ('куля світла, перельоти, золота істота', 'шар света, перелёты, золотое существо', 'a light orb, travel, the golden being')),
        ('{altar_blood} Blood', '{i_tek_blood} / {i_heart} / {i_flesh_limb}', ('жертви → краплі крові', 'жертвы → капли крови', 'sacrifice → drops of blood')),
        ('{altar_life} Life', '{i_tek_life} / {c_wisp} / {i_wisp_jar}', ('поруч із Деревом життя тримає до 8 вогників', 'рядом с Деревом жизни держит до 8 огоньков', 'near a Life Tree keeps up to 8 wisps')),
        ('{altar_death} Death', '{i_tek_death} / {i_rotten_limb}', ('трупи → краплі ектоплазми', 'трупы → капли эктоплазмы', 'corpses → drops of ectoplasm')),
        ('{altar_dark} Dark', '{i_tek_dark} / {i_dark_pearl}', ('жертви → темрява вам; переходи між темними вівтарями', 'жертвы → тьма вам; переходы между тёмными алтарями', 'sacrifice → darkness for you; travel between dark altars')),
    ))
    b.h(('Жертви', 'Жертвы', 'Sacrifices'))
    b.p(('Покладіть жертву на вівтар або тримайте в руках і натисніть «Sacrifice».', 'Положите жертву на алтарь или держите в руках и нажмите «Sacrifice».',
         'Lay the victim on the altar, or hold it, and press "Sacrifice".'))
    b.ul(('<b>Blood</b>: кінцівка {i_flesh_limb} — 10 крові; труп — його кров і по 10 за кожну живу частину.', '<b>Blood</b>: конечность {i_flesh_limb} — 10 крови; труп — его кровь и по 10 за каждую живую часть.',
          '<b>Blood</b>: a limb {i_flesh_limb} gives 10; a corpse gives its blood plus 10 per living part.'),
         ('<b>Death</b>: лише мертві.', '<b>Death</b>: только мёртвые.', '<b>Death</b>: the dead only.'),
         ('<b>Dark</b>: будь-хто, і живий теж.', '<b>Dark</b>: любой, и живой тоже.', '<b>Dark</b>: anyone, the living included.'))
    b.h(('Куля Light-вівтаря', 'Шар Light-алтаря', 'The Light altar orb'))
    b.ul(('До 1000 світла (сонце, Light Beam, промінь золотої істоти) і 1000 золота («Offer gold», +25 за злиток). Що більше золота, то швидше куля набирає й роздає світло (до ×5).',
          'До 1000 света (солнце, Light Beam, луч золотого существа) и 1000 золота («Offer gold», +25 за слиток). Чем больше золота, тем быстрее шар набирает и раздаёт свет (до ×5).',
          'Up to 1000 light (sun, Light Beam, the golden being\'s beam) and 1000 gold ("Offer gold", +25 per bar). More gold means faster charging and giving, up to ×5.'),
         ('Золоту кулю можна бити: випадають шматки золота {i_gold_drop}.', 'Золотой шар можно бить: выпадают куски золота {i_gold_drop}.', 'Strike a gold-filled orb and gold chunks {i_gold_drop} fall out.'),
         ('Куля світить і відганяє злих привидів.', 'Шар светит и отгоняет злых призраков.', 'The orb gives light and keeps evil ghosts away.'),
         ('Куля з 1000 золота + жива людина зі здатністю до світла, яка її торкнеться, = золота істота (@beings). Якщо в кулі менше 1000 світла, бракуюче (до 50) списується з вашого світла.',
          'Шар с 1000 золота + живой человек со способностью к свету, коснувшийся его, = золотое существо (@beings). Если в шаре меньше 1000 света, недостающее (до 50) списывается с вашего света.',
          'An orb with 1000 gold touched by a living human with the light ability makes a golden being (@beings). If the orb holds less than 1000 light, the missing part (up to 50) is taken from your own light.'))
    b.h(('Переходи', 'Переходы', 'Travel'))
    b.p(('Між вівтарями Light (50 світла з кулі) або Dark (10 вашої темряви): кнопка «Travel», до будь-якого вівтаря того самого виду.',
         'Между алтарями Light (50 света из шара) или Dark (10 вашей тьмы): кнопка «Travel», к любому алтарю того же вида.',
         'Between Light altars (50 light from the orb) or Dark altars (10 of your darkness): press "Travel" to any altar of the same kind.'))


@page('research', ('Дослідження й технології', 'Исследования и технологии', 'Research and technology'),
      ('Нотатки з предметів і всі теорії', 'Заметки из предметов и все теории', 'Notes from items and every theory'), ('Дослідження', 'Исследования', 'Research'))
def research(b):
    b.p(('{b_research} <b>Research Desk</b> — модуль біля полиці за курячу шкіру {i_chicken_leather}.',
         '{b_research} <b>Research Desk</b> — модуль у полки за куриную кожу {i_chicken_leather}.',
         '{b_research} The <b>Research Desk</b> is a shelf module bought with chicken leather {i_chicken_leather}.'))
    b.ol(('Тримайте предмет і натисніть «Disassemble and write notes»: предмет зникає, ви отримуєте нотатки. Кожен предмет — раз за життя.',
          'Держите предмет и нажмите «Disassemble and write notes»: предмет исчезает, вы получаете заметки. Каждый предмет — раз за жизнь.',
          'Hold an item and press "Disassemble and write notes": it is destroyed and you get notes. Each subject once per life.'),
         ('Тримаючи нотатку, натисніть «Add note to theory» (2–4 нотатки).', 'Держа заметку, нажмите «Add note to theory» (2–4 заметки).', 'Holding a note, press "Add note to theory" (2 to 4 notes).'),
         ('«Check current theory» → «Test theory». Самі нотатки мають бути в інвентарі, в руках чи на полиці поруч; вдала теорія їх витрачає.',
          '«Check current theory» → «Test theory». Сами заметки должны быть в инвентаре, в руках или на полке рядом; удачная теория их тратит.',
          '"Check current theory" → "Test theory". The notes must be in your pack, hands or a shelf nearby; a working theory consumes them.'))
    b.h(('Теорії', 'Теории', 'Theories'))
    b.table((('Нотатки', 'Заметки', 'Notes'), ('Результат', 'Результат', 'Result'), ('Навіщо', 'Зачем', 'Used for')), (
        ('{i_tek_flora} Flora + {i_tek_blood} Anatomy', '{i_tek_food} Food', ('друга нотатка для Ekonomy', 'вторая заметка для Ekonomy', 'the second note for Ekonomy')),
        (('{i_tek_water} Water + Fire + Stone + Air', '{i_tek_water} Water + Fire + Stone + Air', '{i_tek_water} Water + Fire + Stone + Air'), '{i_tek_alchemy} Alchemy', ('алхімічна станція (@alchemy)', 'алхимическая станция (@alchemy)', 'the alchemy station (@alchemy)')),
        ('{i_tek_flora} Flora + {i_tek_flora} Flora', '{i_tek_wood} Wood', ('вівтар Nature; теорії', 'алтарь Nature; теории', 'Nature altar; theories')),
        ('{i_tek_flora} Flora + {i_tek_air} Air', '{i_tek_cloth} Cloth', ('теорії', 'теории', 'theories')),
        ('{i_tek_flora} Flora + {i_tek_stone} Stone', '{i_tek_volatiles} Volatiles', ('поки ні для чого', 'пока ни для чего', 'no use yet')),
        ('{i_tek_gold} Gold + {i_tek_stone} Stone', '{i_tek_metal} Metal', ('теорії', 'теории', 'theories')),
        ('{i_tek_stone} Stone + {i_tek_wood} Wood', '{i_tek_grand_masonry} Grand Masonry', ('кам\'яний молот і лопата', 'каменный молот и лопата', 'stone hammer and spade')),
        ('{i_tek_metal} Metal + {i_tek_cloth} Cloth', '{i_tek_armour} Armour', ('обладунки й шоломи на ковадлі', 'доспехи и шлемы на наковальне', 'armour and helmets on the anvil')),
        ('{i_tek_metal} Metal + {i_tek_blood} Anatomy', '{i_tek_surgery} Surgery', ('операції без втрат', 'операции без потерь', 'surgery without harm')),
        (('{i_tek_gold} Gold + Cloth або Food', '{i_tek_gold} Gold + Cloth или Food', '{i_tek_gold} Gold + Cloth or Food'), '{i_tek_economy} Ekonomy', ('поки ні для чого', 'пока ни для чего', 'no use yet')),
        (('{i_tek_fire_skrap} Fire + Stone або Metal', '{i_tek_fire_skrap} Fire + Stone или Metal', '{i_tek_fire_skrap} Fire + Stone or Metal'), '{i_tek_smithing} Smithing', ('збудувати ковадло', 'построить наковальню', 'building the anvil')),
    ))
    b.note(('Друга нотатка для Ekonomy та Smithing випадкова, але стала для кожного стола: не вийшло з однією — спробуйте іншу.',
            'Вторая заметка для Ekonomy и Smithing случайна, но постоянна для каждого стола: не вышло с одной — попробуйте другую.',
            'The second note for Ekonomy and Smithing is random but fixed for each desk: if one fails, try the other.'))
    b.h(('Що з чого розбирається', 'Что из чего разбирается', 'What each item teaches'))
    head = (('Предмет', 'Предмет', 'Item'), ('Нотатки', 'Заметки', 'Notes'))
    b.table((('Предмет', 'Предмет', 'Item'), ('Нотатки', 'Заметки', 'Notes')), (
        (('{i_stick} Палиця, дерево {i_mat_wood}, стріли, киянка', '{i_stick} Палка, дерево {i_mat_wood}, стрелы, киянка', '{i_stick} Stick, wood {i_mat_wood}, arrows, mallet'), 'Wood'),
        ('{i_log} Log', 'Flora + Wood'),
        (('Насіння, {i_flower_bundle} квіти, кущі, трави, гриби, колосся, волокно', 'Семена, {i_flower_bundle} цветы, кусты, травы, грибы, колосья, волокно', 'Seeds, {i_flower_bundle} flowers, bushes, herbs, mushrooms, grain, fibre'), 'Flora'),
        (('{c_chicken} Курка', '{c_chicken} Курица', '{c_chicken} Chicken'), 'Anatomy + Air'),
        (('{c_fishy} Риба', '{c_fishy} Рыба', '{c_fishy} Fish'), 'Anatomy + Water'),
        (('труп', 'труп', 'a corpse'), 'Anatomy ×2'),
        (('{i_heart} Серце, {i_steak} стейк, яйце, шкіра, кінцівка', '{i_heart} Сердце, {i_steak} стейк, яйцо, кожа, конечность', '{i_heart} Heart, {i_steak} steak, egg, leather, limb'), 'Anatomy'),
        (('Страви', 'Блюда', 'Cooked food'), 'Food'),
        (('{i_mat_stone} Камінь, земля, пісок', '{i_mat_stone} Камень, земля, песок', '{i_mat_stone} Stone, dirt, sand'), 'Stone'),
        (('Скло {i_glass_drop}', 'Стекло {i_glass_drop}', 'Glass {i_glass_drop}'), 'Stone + Fire'),
        (('Металева руда {i_metal_ore}', 'Металлическая руда {i_metal_ore}', 'Metal ore {i_metal_ore}'), 'Stone + Metal'),
        (('Металеві речі, {i_lecit_bar}, {i_duram_bar}, кулі', 'Металлические вещи, {i_lecit_bar}, {i_duram_bar}, пули', 'Metal things, {i_lecit_bar}, {i_duram_bar}, bullets'), 'Metal'),
        (('Золото, золоті речі, монети', 'Золото, золотые вещи, монеты', 'Gold, gold things, coins'), 'Gold'),
        (('Тканина, одяг', 'Ткань, одежда', 'Cloth and clothing'), 'Cloth'),
        ('{i_lantern} Lantern, {i_torch} Torch', 'Fire'),
        (('{i_dark_pearl} Перлина, темна зброя', '{i_dark_pearl} Жемчужина, тёмное оружие', '{i_dark_pearl} Pearl, dark weapons'), 'Dark'),
        (('{c_wisp} Вогник, банка вогника, life oil', '{c_wisp} Огонёк, банка огонька, life oil', '{c_wisp} Wisp, wisp jar, life oil'), 'Life'),
        (('Ектоплазма, {i_rotten_limb} гнила кінцівка', 'Эктоплазма, {i_rotten_limb} гнилая конечность', 'Ectoplasm, {i_rotten_limb} rotten limb'), 'Death'),
        ('{i_bucket} Bucket', 'Water + Wood'),
        ('{i_sponge} Sponge', 'Water + Cloth'),
        ('{i_mat_fizz} Fizz Powder', 'Volatiles'),
    ))
    b.p(('Кожен посох і оберіг теж щось розповідає — зазвичай про свою школу.', 'Каждый посох и оберег тоже что-то рассказывает — обычно о своей школе.',
         'Every staff and ward teaches something too, usually about its own school.'))
    b.note(('Ще шість нотаток беруться не з предметів, а з пережитого: @books.', 'Ещё шесть заметок берутся не из предметов, а из пережитого: @books.',
            'Six more notes come from experiences rather than items: @books.'))


@page('sources', ('Звідки все береться', 'Откуда всё берётся', 'Where everything comes from'),
      ('Ресурси, руди та матеріали', 'Ресурсы, руды и материалы', 'Resources, ores and materials'), ('Ресурси', 'Ресурсы', 'Resources'))
def sources(b):
    b.table((('Ресурс', 'Ресурс', 'Resource'), ('Звідки', 'Откуда', 'Source'), ('Куди', 'Куда', 'Used for')), (
        ('{i_stick} {i_log}', ('дерева, кущі', 'деревья, кусты', 'trees'), ('крафт, паливо', 'крафт, топливо', 'crafting, fuel')),
        ('{i_mat_wood} Wood', ('колоди, дерев\'яні блоки', 'брёвна, деревянные блоки', 'logs, wooden blocks'), ('будівництво', 'стройка', 'building')),
        ('{i_mat_stone} Stone', ('породу довбають кайлом, лопатою чи палицею', 'породу долбят киркой, лопатой или палкой', 'break rock with a pick, spade or stick'), ('будівництво', 'стройка', 'building')),
        ('{i_metal_ore} Metal ore', ('1 з 16 блоків породи', '1 из 16 блоков породы', '1 in 16 rock blocks'), '@metal'),
        ('{i_gold_ore} Gold ore', ('золоті блоки; половина руди благословенна (сяє)', 'золотые блоки; половина руды благословенна (светится)', 'gold blocks; half of the ore is blessed and glows'), '@metal'),
        ('{i_weak_gem} {i_gem}', ('знищені золоті блоки', 'разрушенные золотые блоки', 'destroyed gold blocks'), '@enchants'),
        ('{i_mat_dirt} Dirt', ('копання ґрунту', 'копание грунта', 'digging soil'), ('пісок (Wash Basin), Fizz (@alchemy)', 'песок (Wash Basin), Fizz (@alchemy)', 'sand (Wash Basin), Fizz (@alchemy)')),
        ('{i_mat_sand} Sand', ('лопатою з пустельного ґрунту або промити ґрунт у Wash Basin (@build)', 'лопатой из пустынной почвы или промыть землю в Wash Basin (@build)', 'spade on desert soil, or wash dirt in a Wash Basin (@build)'), ('скло', 'стекло', 'glass')),
        ('{i_fibre} Fibre', ('кущі, плющ', 'кусты, плющ', 'bushes, ivy'), ('лук, тканина', 'лук, ткань', 'bow, cloth')),
        ('{i_cloth} Cloth', ('Loom', 'Loom', 'Loom'), ('одяг, ліжко, бинт', 'одежда, кровать, бинт', 'clothes, bed, bandage')),
        ('{i_heart} Heart', ('вийняти з тіла на операції', 'вынуть из тела на операции', 'surgery'), ('посох крові, оберіг, вівтар', 'посох крови, оберег, алтарь', 'blood staff, ward, altar')),
        ('{i_seed} Seed', ('дерева; кухонний Seedmaker', 'деревья; кухонный Seedmaker', 'trees; the kitchen Seedmaker'), ('посадка', 'посадка', 'planting')),
        ('{i_weak_gem} Weak gem', ('золоті блоки, LandFish (@alchemy)', 'золотые блоки, LandFish (@alchemy)', 'gold blocks, the landfish (@alchemy)'), ('зачарування, Duram', 'зачарования, Duram', 'enchants, Duram')),
        ('{i_lecit_bar} Lecit', ('горно або злиття металу й золота', 'горн или слияние металла и золота', 'the smelter, or pouring metal into gold'), ('алхімічна станція', 'алхимическая станция', 'the alchemy station')),
        ('{i_duram_bar} Duram', ('слабкий самоцвіт у рідкий метал', 'слабый самоцвет в жидкий металл', 'a weak gem in molten metal'), ('Duram Warhammer', 'Duram Warhammer', 'Duram Warhammer')),
        ('{i_mat_arrows} Arrows', ('лучники Корони (@crown)', 'лучники Короны (@crown)', 'Crown archers (@crown)'), ('лук', 'лук', 'the bow')),
        ('{i_loose_ectoplasm} Ectoplasm', ('лілії, зниклі привиди', 'лилии, исчезнувшие призраки', 'lilies, faded ghosts'), '@jars'),
        ('{c_wisp} Wisp', ('Дерево життя, зрідка інші дерева', 'Дерево жизни, изредка другие деревья', 'the Life Tree, rarely other trees'), '@jars'),
        ('{i_dark_pearl} Pearl', ('@dark, істота темряви', '@dark, существо тьмы', '@dark, the dark being'), ('посох, оберіг, вівтар; з\'їсти — +80–90 темряви', 'посох, оберег, алтарь; съесть — +80–90 тьмы', 'staff, ward, altar; eat it for +80–90 darkness')),
        ('{i_coin} Coin', ('крамниць немає, монети не потрібні', 'лавок нет, монеты не нужны', 'there is no shop, so coins are useless'), '—'),
    ))


@page('jars', ('Банки', 'Банки', 'Jars'), ('Що набирати, що пити, чим фарбувати', 'Что набирать, что пить, чем красить', 'What to bottle, drink and dye with'))
def jars(b):
    b.p(('Порожня банка {i_jar} робиться на столі зі скла. Тримаючи банку, підійдіть до інгредієнта (або з інгредієнтом у руках — до банки) й натисніть «Fill jar» / «Bottle».',
         'Пустая банка {i_jar} делается на столе из стекла. Держа банку, подойдите к ингредиенту (или с ингредиентом в руках — к банке) и нажмите «Fill jar» / «Bottle».',
         'An empty jar {i_jar} is made of glass at a table. Holding it near an ingredient (or holding the ingredient near the jar), press "Fill jar" or "Bottle".'))
    b.table((('Банка', 'Банка', 'Jar'), ('З чого', 'Из чего', 'Made from'), ('Випити', 'Выпить', 'Drinking it')), (
        ('{i_blood_jar} Blood', ('мертва курка', 'мёртвая курица', 'a dead chicken'), ('+10 крові, м’ясо 10; залежність', '+10 крови, мясо 10; зависимость', '+10 blood, meat 10; addictive')),
        ('{i_oil_jar} Oil', ('риба', 'рыба', 'a fish'), ('їжа (м\'ясо й крохмаль по 15); потрібна для страв', 'еда (мясо и крахмал по 15); нужна для блюд', 'food (15 meat, 15 starch); used in cooking')),
        ('{i_wisp_jar} Wisp', ('вогник', 'огонёк', 'a wisp'), ('+5 життя і 2.5 шкоди', '+5 жизни и 2.5 урона', '+5 life and 2.5 damage')),
        ('{i_life_oil_jar} Life oil', ('змішати {i_oil_jar} і {i_wisp_jar} (дві банки)', 'смешать {i_oil_jar} и {i_wisp_jar} (две банки)', 'mix {i_oil_jar} with {i_wisp_jar} (two jars)'), ('+10 життя, м\'ясо 15', '+10 жизни, мясо 15', '+10 life, 15 meat')),
        ('{i_dye_jar} Dye', '{i_flower_bundle}', ('оглушує, +5 соку; фарбує тканину', 'оглушает, +5 сока; красит ткань', 'stuns, +5 sap; dyes cloth')),
        ('{i_ectoplasm_jar} Ectoplasm', ('крапля чи згусток ектоплазми', 'капля или сгусток эктоплазмы', 'a drop or lump of ectoplasm'), ('оглушує', 'оглушает', 'stuns you')),
        ('{i_ectoplasma_jar} Ectoplasma', ('{i_ectoplasm_jar} кинути в багаття', '{i_ectoplasm_jar} бросить в костёр', 'drop {i_ectoplasm_jar} into a campfire'), ('+10 ектоплазми', '+10 эктоплазмы', '+10 ectoplasm')),
    ))
    b.note(('Випита банка крові дає натхнення «Blood» (@books). Фарбувати: банка з барвником у світі, тканина чи одяг у руках, «Dye cloth».',
            'Выпитая банка крови даёт вдохновение «Blood» (@books). Красить: банка с краской, ткань или одежда в руках, «Dye cloth».',
            'A jar of blood grants the "Blood" inspiration (@books). To dye, hold cloth near a dye jar and press "Dye cloth".'))
    b.note(('Банки можна наповнювати й партіями на Alchemy Station, там же — гарячі рецепти: @alchemy.',
            'Банки можно наполнять и партиями на Alchemy Station, там же — горячие рецепты: @alchemy.',
            'An Alchemy Station fills jars from stock and has hot recipes too: @alchemy.'))

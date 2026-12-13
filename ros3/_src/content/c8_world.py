@page('world', ('Карти, час і погода', 'Карты, время и погода', 'Maps, time and weather'), ('Ротація, доба, дощ, голосування', 'Ротация, сутки, дождь, голосования', 'Rotation, day cycle, rain, votes'),
      ('Карти й час', 'Карты и время', 'Maps and time'))
def world(b):
    b.h(('Ротація', 'Ротация', 'Rotation'))
    b.table((('Карта', 'Карта', 'Map'), ('Руїни', 'Руины', 'Ruins'), ('Меморіальні камені', 'Мемориальные камни', 'Memorial stones')), (
        (('Згенерована (600×150, печери й руїни стін)', 'Сгенерированная (600×150, пещеры и остатки стен)', 'Generated (600×150, caves and wall ruins)'), 0, 0),
        ('Clambering Isles', 3, 1), ('Ancient Secrets', 11, 1), ('Old Tower', 5, 1), ('New World', 3, 3), ('TFlippy Barrens', 1, 1),
    ))
    b.p(('Згенерована карта трапляється через раз. Після кінця раунду 30 с триває голосування за одну з трьох карт.',
         'Сгенерированная карта выпадает через раз. После конца раунда 30 с идёт голосование за одну из трёх карт.',
         'The generated map comes up every other time. When a round ends there is a 30 s vote between three maps.'))
    b.note(('Перемоги в режимі немає: раунд закінчують голосуванням «Next Map» (не частіше ніж раз на 30 хвилин) або адмін.',
            'Победы в режиме нет: раунд заканчивают голосованием «Next Map» (не чаще раза в 30 минут) или админ.',
            'The mode has no victory condition: a round ends with a "Next Map" vote (at most every 30 minutes) or by an admin.'))
    b.h(('Доба', 'Сутки', 'Day cycle'))
    b.ul(('Доба триває 24 хвилини: ігрова година — одна реальна хвилина. Старт раунду — полудень, годинник у кутку.',
          'Сутки длятся 24 минуты: игровой час — одна реальная минута. Старт раунда — полдень, часы в углу.',
          'A day lasts 24 minutes, one game hour per real minute. Rounds start at noon; the clock is in the corner.'),
         ('Ніч 21:00–05:00. Світло Light-вівтаря набирається лише вдень.', 'Ночь 21:00–05:00. Свет Light-алтаря копится только днём.', 'Night runs 21:00–05:00. The Light altar only charges by day.'))
    b.h(('Погода й природа', 'Погода и природа', 'Weather and nature'))
    b.ul(('Дощ трапляється зрідка: охолоджує тих, хто під небом, і вчетверо пришвидшує заростання.', 'Дождь идёт изредка: охлаждает тех, кто под небом, и вчетверо ускоряет зарастание.',
          'Rain is rare: it cools anyone under open sky and makes growth four times faster.'),
         ('Біля води земля заростає травою, кущами, деревами й квітами; без води — пересихає.', 'У воды земля зарастает травой, кустами, деревьями и цветами; без воды — пересыхает.',
          'Land near water overgrows with grass, bushes, trees and flowers; without water it dries out.'),
         ('Кури та бізон з\'являються знову, коли їх мало.', 'Куры и бизон появляются снова, когда их мало.', 'Chickens and a bison respawn when they run low.'))


@page('plants', ('Рослини та дерева', 'Растения и деревья', 'Plants and trees'), ('Що росте і навіщо', 'Что растёт и зачем', 'What grows and why'),
      ('Рослини', 'Растения', 'Plants'))
def plants(b):
    b.table((('Рослина', 'Растение', 'Plant'), ('Дає', 'Даёт', 'Gives')), (
        (('Дерева (сосна, кущисте, велике)', 'Деревья (сосна, кустистое, большое)', 'Trees (pine, bushy, large)'), ('{i_log} колоди, {i_stick} палиці, {i_seed} насіння', '{i_log} брёвна, {i_stick} палки, {i_seed} семена', 'logs {i_log}, sticks {i_stick}, seeds {i_seed}')),
        (('Дерево життя', 'Дерево жизни', 'Life Tree'), ('накопичує до 1000 життя, народжує вогників {c_wisp}', 'копит до 1000 жизни, рождает огоньков {c_wisp}', 'stores up to 1000 life and breeds wisps {c_wisp}')),
        (('Кущ і великий кущ', 'Куст и большой куст', 'Bush and large bush'), ('{i_fibre} волокно', '{i_fibre} волокно', 'fibre {i_fibre}')),
        (('Квіти', 'Цветы', 'Flowers'), '{i_flower_bundle} Flower Bundle'),
        (('Лілія', 'Лилия', 'Lily'), ('випускає ектоплазму замість есенції', 'выпускает эктоплазму вместо эссенции', 'sheds ectoplasm instead of essence')),
        (('Колосся', 'Колосья', 'Grain plant'), '{i_grain} Grain'),
        (('Ягідна лоза', 'Ягодная лоза', 'Berry vine'), '{i_berry} Berry'),
        (('Гриби Denshy, Joomsh, Fizshrum', 'Грибы Denshy, Joomsh, Fizshrum', 'Denshy, Joomsh and Fizshrum mushrooms'), ('{i_denshy} {i_joomsh} їжа; ростуть у печерах, до 30 на карті', '{i_denshy} {i_joomsh} еда; растут в пещерах, до 30 на карте', 'food {i_denshy} {i_joomsh}; grow in caves, up to 30 per map')),
    ))
    b.p(('Живі рослини час від часу пускають <b>есенцію природи</b> — її видно лише з природним зором. Вона тече по ланцюжку рослин у вівтар Nature (@nature).',
         'Живые растения время от времени выпускают <b>эссенцию природы</b> — её видно лишь природным зрением. Она течёт по цепочке растений в алтарь Nature (@nature).',
         'Living plants release <b>nature essence</b> now and then, visible only with nature sight. It flows along a chain of plants into a Nature altar (@nature).'))


@page('animals', ('Тварини', 'Животные', 'Animals'), ('Здобич, верхова їзда, прикликані', 'Добыча, верховая езда, призванные', 'Prey, mounts and summons'))
def animals(b):
    b.figs(('c_chicken', ('Курка', 'Курица', 'Chicken')), ('c_fishy', ('Риба', 'Рыба', 'Fishy')), ('c_shark', ('Акула', 'Акула', 'Shark')),
           ('c_bison', ('Бізон', 'Бизон', 'Bison')), ('c_slime', 'Slime'), ('c_ent', 'Ent'))
    b.table((('Тварина', 'Животное', 'Animal'), ('Що дає', 'Что даёт', 'What for'), ('Особливість', 'Особенность', 'Notes')), (
        (('{c_chicken} Курка', '{c_chicken} Курица', '{c_chicken} Chicken'), ('яйця {i_egg}, стейк, шкіра, банка крові', 'яйца {i_egg}, стейк, кожа, банка крови', 'eggs {i_egg}, steak, leather, a jar of blood'), ('в руках сповільнює падіння; несеться поруч з іншою куркою', 'в руках замедляет падение; несётся рядом с другой курицей', 'slows your fall when held; lays next to another chicken')),
        (('{c_fishy} Риба', '{c_fishy} Рыба', '{c_fishy} Fishy'), ('їжа, олія {i_oil_jar}', 'еда, масло {i_oil_jar}', 'food, oil {i_oil_jar}'), ('росте і зрештою гине', 'растёт и в конце концов гибнет', 'grows and eventually dies')),
        (('{c_shark} Акула', '{c_shark} Акула', '{c_shark} Shark'), '—', ('лише у воді згенерованої карти', 'только в воде сгенерированной карты', 'in the generated map\'s water')),
        (('{c_bison} Бізон', '{c_bison} Бизон', '{c_bison} Bison'), ('стейки {i_steak} і 4 шкіри {i_bison_leather}', 'стейки {i_steak} и 4 шкуры {i_bison_leather}', 'steaks {i_steak} and 4 hides {i_bison_leather}'), ('можна їздити верхи', 'можно ездить верхом', 'can be ridden')),
        ('{c_slime} Slime', ('сік при дотику', 'сок при касании', 'sap on touch'), ('зливаються до розміру 8 й діляться від ударів', 'сливаются до размера 8 и делятся от ударов', 'merge up to size 8 and split when hurt')),
        ('{c_ent} Ent', ('+10 соку тим, хто поруч', '+10 сока тем, кто рядом', '+10 sap to those nearby'), ('кусає чужих; здоров\'я від кількості дерева', 'кусает чужих; здоровье от количества дерева', 'bites strangers; health depends on the wood used')),
    ))


@page('ghosts', ('Привиди та духи', 'Призраки и духи', 'Ghosts and spirits'), ('Що відбувається після смерті', 'Что происходит после смерти', 'What happens after death'),
      ('Привиди', 'Призраки', 'Ghosts'))
def ghosts(b):
    b.figs(('body_soul', ('Привид', 'Призрак', 'Ghost')), ('c_ghost_shard', ('Уламок', 'Осколок', 'Shard')), ('b_memorial_lit', ('Меморіал', 'Мемориал', 'Memorial')))
    b.h(('Ви — привид', 'Вы — призрак', 'You as a ghost'))
    b.ul(('Летите крізь стіни, невразливі для зброї; звичайні гравці вас не бачать.', 'Летаете сквозь стены, неуязвимы для оружия; обычные игроки вас не видят.', 'You fly through walls, weapons cannot hurt you, ordinary players do not see you.'),
         ('Не тиснете кнопок і тримаєте лише речі з ектоплазмовим насиченням.', 'Не жмёте кнопки и держите только вещи с эктоплазмовым насыщением.', 'You press no world buttons and can only hold ectoplasm-infused things.'),
         ('Говорите «по-ектоплазмовому»: чують лише привиди та ті, хто має духовний зір (він же пише привидам повідомленням, що починається з «s »).',
          'Говорите «по-эктоплазменному»: слышат лишь призраки и обладающие духовным зрением (они отвечают сообщением, начинающимся с «s »).',
          'Your chat is spectral: only ghosts and those with spirit sight hear it (they can answer by starting a message with "s ").'),
         ('Ектоплазма тане по 1 приблизно кожні 10 с. Скінчиться — з\'явитеся заново.', 'Эктоплазма тает по 1 примерно каждые 10 с. Кончится — появитесь заново.', 'Ectoplasm drains about 1 every 10 s. When it is gone you respawn.'))
    b.h(('Як повернутися', 'Как вернуться', 'Coming back'))
    b.ol(('При 50 ектоплазми відкриється Ethereal Possession (@spirit).', 'При 50 эктоплазмы откроется Ethereal Possession (@spirit).', 'At 50 ectoplasm you learn Ethereal Possession (@spirit).'),
         ('Підлетіть до тіла без господаря з цілим тулубом (хоч і до власного) й застосуйте.', 'Подлетите к телу без хозяина с целым туловищем (хоть и к своему) и примените.', 'Fly to an ownerless body with a sound torso, even your own, and use it.'),
         ('Напарник може вставити ваш уламок привида в тіло на операції.', 'Напарник может вставить ваш осколок призрака в тело на операции.', 'A partner can also sew your ghost shard into a body.'))
    b.p(('<b>Shard Self</b> {=ShardSelf} (для вільного духа) перетворює вас на уламок {c_ghost_shard} з усіма запасами; його носять, кладуть в осердя чи в тіло.',
         '<b>Shard Self</b> {=ShardSelf} (для свободного духа) превращает вас в осколок {c_ghost_shard} со всеми запасами; его носят, вкладывают в ядро или тело.',
         '<b>Shard Self</b> {=ShardSelf} (for a free spirit) turns you into a shard {c_ghost_shard} carrying your stores; it can be carried, put into a core or a body.'))
    b.h(('Інші способи не зникнути', 'Другие способы не исчезнуть', 'Other ways to persist'))
    b.ul(('Dim Redemption (@light) відпускає духа й дає життя тому, хто їх не має.', 'Dim Redemption (@light) отпускает духа и даёт жизнь тому, у кого их нет.', 'Dim Redemption (@light) releases a spirit and gives a life to a player who has none.'),
         ('Дух, що згас, іноді (1 з 20) відроджується істотою природи (@beings).', 'Угасший дух иногда (1 из 20) возрождается существом природы (@beings).', 'A faded spirit is sometimes (1 in 20) reborn as a nature being (@beings).'))


@page('beings', ('Великі істоти', 'Великие существа', 'Great beings'), ('Темрява, золото, природа', 'Тьма, золото, природа', 'Darkness, gold, nature'),
      ('Істоти', 'Существа', 'Beings'))
def beings(b):
    b.p(('Три особливі форми, якими стає сам гравець. Рук у них немає, спорядження теж.',
         'Три особые формы, которыми становится сам игрок. Рук у них нет, снаряжения тоже.',
         'Three special forms that a player turns into. They have no hands and wear nothing.'))
    b.h(('Істота темряви', 'Существо тьмы', 'The dark being'))
    b.figs(('c_dark_being', ''), ('i_dark_core', 'Dark Core'))
    b.ul(('Як стати: 1000 темряви, або взяти {i_dark_core} Dark Core і натиснути «Start the parade of darkness».', 'Как стать: 1000 тьмы, или взять {i_dark_core} Dark Core и нажать «Start the parade of darkness».',
          'Become it with 1000 darkness, or hold a Dark Core {i_dark_core} and press "Start the parade of darkness".'),
         ('Літає; у темряві й воді проходить крізь стіни. ЛКМ — кулі темряви, ПКМ — щупальце. Темрява лікує його й є його боєзапасом; світло з\'їдає.',
          'Летает; в темноте и воде проходит сквозь стены. ЛКМ — шары тьмы, ПКМ — щупальце. Тьма лечит его и служит боезапасом; свет съедает.',
          'It flies and passes through walls in the dark and in water. Left click throws orbs of darkness, right click a tendril. Darkness is its health and ammunition; light eats it.'),
         ('Кує для свити: перлину, темний меч і один на світ Shadow Blade.', 'Куёт для свиты: жемчужину, тёмный меч и один на мир Shadow Blade.', 'It forges pearls, dark swords and the one Shadow Blade for followers.'),
         ('Гинучи, залишає нове темне осердя.', 'Погибая, оставляет новое тёмное ядро.', 'When it dies it leaves a new dark core.'))
    b.h(('Золота істота', 'Золотое существо', 'The golden being'))
    b.figs(('c_golden_being', ''))
    b.ul(('Як стати: торкнутися повної кулі Light-вівтаря (@altar).', 'Как стать: коснуться полного шара Light-алтаря (@altar).', 'Touch a full Light altar orb (@altar) to become one.'),
         ('Світловий зір, потужність світлових заклять ×5, темрява на нього не діє. ЛКМ — довгий промінь, що палить темних і лікує інших.',
          'Световое зрение, мощь световых заклинаний ×5, тьма на него не действует. ЛКМ — длинный луч, жгущий тёмных и лечащий остальных.',
          'Light sight, light spells ×5, immune to darkness. Left click fires a long beam that sears the dark and heals the rest.'),
         ('Набирає світло з куль вівтарів поруч, перелітає до них, викликає Golden Fish.', 'Набирает свет из шаров алтарей рядом, перелетает к ним, призывает Golden Fish.', 'Draws light from nearby orbs, flies to them, summons Golden Fish.'))
    b.h(('Істота природи', 'Существо природы', 'The nature being'))
    b.figs(('c_nature_being', ''))
    b.ul(('Як стати: лише випадково, коли згасає привид (шанс 1 з 20, якщо на карті є рослини й такої істоти ще немає). Коштує одне життя.',
          'Как стать: только случайно, когда угасает призрак (шанс 1 из 20, если на карте есть растения и такого существа ещё нет). Стоит одну жизнь.',
          'Only by chance when a ghost fades (1 in 20, if the map has plants and no such being exists). It costs a life.'),
         ('Невидима для звичайних очей. Рухаючись, набирає «flow»; ЛКМ притягує ним предмети. Накладає природні закляття й Summon: Druid.',
          'Невидима обычному глазу. Двигаясь, набирает «flow»; ЛКМ притягивает им предметы. Колдует заклинания природы и Summon: Druid.',
          'Invisible to ordinary eyes. Moving gathers "flow", which pulls objects with left click. It casts nature spells and Summon: Druid.'))
    b.h(('Нічні духи', 'Ночные духи', 'Night spirits'))
    b.p(('У коді є злий дух, блукаючий привид і полтергейст {c_poltergeist}, але в цій версії їх нічого не створює.',
         'В коде есть злой дух, блуждающий призрак и полтергейст {c_poltergeist}, но в этой версии их ничто не создаёт.',
         'The code has an evil ghost, a passing ghost and a poltergeist {c_poltergeist}, but nothing in this version spawns them.'))


@page('unknown', ('Недосяжне й неперевірене', 'Недоступное и непроверенное', 'Unreachable and unverified'),
      ('Що є у файлах, але не в грі', 'Что есть в файлах, но не в игре', 'What is in the files but not in the game'), ('Недосяжне', 'Недоступное', 'Unreachable'))
def unknown(b):
    b.p(('Вікі складено з коду, у грі нічого не перевірялося. Нижче — те, чого, судячи з коду, у звичайному матчі не отримати.',
         'Вики составлена по коду, в игре ничего не проверялось. Ниже — то, чего, судя по коду, в обычном матче не получить.',
         'This wiki was written from the code; nothing was tested in game. Below is what, going by the code, a normal match never gives you.'))
    b.table((('Що', 'Что', 'What'), ('Чому', 'Почему', 'Why')), (
        ('{=AscendIcon} Ascend', ('не відкривається порогами; книгу може написати лише той, хто вже знає', 'не открывается порогами; книгу может написать лишь знающий', 'no threshold grants it, and only someone who knows it can write the book')),
        ('{=ImbueCorpse} Imbue: Corpse, {=GuardianSwitch} Guardian\'s Switch', ('перше вимагає «memories», яких ніхто не дає; друге — лише для прив\'язаного привида-канібала', 'первое требует «memories», которых никто не даёт; второе — только для привязанного призрака-каннибала', 'the first needs "memories" nothing grants; the second is only for a tethered cannibal ghost')),
        ('{=CorruptOrb} Persistant Orb, {=CorruptTendril} Tendrils of Pain, {i_dark_staff} Greater Dark Staff', ('нікому не видаються', 'никому не выдаются', 'granted to nobody')),
        (('Закляття Flow', 'Заклинания Flow', 'Flow spells'), ('їх немає; вівтар Flow нічого не робить', 'их нет; алтарь Flow ничего не делает', 'there are none; the Flow altar does nothing')),
        ('{body_fairy} {body_goblin} {body_gnome}', ('тіла без джерела', 'тела без источника', 'bodies with no source')),
        ('{i_mat_bullet} {i_lecit_bar} {i_duram_bar}', ('виплавляються, але нікуди не йдуть (лецит — лише на оберіг із крапель, яких горно не дає)', 'выплавляются, но никуда не идут', 'can be smelted but nothing uses them')),
        ('Volatiles, Ekonomy, Lecit, Duram, Mechanics, Minting', ('технології без застосування або без рецепта', 'технологии без применения или рецепта', 'tech with no use or no recipe')),
        ('{i_mat_arrows} {i_grapple} {i_drill} {i_pirate_hat}, Bucket', ('не крафтяться й не продаються, на картах ротації їх не знайдено', 'не крафтятся и не продаются, на картах ротации не найдены', 'neither crafted nor sold, and not found on rotation maps')),
        (('Метеорити', 'Метеориты', 'Meteors'), ('їхню появу вимкнено в коді погоди', 'их появление выключено в коде погоды', 'their spawning is commented out in the weather script')),
        (('Торговий пост, монети', 'Торговый пост, монеты', 'Trading post, coins'), ('на картах ротації посту немає', 'на картах ротации поста нет', 'no rotation map has a post')),
        (('Мана-жили та кристали', 'Мана-жилы и кристаллы', 'Mana deposits and crystals'), ('лише піксель карти, якого немає в ротації', 'только пиксель карты, которого нет в ротации', 'a map pixel no rotation map uses')),
        (('Конвеєр, підйомник, дроппер, авто-пила', 'Конвейер, подъёмник, дроппер, авто-пила', 'Conveyor, climber, dropper, auto-saw'), ('блоби є, меню будівництва їх не пропонує', 'блобы есть, меню стройки их не предлагает', 'the blobs exist but no menu builds them')),
        (('Класи будівельника, лицаря, лучника', 'Классы строителя, рыцаря, лучника', 'Builder, knight and archer classes'), ('залишки ванілі: усі гравці — «людина»', 'остатки ванили: все игроки — «человек»', 'vanilla leftovers: every player is a "humanoid"')),
    ))
    b.h(('Неперевірене', 'Непроверенное', 'Unverified'))
    b.ul(('Як саме голем зі штучною головою обирає, кого слухати: налаштування наказів у v5, схоже, не підключене.',
          'Как именно голем с искусственной головой выбирает, кого слушать: настройка приказов в v5, похоже, не подключена.',
          'How a golem with an artificial head picks whom to obey: the order settings seem not to be wired up in v5.'),
         ('Як «вжити» перлину темряви заради темряви, про що каже опис закляття: такого коду не знайдено.',
          'Как «употребить» жемчужину тьмы ради тьмы, о чём говорит описание заклинания: такого кода не найдено.',
          'How to consume a dark pearl for darkness, as the spell text says: no such code was found.'),
         ('Точні швидкості ударів і відчуття керування.', 'Точные скорости ударов и ощущения управления.', 'Exact attack speeds and the feel of the controls.'))

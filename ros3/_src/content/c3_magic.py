@page('magic', ('Як працює магія', 'Как работает магия', 'How magic works'),
      ('Ресурси тіла, відкриття заклять, сила', 'Ресурсы тела, открытие заклинаний, сила', 'Body resources, unlocking spells, power'),
      ('Магія', 'Магия', 'Magic'))
def magic(b):
    b.p(('Мани немає: кожна школа витрачає свій запас у тілі (0–1000). Запаси показані смужками на екрані, щойно ви навчилися їх відчувати.',
         'Маны нет: каждая школа тратит свой запас в теле (0–1000). Запасы показаны полосками на экране, как только вы научились их чувствовать.',
         'There is no mana: each school spends its own store in the body (0–1000). The bars appear on screen once you learn to sense them.'))
    b.table((('Школа', 'Школа', 'School'), ('Запас', 'Запас', 'Store'), ('Звідки береться', 'Откуда берётся', 'Where it comes from')),
            (('@soul', ('життя (душа)', 'жизнь (душа)', 'life (soul)'), ('є з народження; банки з вогниками', 'есть с рождения; банки с огоньками', 'you are born with it; wisp jars')),
             ('@spirit', ('ектоплазма', 'эктоплазма', 'ectoplasm'), ('смерть, банки, вівтар Death', 'смерть, банки, алтарь Death', 'death, jars, the Death altar')),
             ('@blood', ('кров', 'кровь', 'blood'), ('кров понад 100', 'кровь свыше 100', 'blood above 100')),
             ('@nature', ('природа', 'природа', 'nature'), ('есенція рослин, вівтар Nature', 'эссенция растений, алтарь Nature', 'plant essence, the Nature altar')),
             ('@heat', ('температура', 'температура', 'temperature'), ('тепло, витягнуте з вогню', 'тепло, вытянутое из огня', 'heat drawn out of fires')),
             ('@light', ('світло', 'свет', 'light'), ('куля вівтаря Light', 'шар алтаря Light', 'the Light altar orb')),
             ('@dark', ('темрява', 'тьма', 'darkness'), ('жертви на вівтарі Dark', 'жертвы на алтаре Dark', 'sacrifices at the Dark altar'))))
    b.h(('Як вивчають закляття', 'Как изучают заклинания', 'How spells are learned'))
    b.ul(('<b>Школа відкривається першим кроком</b> (таблиця на сторінці @spells): кров ≥ 200, душа ≥ 150, ектоплазма ≥ 50, темрява ≥ 300, світло ≥ 100 зі здібністю до світла, природа ≥ 10 або видима есенція поруч, тепло — випалене око біля джерела тепла. Класи мага відкривають школу одразу.',
          '<b>Школа открывается первым шагом</b> (таблица на странице @spells): кровь ≥ 200, душа ≥ 150, эктоплазма ≥ 50, тьма ≥ 300, свет ≥ 100 со способностью к свету, природа ≥ 10 или видимая эссенция рядом, тепло — выжженный глаз у источника тепла. Классы мага открывают школу сразу.',
          '<b>A school opens with its first step</b> (table on the @spells page): blood ≥ 200, soul ≥ 150, ectoplasm ≥ 50, darkness ≥ 300, light ≥ 100 with the light ability, nature ≥ 10 or visible essence nearby, heat a seared eye by a heat source. Mage classes open their school at once.'),
         ('Відкрита школа безкоштовно дає свої <b>стартові</b> закляття й відкриває їхні шляхи (Soul, Unnerving, Inner Fire, Outer Fire, Tranquil, Summon та інші). Далі закляття вивчають у панелі «Spell paths» інвентаря за очки (XP) шляху.',
          'Открытая школа бесплатно даёт свои <b>стартовые</b> заклинания и открывает их пути (Soul, Unnerving, Inner Fire, Outer Fire, Tranquil, Summon и другие). Дальше заклинания изучают на панели «Spell paths» инвентаря за очки (XP) пути.',
          'An opened school gives its <b>starter</b> spells for free and opens their paths (Soul, Unnerving, Inner Fire, Outer Fire, Tranquil, Summon and so on). After that you study spells in the "Spell paths" panel of the inventory, paying path XP.'),
         ('<b>Ціна</b> = ваше осягнення (attainment) + базова ціна закляття в XP. Осягнення на початку 10 (5 у Hermit і магів) і росте на базову ціну кожного вивченого закляття. Вивчати можна лише закляття шляху, у якому ви вже знаєте хоч одне.',
          '<b>Цена</b> = ваше постижение (attainment) + базовая цена заклинания в XP. Постижение вначале 10 (5 у Hermit и магов) и растёт на базовую цену каждого изученного заклинания. Изучать можно только заклинания пути, в котором вы уже знаете хоть одно.',
          '<b>Price</b> = your attainment + the spell\'s base XP. Attainment starts at 10 (5 for Hermit and the mage classes) and grows by the base price of every spell you learn. You can only study spells on a path where you already know one.'),
         ('<b>XP шляху дає практика.</b> Кожні 10 с кожне вивчене закляття дає 1 XP своєму шляху: після застосування — ще 3 рази (повторне застосування починає лік спочатку), а тривалі закляття (Life Flow, Bark Skin, Hivemind, Plain Sight, Searing Vent та інші) — поки діють. Пасивні закляття XP не дають.',
          '<b>XP пути даёт практика.</b> Каждые 10 с каждое изученное заклинание даёт 1 XP своему пути: после применения — ещё 3 раза (повторное применение начинает счёт заново), а длительные заклинания (Life Flow, Bark Skin, Hivemind, Plain Sight, Searing Vent и другие) — пока действуют. Пассивные заклинания XP не дают.',
          '<b>Practice earns path XP.</b> Every 10 s each learned spell gives 1 XP to its path: after a cast it keeps paying three more times (casting again restarts the count), and sustained spells (Life Flow, Bark Skin, Hivemind, Plain Sight, Searing Vent and others) pay while active. Passive spells give no XP.'),
         ('Крім того, раз на 10 с шлях має шанс на +1 XP, якщо в радіусі 8 блоків є його джерело (таблиця нижче). Шанси сумуються до 100%.',
          'Кроме того, раз в 10 с путь имеет шанс на +1 XP, если в радиусе 8 блоков есть его источник (таблица ниже). Шансы складываются до 100%.',
          'On top of that, every 10 s a path has a chance of +1 XP when its source is within 8 tiles (table below). Chances add up to 100%.'),
         ('Відкрите закляття лишається, навіть якщо запас потім упав: треба лише платити за кожне застосування.',
          'Открытое заклинание остаётся, даже если запас потом упал: нужно лишь платить за каждое применение.',
          'A learned spell stays even if the store drops later; you only need enough to pay for each cast.'),
         ('<b>Знання належать одному життю.</b> Нова поява — і все вчити заново (клас мага дає стартові закляття знову). Повернення в тіло з привида знань не стирає.',
          '<b>Знания принадлежат одной жизни.</b> Новое появление — и всё учить заново (класс мага снова даёт стартовые заклинания). Возвращение из призрака в тело знаний не стирает.',
          '<b>Knowledge belongs to one life.</b> A new spawn starts from nothing (a mage class gives the starter spells again). Returning from ghost to a body keeps it.'),
         ('Ще один шлях — прочитати книгу закляття (@books): вона не бере ціни, але базова ціна закляття однаково додається до осягнення.',
          'Ещё один путь — прочитать книгу заклинания (@books): она не берёт цены, но базовая цена заклинания всё равно добавляется к постижению.',
          'The other way is a spellbook (@books): it skips the price, but the spell\'s base XP is still added to your attainment.'))
    b.table((('Шлях', 'Путь', 'Path'), ('Школа', 'Школа', 'School'), ('Що дає XP поруч (8 блоків, раз на 10 с)', 'Что даёт XP рядом (8 блоков, раз в 10 с)', 'What gives XP nearby (8 tiles, every 10 s)')), (
        ('Inner Fire, Outer Fire', '@heat', ('запалений ліхтар чи смолоскип +5%; палаюче багаття +25%', 'зажжённый фонарь или факел +5%; горящий костёр +25%', 'a lit lantern or torch +5%; a burning stick fire +25%')),
        ('Tranquil, Summon', '@nature', ('+10% за кожну видиму есенцію природи', '+10% за каждую видимую эссенцию природы', '+10% per visible nature essence')),
        ('Transformation, Bloodletting', '@blood', ('+10% за краплю крові; +20% за кожного іншого людину, що стікає кров\'ю', '+10% за каплю крови; +20% за каждого другого истекающего кровью человека', '+10% per blood drop; +20% per other bleeding humanoid')),
        ('Manifestation, Harvest', '@spirit', ('меморіальний камінь +50%; +20% за кожного видимого привида', 'мемориальный камень +50%; +20% за каждого видимого призрака', 'a memorial stone +50%; +20% per visible ghost')),
        ('Unnerving, Soul', '@soul', ('+5% за вогника; +20% за Дерево життя', '+5% за огонька; +20% за Дерево жизни', '+5% per wisp; +20% per Life Tree')),
        ('Illusion, Healing, Teleport', '@light', ('золота істота +50%; вівтар Light +50%', 'золотое существо +50%; алтарь Light +50%', 'a golden being +50%; a Light altar +50%')),
        ('Pact, Murder', '@dark', ('+10 XP за кожне зараховане вбивство; поруч нічого не дає', '+10 XP за каждое засчитанное убийство; рядом ничего не даёт', '+10 XP per credited kill; nothing nearby counts')),
    ))
    b.h(('Пасивні закляття', 'Пассивные заклинания', 'Passive spells'))
    b.p(('Пасивні закляття не кастують: вони працюють самі, доки ввімкнені. У панелі шляхів на них можна клацнути, щоб призупинити чи ввімкнути знову. XP за них не дають. Усі вони коштують 0 XP бази, тож ціна — лише осягнення.',
         'Пассивные заклинания не колдуют: они работают сами, пока включены. На панели путей по ним можно щёлкнуть, чтобы приостановить или включить снова. XP за них не дают. Все они стоят 0 XP базы, так что цена — только постижение.',
         'Passive spells are not cast: they work by themselves while enabled. Click one in the path panel to suppress or enable it. They give no XP. All have a base of 0 XP, so the price is just your attainment.'))
    b.table((('Закляття', 'Заклинание', 'Spell'), ('Шлях', 'Путь', 'Path'), ('Що робить', 'Что делает', 'What it does')), (
        ('{=FireImmunity} <b>Fire Immunity</b>', 'Inner Fire', ('захищає від вогню, якщо тепло не витікає з вас і ви не під Form: Pyromaniac', 'защищает от огня, если тепло не утекает из вас и вы не под Form: Pyromaniac', 'protects you from fire unless you are leaking heat or using Form: Pyromaniac')),
        ('{=HeatRetention} <b>Heat Retention</b>', 'Inner Fire', ('тіло не остигає само до звичної температури; Vent і перегрів усе одно забирають тепло', 'тело не остывает само до обычной температуры; Vent и перегрев всё равно забирают тепло', 'stops passive cooling toward your normal temperature; venting and overheating still drain heat')),
        ('{=HemoricClotting} <b>Hemoric Clotting</b>', 'Transformation', ('зупиняє кровотечу й не дає їй початися від ран та ампутацій', 'останавливает кровотечение и не даёт ему начаться от ран и ампутаций', 'stops current bleeding and prevents new bleeding from wounds and amputations')),
        ('<b>Heat / Nature / Blood / Soul / Spirit / Light / Dark Vision</b>', ('Inner Fire, Tranquil, Bloodletting, Soul, Harvest, Illusion, Pact', 'Inner Fire, Tranquil, Bloodletting, Soul, Harvest, Illusion, Pact', 'Inner Fire, Tranquil, Bloodletting, Soul, Harvest, Illusion, Pact'),
         ('«зір» своєї школи: тепло без випаленого ока, есенція, краплі крові, душі й зв\'язки, привиди, носії світла, наслідки темряви. Life Link ділить цей зір із партнером, поки він ввімкнений.',
          '«зрение» своей школы: тепло без выжженного глаза, эссенция, капли крови, души и связи, призраки, носители света, последствия тьмы. Life Link делит это зрение с партнёром, пока оно включено.',
          'the sight of its school: heat without a seared eye, essence, blood drops, souls and links, ghosts, light carriers, the effects of darkness. Life Link shares it while it is on.')),
        ('<b>Flow Vision</b>', 'Wind', ('зір Flow; шляху Wind немає інших закляттів, тож вивчити його можна лише з книги', 'зрение Flow; у пути Wind нет других заклинаний, так что изучить его можно лишь из книги', 'Flow sight; the Wind path has no other spell, so it can only come from a book')),
    ))
    b.h(('Як чаклувати', 'Как колдовать', 'Casting'))
    b.ul(('Закляття «Рука»: тримайте кнопку руки, поки росте коло, і відпустіть. Мінімум — зазвичай п\'ята частина повного заряду; сила росте із зарядом. Оглушення збиває.',
          'Заклинание «Рука»: держите кнопку руки, пока растёт круг, и отпустите. Минимум — обычно пятая часть полного заряда; сила растёт с зарядом. Оглушение сбивает.',
          'Hand spells: hold the hand\'s button while the circle grows, then release. The minimum is usually a fifth of a full charge; power grows with charge. A stun interrupts.'),
         ('Посох без вибраного закляття кастує <b>своє</b>: Flow — Vortex, Fire — Searing Bolt, Blood — Hemoric Bolt, Gold — Light Beam, Spirit — Siphon, решта — <b>Magic Missile</b> {=MagicMissileIcon}. Вчити їх не треба. @staffs',
          'Посох без выбранного заклинания колдует <b>своё</b>: Flow — Vortex, Fire — Searing Bolt, Blood — Hemoric Bolt, Gold — Light Beam, Spirit — Siphon, остальные — <b>Magic Missile</b> {=MagicMissileIcon}. Учить их не нужно. @staffs',
          'A staff with no spell selected casts <b>its own</b>: Flow — Vortex, Fire — Searing Bolt, Blood — Hemoric Bolt, Gold — Light Beam, Spirit — Siphon, the rest — <b>Magic Missile</b> {=MagicMissileIcon}. None has to be learned. @staffs'),
         ('Поки ви чаклуєте, тіло зависає: біжите повільно, майже не падаєте, а біля землі трохи підстрибуєте.',
          'Пока вы колдуете, тело зависает: бежите медленно, почти не падаете, а у земли чуть подпрыгиваете.',
          'While casting you hover: you move slowly, barely fall, and hop a little when near the ground.'),
         ('Ворожі магічні снаряди гасять один одного: міцніший летить далі ослабленим.',
          'Вражеские магические снаряды гасят друг друга: более крепкий летит дальше ослабленным.',
          'Hostile magic projectiles cancel each other; the stronger one flies on, weakened.'),
         ('Magic Missile: короткий заряд — 1 снаряд, понад 3.3 с — 3, понад 5.7 с — 5; кожен б\'є на 2 × силу.',
          'Magic Missile: короткий заряд — 1 снаряд, больше 3.3 с — 3, больше 5.7 с — 5; каждый бьёт на 2 × силу.',
          'Magic Missile: a short charge makes 1 bolt, over 3.3 s 3, over 5.7 s 5; each hits for 2 × power.'))
    b.h(('Що підсилює закляття', 'Что усиливает заклинания', 'What boosts spells'))
    b.ul(('Посох у руці, з якої чаклуєте: @staffs.', 'Посох в руке, из которой колдуете: @staffs.', 'The staff in the casting hand: @staffs.'),
         ('Самоцвіт на посохові: +25, +50, +75 чи +100% (@enchants).', 'Самоцвет на посохе: +25, +50, +75 или +100% (@enchants).', 'A gem on the staff: +25, +50, +75 or +100% (@enchants).'),
         ('Кров: 1 + кров/1000. Тепло: по +1 за кожне випалене око (без очей 0.5).', 'Кровь: 1 + кровь/1000. Тепло: по +1 за каждый выжженный глаз (без них 0.5).',
          'Blood: 1 + blood/1000. Heat: the number of seared eyes (0.5 with none).'))


@page('spells', ('Яку школу обрати', 'Какую школу выбрать', 'Choosing a school'),
      ('Перший крок і складність кожної з семи шкіл', 'Первый шаг и сложность каждой из семи школ', 'The first step and difficulty of all seven schools'),
      ('Вибір школи', 'Выбор школы', 'Which school'))
def spells(b):
    b.p(('Школи не взаємовиключні: тіло може тримати всі запаси одразу. Але деякі заважають одна одній — світло випалює темряву й зайву кров, темрява перетворює душу на ектоплазму, сік і кров отруюють.',
         'Школы не взаимоисключающие: тело может держать все запасы сразу. Но некоторые мешают друг другу — свет выжигает тьму и лишнюю кровь, тьма превращает душу в эктоплазму, сок и кровь отравляют.',
         'Schools are not exclusive: a body can hold every store at once. Some clash, though: light burns darkness and excess blood, darkness turns soul into ectoplasm, sap and blood poison each other.'))
    b.table((('Школа', 'Школа', 'School'), ('Перший крок', 'Первый шаг', 'First step'), ('Наскільки складно', 'Насколько сложно', 'Difficulty'), ('Напарник', 'Напарник', 'Partner')),
            (('@spirit', ('померти з повною душею: привид отримає до 100 ектоплазми', 'умереть с полной душой: призрак получит до 100 эктоплазмы', 'die with a full soul: the ghost gets up to 100 ectoplasm'), ('легко', 'легко', 'easy'), ('ні', 'нет', 'no')),
             ('@light', ('вівтар Light і посидіти біля кулі після сонячного дня', 'алтарь Light и посидеть у шара после солнечного дня', 'build a Light altar and sit by its orb'), ('легко, але повільно', 'легко, но медленно', 'easy but slow'), ('ні', 'нет', 'no')),
             ('@heat', ('обпекти голову, доки не випалиться око, і стояти біля вогню', 'обжигать голову, пока не выжжется глаз, и стоять у огня', 'burn your head until an eye sears, then stand by a fire'), ('боляче', 'больно', 'painful'), ('ні', 'нет', 'no')),
             ('@blood', ('вівтар Blood і жертва кінцівок чи трупів', 'алтарь Blood и жертва конечностей или трупов', 'a Blood altar fed with limbs or corpses'), ('середньо', 'средне', 'medium'), ('корисний', 'полезен', 'helpful')),
             ('@nature', ('вівтар Nature, ланцюжок рослин і їжа з есенцією', 'алтарь Nature, цепочка растений и еда с эссенцией', 'a Nature altar, a chain of plants and infused food'), ('середньо', 'средне', 'medium'), ('корисний', 'полезен', 'helpful')),
             ('@soul', ('здобути банки з вогниками й підняти душу до 150', 'добыть банки с огоньками и поднять душу до 150', 'get wisp jars and push your soul to 150'), ('важко: вогники рідкісні', 'трудно: огоньки редки', 'hard: wisps are rare'), ('ні', 'нет', 'no')),
             ('@dark', ('жертви на вівтарі Dark, швидко й багато', 'жертвы на алтаре Dark, быстро и много', 'sacrifices at a Dark altar, many and fast'), ('важко: темрява тане', 'трудно: тьма тает', 'hard: darkness drains away'), ('жертви', 'жертвы', 'victims'))))
    b.note(('Майже всім потрібен вівтар {altar_plain} — 100 каменю з кам\'яної бази (@altar).',
            'Почти всем нужен алтарь {altar_plain} — 100 камня с каменной базы (@altar).',
            'Almost every path needs an altar {altar_plain}: 100 stone from a stone base (@altar).'))


@page('books', ('Нотатки, натхнення та книги заклять', 'Заметки, вдохновение и книги заклинаний', 'Notes, inspiration and spellbooks'),
      ('Як передати закляття іншому', 'Как передать заклинание другому', 'How to pass spells on'),
      ('Книги', 'Книги', 'Books'))
def books(b):
    b.figs(('b_astrolabe', 'Astrolabe'), ('i_spellbook_missile', ('Книга закляття', 'Книга заклинания', 'Spellbook')), ('b_shelf', ('Полиця', 'Полка', 'Shelf')))
    b.p(('<b>Astrolabe</b> — модуль, який прибудовують збоку до полиці (кнопка Build Module, 1 золотий злиток {i_gold_bar}).',
         '<b>Astrolabe</b> — модуль, который пристраивают сбоку к полке (кнопка Build Module, 1 золотой слиток {i_gold_bar}).',
         '<b>Astrolabe</b> is a module built on the side of a shelf ("Build Module", 1 gold bar {i_gold_bar}).'))
    b.ul(('<b>Write a spellbook</b>: запишіть будь-яке відкрите вами закляття. Той, хто прочитає книгу («Read book»), вивчить його без оплати XP.',
          '<b>Write a spellbook</b>: запишите любое открытое вами заклинание. Прочитавший книгу («Read book») выучит его без оплаты XP.',
          '<b>Write a spellbook</b>: record any spell you know. Whoever reads the book learns it without paying XP.'),
         ('<b>Write a note</b>: записати натхнення — пережитий досвід — і отримати нотатку для @research.',
          '<b>Write a note</b>: записать вдохновение — пережитый опыт — и получить заметку для @research.',
          '<b>Write a note</b>: write down an inspiration, something you lived through, and get a note for @research.'),
         ('Книги й нотатки складають на полицю й читають кнопкою Read.', 'Книги и заметки складывают на полку и читают кнопкой Read.', 'Store books and notes on a shelf and read them there.'))
    b.h(('Шість натхнень', 'Шесть вдохновений', 'The six inspirations'))
    b.table((('Натхнення', 'Вдохновение', 'Inspiration'), ('Як отримати', 'Как получить', 'How to earn it'), ('Нотатка', 'Заметка', 'Note')),
            (('Murder', ('вбити гравця: ваш удар не пізніше ніж за 10 с до смерті', 'убить игрока: ваш удар не позже чем за 10 с до смерти', 'kill a player: your hit within 10 s of their death'), '{i_tek_dark}'),
             ('Through Flame', ('опинитися в огні', 'оказаться в огне', 'catch fire'), '{i_tek_fire_skrap}'),
             ('Life', ('торкнутися вогника {c_wisp}', 'коснуться огонька {c_wisp}', 'touch a wisp {c_wisp}'), '{i_tek_life}'),
             ('Ectoplasm', ('взяти в руки ектоплазму {i_loose_ectoplasm} або мати примарну голову', 'взять в руки эктоплазму {i_loose_ectoplasm} или иметь призрачную голову', 'hold loose ectoplasm {i_loose_ectoplasm} or have a ghostly head'), '{i_tek_death}'),
             ('Gold', ('взяти в руки благословенне (сяйливе) золото', 'взять в руки благословенное (светящееся) золото', 'hold blessed, glowing gold'), '{i_tek_gold}'),
             ('Blood', ('випити банку крові {i_blood_jar}', 'выпить банку крови {i_blood_jar}', 'drink a jar of blood {i_blood_jar}'), '{i_tek_blood}')))

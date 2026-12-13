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
    b.h(('Як відкриваються закляття', 'Как открываются заклинания', 'How spells unlock'))
    b.ul(('Раз на секунду гра дивиться на ваші запаси й дає по одному новому закляттю на школу, коли запас досяг порога. Пороги — на сторінках шкіл.',
          'Раз в секунду игра смотрит на ваши запасы и даёт по одному новому заклинанию на школу, когда запас достиг порога. Пороги — на страницах школ.',
          'Once a second the game checks your stores and grants one new spell per school when a store reaches its threshold. Thresholds are on the school pages.'),
         ('Відкрите закляття лишається, навіть якщо запас потім упав: треба лише платити за кожне застосування.',
          'Открытое заклинание остаётся, даже если запас потом упал: нужно лишь платить за каждое применение.',
          'A learned spell stays even if the store drops later; you only need enough to pay for each cast.'),
         ('<b>Знання належать одному життю.</b> Нова поява — і все вчити заново. Повернення в тіло з привида знань не стирає.',
          '<b>Знания принадлежат одной жизни.</b> Новое появление — и всё учить заново. Возвращение из призрака в тело знаний не стирает.',
          '<b>Knowledge belongs to one life.</b> A new spawn starts from nothing. Returning from ghost to a body keeps it.'),
         ('Ще один шлях — прочитати книгу закляття, яку хтось написав (@books).',
          'Ещё один путь — прочитать книгу заклинания, которую кто-то написал (@books).',
          'The other way is reading a spellbook somebody wrote (@books).'))
    b.h(('Як чаклувати', 'Как колдовать', 'Casting'))
    b.ul(('Закляття «Рука»: тримайте кнопку руки, поки росте коло, і відпустіть. Мінімум — зазвичай п\'ята частина повного заряду; сила росте із зарядом. Оглушення збиває.',
          'Заклинание «Рука»: держите кнопку руки, пока растёт круг, и отпустите. Минимум — обычно пятая часть полного заряда; сила растёт с зарядом. Оглушение сбивает.',
          'Hand spells: hold the hand\'s button while the circle grows, then release. The minimum is usually a fifth of a full charge; power grows with charge. A stun interrupts.'),
         ('Посох без вибраного закляття кастує <b>своє</b>: Flow — Vortex, Fire — Searing Bolt, Blood — Hemoric Bolt, Gold — Light Beam, решта — <b>Magic Missile</b> {=MagicMissileIcon}. Вчити їх не треба. @staffs',
          'Посох без выбранного заклинания колдует <b>своё</b>: Flow — Vortex, Fire — Searing Bolt, Blood — Hemoric Bolt, Gold — Light Beam, остальные — <b>Magic Missile</b> {=MagicMissileIcon}. Учить их не нужно. @staffs',
          'A staff with no spell selected casts <b>its own</b>: Flow — Vortex, Fire — Searing Bolt, Blood — Hemoric Bolt, Gold — Light Beam, the rest — <b>Magic Missile</b> {=MagicMissileIcon}. None has to be learned. @staffs'),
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
    b.ul(('<b>Write a spellbook</b>: запишіть будь-яке відкрите вами закляття. Той, хто прочитає книгу («Read book»), вивчить його без порогів.',
          '<b>Write a spellbook</b>: запишите любое открытое вами заклинание. Прочитавший книгу («Read book») выучит его без порогов.',
          '<b>Write a spellbook</b>: record any spell you know. Whoever reads the book learns it with no thresholds.'),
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

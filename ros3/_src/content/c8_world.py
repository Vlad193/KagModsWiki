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
    b.ul(('Доба триває 12 хвилин: ігрова година — пів хвилини. Старт раунду — полудень, годинник у кутку.',
          'Сутки длятся 12 минут: игровой час — полминуты. Старт раунда — полдень, часы в углу.',
          'A day lasts 12 minutes, half a minute per game hour. Rounds start at noon; the clock is in the corner.'),
         ('Ніч 21:00–05:00 (4 хвилини), щоразу з подією (@nights). Світло Light-вівтаря набирається лише вдень.', 'Ночь 21:00–05:00 (4 минуты), каждый раз с событием (@nights). Свет Light-алтаря копится только днём.', 'Night runs 21:00–05:00 (4 minutes) and always brings an event (@nights). The Light altar only charges by day.'))
    b.h(('Погода й природа', 'Погода и природа', 'Weather and nature'))
    b.p(('Щоранку гра кидає погоду (якщо не триває погода нічної події):', 'Каждое утро игра бросает погоду (если не идёт погода ночного события):', 'Each dawn the weather is rolled, unless a night event\'s weather is still running:'))
    b.table((('Погода', 'Погода', 'Weather'), ('Шанс', 'Шанс', 'Chance'), ('Тепло під небом', 'Тепло под небом', 'Warmth under open sky'), ('Заростання', 'Зарастание', 'Plant growth')), (
        (('Ясно', 'Ясно', 'Sunny'), '1/2', ('+10 удень', '+10 днём', '+10 by day'), '×1'),
        (('Хмарно', 'Облачно', 'Overcast'), '1/6', '0', '×1'),
        (('Мряка', 'Морось', 'Drizzle'), '1/6', '−10', '×2'),
        (('Дощ', 'Дождь', 'Rain'), '1/6', '−20', '×4'),
        (('Кривавий дощ', 'Кровавый дождь', 'Blood rain'), ('подія', 'событие', 'event'), '−20', '×4'),
        (('Шторм', 'Шторм', 'Storm'), ('подія', 'событие', 'event'), '−20', '×4'),
        (('Спека', 'Жара', 'Heat wave'), ('подія', 'событие', 'event'), ('вдень +70, вночі +25', 'днём +70, ночью +25', '+70 by day, +25 at night'), '×1'),
    ))
    b.ul(('Біля води земля заростає травою, кущами, деревами й квітами; без води — пересихає.', 'У воды земля зарастает травой, кустами, деревьями и цветами; без воды — пересыхает.',
          'Land near water overgrows with grass, bushes, trees and flowers; without water it dries out.'),
         ('Кури та бізон з\'являються знову, коли їх мало.', 'Куры и бизон появляются снова, когда их мало.', 'Chickens and a bison respawn when they run low.'))


@page('nights', ('Нічні події', 'Ночные события', 'Night events'), ('Шість напастей і як їх пережити', 'Шесть напастей и как их пережить', 'Six disasters and how to survive them'),
      ('Ночі', 'Ночи', 'Nights'))
def nights(b):
    b.p(('О 21:00 гра обирає одну з шести подій (усі рівноймовірні) і пише про неї в чат. Першої ночі раунду — лише кажани або орда. «День» нижче — номер доби від старту раунду (нова кожні 12 хвилин, опівдні).',
         'В 21:00 игра выбирает одно из шести событий (все равновероятны) и пишет о нём в чат. В первую ночь раунда — только летучие мыши или орда. «День» ниже — номер суток от старта раунда (новые каждые 12 минут, в полдень).',
         'At 21:00 one of six events is picked (equal odds) and announced in chat. The first night of a round brings only bats or the horde. "Day" below is the day number of the round (a new one every 12 minutes, at noon).'))
    b.table((('Повідомлення в чаті', 'Сообщение в чате', 'Chat message'), ('Подія', 'Событие', 'Event'), ('Що відбувається', 'Что происходит', 'What happens'), ('Як пережити', 'Как пережить', 'How to cope')), (
        ('<i>Tis a terrible day for rain...</i>', ('{c_bat} Кривавий дощ', '{c_bat} Кровавый дождь', '{c_bat} Blood rain'),
         ('Дощ до наступної ночі. Одразу «гравці × день» кажанів, далі по одному щосекунди до ранку.', 'Дождь до следующей ночи. Сразу «игроки × день» мышей, затем по одной каждую секунду до утра.', 'Rain until the next nightfall. "Players × day" bats at once, then one a second until morning.'),
         ('Дах над головою; бити, поки зграя мала.', 'Крыша над головой; бить, пока стая мала.', 'Get a roof; kill them while the flock is small.')),
        ('<i>Those are terribly big storm clouds...</i>', ('Повінь', 'Потоп', 'Flood'),
         ('Шторм до наступної ночі: низини поступово заливає, вітер притискає вниз усіх під небом. Вода сходить на світанку після шторму.', 'Шторм до следующей ночи: низины постепенно заливает, ветер прижимает вниз всех под небом. Вода уходит на рассвете после шторма.', 'A storm until the next nightfall: lowlands slowly flood and the wind drags down anyone under the sky. The water drains at the dawn after the storm.'),
         ('Будуйтесь вище; оберіг Flow дає повітря.', 'Стройтесь повыше; оберег Flow даёт воздух.', 'Build high; a Flow ward gives air.')),
        ('<i>It\'s a calm night...</i> → <i>The ground itself rises against you!</i>', ('{c_elemental_head} Елементалі', '{c_elemental_head} Элементали', '{c_elemental_head} Elementals'),
         ('«Спокійна ніч» — пастка: на світанку біля гравців встають кам\'яні велетні.', '«Спокойная ночь» — ловушка: на рассвете рядом с игроками встают каменные великаны.', 'The "calm night" is a trap: at dawn stone giants rise near the players.'),
         ('Зустрічайте разом і бийте голову й ядро.', 'Встречайте вместе и бейте голову и ядро.', 'Stand together and break the head and core.')),
        ('<i>The undead are restless...</i>', ('{body_zombie} Орда', '{body_zombie} Орда', '{body_zombie} Horde'),
         ('1 орда + ще по одній на кожних 5 гравців (неповна п\'ятірка теж). У кожній 3 зомбі першого дня, 6 — другого, далі 9.', '1 орда + ещё по одной на каждых 5 игроков (неполная пятёрка тоже). В каждой 3 зомби в первый день, 6 — во второй, дальше 9.', 'One horde plus one per started group of 5 players. Each has 3 zombies on day 1, 6 on day 2, then 9.'),
         ('Стіни й двері; тримайтесь далі від кущів і дерев, звідки вони лізуть.', 'Стены и двери; держитесь подальше от кустов и деревьев, откуда они лезут.', 'Walls and doors; keep away from the bushes and trees they rise from.')),
        ('<i>This night seems to be unusually dark...</i>', ('{p_dark} Темрява', '{p_dark} Тьма', '{p_dark} Darkness'),
         ('Приблизно половина запалених ліхтарів гасне; подалі від гравців з-під землі встає темний стовп.', 'Примерно половина горящих фонарей гаснет; подальше от игроков из-под земли встаёт тёмный столб.', 'About half of the lit lanterns go out and a dark pillar erupts far from the players.'),
         ('Знайдіть і зруйнуйте стовп.', 'Найдите и разрушьте столб.', 'Find the pillar and destroy it.')),
        ('<i>Tonight feels uncomfortably hot...</i>', ('{b_stickfire} Спека', '{b_stickfire} Жара', '{b_stickfire} Heat wave'),
         ('Дві доби спеки: вдень сонце підпалює дерев\'яні блоки під небом і перегріває тіла.', 'Двое суток жары: днём солнце поджигает деревянные блоки под небом и перегревает тела.', 'Two days of heat: by day the sun sets exposed wooden blocks alight and overheats bodies.'),
         ('Кам\'яний дах; @heat.', 'Каменная крыша; @heat.', 'A stone roof; see @heat.')),
    ))
    b.note(('Якщо ще триває погода попередньої події, нова подія її не змінює.', 'Если ещё идёт погода прошлого события, новое событие её не меняет.', 'While an earlier event\'s weather is still running, a new event does not change it.'))

    b.h(('Криваві кажани', 'Кровавые летучие мыши', 'Blood bats'))
    b.figs(('c_bat', ('Кажан', 'Летучая мышь', 'Bat')))
    b.ul(('2 здоров\'я. Укус — 1 ріжучої шкоди (кровотеча).', '2 здоровья. Укус — 1 режущего урона (кровотечение).', '2 health. A bite does 1 slashing damage and draws blood.'),
         ('Полюють на людей із плоттю чи кров\'ю, курей і бізона.', 'Охотятся на людей с плотью или кровью, кур и бизона.', 'They hunt people with flesh or blood, chickens and the bison.'),
         ('Вночі кидаються в атаку, коли поруч зібралося «10 × день» кажанів, і відступають, коли лишилася п\'ята частина зграї. Удень атакують завжди.',
          'Ночью бросаются в атаку, когда рядом собралось «10 × день» мышей, и отступают, когда осталась пятая часть стаи. Днём атакуют всегда.',
          'At night they attack once "10 × day" bats have gathered and give up when a fifth of the flock is left. By day they always attack.'),
         ('Вдаряючись об блоки, поволі їх прогризають (не частіше ніж раз на 5 с кожен).', 'Ударяясь о блоки, понемногу их разрушают (не чаще раза в 5 с каждая).', 'Bumping into blocks, they slowly break them (at most once every 5 s each).'),
         ('На денному світлі гинуть приблизно за 4 хвилини. Швидше — меч чи Light Beam.', 'На дневном свету гибнут примерно за 4 минуты. Быстрее — меч или Light Beam.', 'Daylight kills them in about 4 minutes; a sword or Light Beam is quicker.'))

    b.h(('Кам\'яний елементаль', 'Каменный элементаль', 'Stone elemental'))
    b.figs(('c_elemental', ('Елементаль', 'Элементаль', 'Elemental')), ('c_life_boulder', 'Life Boulder'), ('c_elemental_head', ('Голова', 'Голова', 'Head')))
    b.p(('Складається з 12 живих брил: голова, ядро, по дві в нозі, по три в руці. Одинак отримує одного, група — двох з обох боків.',
         'Состоит из 12 живых глыб: голова, ядро, по две в ноге, по три в руке. Одиночка получает одного, группа — двух с обеих сторон.',
         'Built of 12 living boulders: head, core, two per leg, three per arm. A lone player gets one, a group gets one on each side.'))
    b.ul(('<b>Вбити:</b> зруйнуйте і ядро, і голову. Кожна брила — 6 здоров\'я, меч і стріли б\'ють по каменю вдвічі слабше. Голова випускає вогника {c_wisp} (@soul).',
          '<b>Убить:</b> разрушьте и ядро, и голову. Каждая глыба — 6 здоровья, меч и стрелы бьют по камню вдвое слабее. Голова выпускает огонька {c_wisp} (@soul).',
          '<b>To kill it</b> destroy both the core and the head. Each boulder has 6 health; swords and arrows do half. The head releases a wisp {c_wisp} (@soul).'),
         ('Удар відкидає брилу, і вона щонайменше секунду не повертається на місце: б\'ючи по ногах, ви його кульгавите.',
          'Удар отбрасывает глыбу, и она не меньше секунды не возвращается на место: бьёте по ногам — он хромает.',
          'A hit knocks a boulder away for at least a second: strike the legs and it limps.'),
         ('Зблизька гатить рукою, здалеку стріляє каменями руки або викопує й кидає брилу.', 'Вблизи бьёт рукой, издали стреляет камнями руки или выкапывает и бросает глыбу.', 'Up close it slams an arm down; from afar it fires the arm stones or digs up and throws a boulder.'),
         ('Коли гравців поруч немає, облягає споруди. Щосекунди трощить збудовані блоки в радіусі 3 клітинок; перестрибує перешкоди.', 'Когда игроков рядом нет, осаждает постройки. Каждую секунду крушит построенные блоки в радиусе 3 клеток; перепрыгивает препятствия.', 'With no players near it besieges buildings. Every second it breaks built blocks within 3 tiles; it can leap obstacles.'),
         ('Смерч посоха Flow повертає кинуті брили назад.', 'Смерч посоха Flow возвращает брошенные глыбы назад.', 'A Flow staff\'s Vortex sends thrown boulders back.'),
         ('Уцілілі брили лишаються лежати звичайним камінням.', 'Уцелевшие глыбы остаются лежать обычными камнями.', 'Surviving boulders stay behind as ordinary loose rocks.'))

    b.h(('Орда зомбі', 'Орда зомби', 'Zombie horde'))
    b.figs(('body_zombie', ('Зомбі', 'Зомби', 'Zombie')))
    b.ul(('Зомбі вилазять біля кущів і дерев та йдуть до найближчого гравця, а без гравців — до споруд. Уночі вдвічі швидше.',
          'Зомби вылезают у кустов и деревьев и идут к ближайшему игроку, а без игроков — к постройкам. Ночью вдвое быстрее.',
          'Zombies rise by bushes and trees and march on the nearest player, or on buildings. Twice as fast at night.'),
         ('Відсталі під природним ґрунтом «прокопуються» й виринають біля орди.', 'Отставшие под природным грунтом «прокапываются» и выныривают у орды.', 'Stragglers under natural ground dig through and surface with the horde.'),
         ('Удар зомбі вночі — 2, удень — 0.5. Тримаючи атаку вночі, вони лізуть по задній стіні.', 'Удар зомби ночью — 2, днём — 0.5. Удерживая атаку ночью, они лезут по задней стене.', 'A zombie hit does 2 at night, 0.5 by day. While attacking at night they can climb back walls.'),
         ('Орда загризає бізона й акул, повз яких проходить.', 'Орда загрызает бизона и акул, мимо которых идёт.', 'The horde also tears apart bison and sharks it passes.'))

    b.h(('Темний стовп', 'Тёмный столб', 'Dark pillar'))
    b.figs(('c_dark_pillar', ('Стовп', 'Столб', 'Pillar')), ('body_shadow', ('Мисливець', 'Охотник', 'Hunter')), ('i_dark_sword', 'Dark Sword'))
    b.ul(('50 здоров\'я. Стоїть, доки не зруйнуєте (мечем, інструментом, стрілами чи Light Beam).', '50 здоровья. Стоит, пока не разрушите (мечом, инструментом, стрелами или Light Beam).', '50 health. It stands until destroyed with a sword, a tool, arrows or Light Beam.'),
         ('Поки він є, вночі ви з двома очима бачите як з одним.', 'Пока он есть, ночью вы с двумя глазами видите как с одним.', 'While it stands, two good eyes see like one at night.'),
         ('Породжує тіньових мисливців з темними мечами: біля стовпа їх стільки, скільки гравців, але не більше за номер дня.',
          'Порождает теневых охотников с тёмными мечами: у столба их столько, сколько игроков, но не больше номера дня.',
          'It spawns shadow hunters with dark swords: as many as there are players, capped at the day number.'),
         ('Кожні 3 хвилини шле загін (до «номера дня») на випадкових гравців. Мисливці проходять крізь стіни.',
          'Каждые 3 минуты шлёт отряд (до «номера дня») на случайных игроков. Охотники проходят сквозь стены.',
          'Every 3 minutes it sends a party (up to the day number) after random players. Hunters pass through walls.'),
         ('Вдарите по стовпу — усі мисливці за 40 блоків кинуться на вас.', 'Ударите по столбу — все охотники в 40 блоках бросятся на вас.', 'Strike the pillar and every hunter within 40 tiles comes for you.'),
         ('Загиблий мисливець кидає <b>Dark Sword</b> {i_dark_sword} — готовий темний меч.', 'Погибший охотник роняет <b>Dark Sword</b> {i_dark_sword} — готовый тёмный меч.', 'A slain hunter drops a ready <b>Dark Sword</b> {i_dark_sword}.'))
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
           ('c_bison', ('Бізон', 'Бизон', 'Bison')), ('c_bat', ('Кажан', 'Летучая мышь', 'Bat')), ('c_slime', 'Slime'), ('c_ent', 'Ent'))
    b.table((('Тварина', 'Животное', 'Animal'), ('Що дає', 'Что даёт', 'What for'), ('Особливість', 'Особенность', 'Notes')), (
        (('{c_chicken} Курка', '{c_chicken} Курица', '{c_chicken} Chicken'), ('яйця {i_egg}, стейк, шкіра, банка крові', 'яйца {i_egg}, стейк, кожа, банка крови', 'eggs {i_egg}, steak, leather, a jar of blood'), ('в руках сповільнює падіння; несеться поруч з іншою куркою', 'в руках замедляет падение; несётся рядом с другой курицей', 'slows your fall when held; lays next to another chicken')),
        (('{c_fishy} Риба', '{c_fishy} Рыба', '{c_fishy} Fishy'), ('їжа, олія {i_oil_jar}', 'еда, масло {i_oil_jar}', 'food, oil {i_oil_jar}'), ('росте і зрештою гине', 'растёт и в конце концов гибнет', 'grows and eventually dies')),
        (('{c_shark} Акула', '{c_shark} Акула', '{c_shark} Shark'), '—', ('лише у воді згенерованої карти', 'только в воде сгенерированной карты', 'in the generated map\'s water')),
        (('{c_bison} Бізон', '{c_bison} Бизон', '{c_bison} Bison'), ('стейки {i_steak} і 4 шкіри {i_bison_leather}', 'стейки {i_steak} и 4 шкуры {i_bison_leather}', 'steaks {i_steak} and 4 hides {i_bison_leather}'), ('можна їздити верхи', 'можно ездить верхом', 'can be ridden')),
        (('{c_bat} Кривавий кажан', '{c_bat} Кровавая мышь', '{c_bat} Blood bat'), '—', ('прилітає з кривавим дощем і нападає зграями: @nights', 'прилетает с кровавым дождём и нападает стаями: @nights', 'arrives with blood rain and attacks in flocks: @nights')),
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
    b.h(('Злі привиди', 'Злые призраки', 'Evil ghosts'))
    b.figs(('c_evil_ghost', ('Злий привид', 'Злой призрак', 'Evil ghost')), ('i_lantern', ('Ліхтар', 'Фонарь', 'Lantern')), ('b_stickfire', ('Багаття', 'Костёр', 'Campfire')))
    b.ul(('З 22:00 до 04:00 спускаються з неба, до 10 одночасно.', 'С 22:00 до 04:00 спускаются с неба, до 10 одновременно.', 'From 22:00 to 04:00 they descend from the sky, up to 10 at once.'),
         ('Полюють на гравців у межах 40 блоків, які стоять у темряві. Дотик: оглушення на 1 с і 1 шкоди <b>кожній</b> частині тіла; сам привид зникає.',
          'Охотятся на игроков в пределах 40 блоков, стоящих в темноте. Касание: оглушение на 1 с и 1 урона <b>каждой</b> части тела; сам призрак исчезает.',
          'They hunt players within 40 tiles who stand in the dark. A touch stuns for 1 s and deals 1 damage to <b>every</b> body part, then the ghost is gone.'),
         ('Бояться світла: ліхтар — радіус 4 блоки, багаття — до 12 (що більше дров, то ширше), Bright Beacon — 8. Топка не рахується.',
          'Боятся света: фонарь — радиус 4 блока, костёр — до 12 (чем больше дров, тем шире), Bright Beacon — 8. Топка не считается.',
          'They avoid light: a lantern covers 4 tiles, a campfire up to 12 (more wood, wider), a Bright Beacon 8. A hearth does not count.'),
         ('Примарний чи ефірний тулуб їм нецікавий. Вбиває їх лише Light Beam (@light), на світанку вони відлітають.',
          'Призрачное или эфирное туловище им неинтересно. Убивает их только Light Beam (@light), на рассвете они улетают.',
          'A spectral or ethereal torso does not interest them. Only Light Beam (@light) kills them; at dawn they fly away.'))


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
    b.h(('Інші духи', 'Другие духи', 'Other spirits'))
    b.p(('Злі привиди описані на сторінці @ghosts. Блукаючий привид і полтергейст {c_poltergeist} є у файлах, але їх ніщо не створює.',
         'Злые призраки описаны на странице @ghosts. Блуждающий призрак и полтергейст {c_poltergeist} есть в файлах, но их ничто не создаёт.',
         'Evil ghosts are on the @ghosts page. A passing ghost and a poltergeist {c_poltergeist} exist in the files, but nothing spawns them.'))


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
    b.ul(('Як саме голем зі штучною головою обирає, кого слухати: налаштування наказів схоже, не підключене.',
          'Как именно голем с искусственной головой выбирает, кого слушать: настройка приказов похоже, не подключена.',
          'How a golem with an artificial head picks whom to obey: the order settings seem not to be wired up.'),
         ('Як «вжити» перлину темряви заради темряви, про що каже опис закляття: такого коду не знайдено.',
          'Как «употребить» жемчужину тьмы ради тьмы, о чём говорит описание заклинания: такого кода не найдено.',
          'How to consume a dark pearl for darkness, as the spell text says: no such code was found.'),
         ('Точні швидкості ударів і відчуття керування.', 'Точные скорости ударов и ощущения управления.', 'Exact attack speeds and the feel of the controls.'))

@page('world', ('Карти, час і погода', 'Карты, время и погода', 'Maps, time and weather'), ('Ротація, доба, дощ, голосування', 'Ротация, сутки, дождь, голосования', 'Rotation, day cycle, rain, votes'),
      ('Карти й час', 'Карты и время', 'Maps and time'))
def world(b):
    b.h(('Ротація', 'Ротация', 'Rotation'))
    b.p(('Карта щоразу нова: згенерована 500×124 із плиток 4×4 блоки: 3–6 областей зліва направо (луки, ліс, пустеля, джунглі, океан), пагорби, печери, тунелі, жили руди, руїни стін, водойми й помости. Дно карти — бедрок, а в одній печері біля дна стоїть єдиний меморіальний камінь {b_memorial} (@spirit). Готових карт у ротації немає.',
         'Карта каждый раз новая: сгенерированная 500×124 из плиток 4×4 блока: 3–6 областей слева направо (луга, лес, пустыня, джунгли, океан), холмы, пещеры, туннели, жилы руды, руины стен, водоёмы и мостки. Дно карты — бедрок, а в одной пещере у дна стоит единственный мемориальный камень {b_memorial} (@spirit). Готовых карт в ротации нет.',
         'The map is new every time: a generated 500×124 world stitched from 4×4-block tiles: 3 to 6 regions from left to right (grassland, forest, desert, jungle, ocean), hills, caves, tunnels, ore veins, wall ruins, ponds and piers. The bottom is bedrock, and one cave near the bottom holds the only memorial stone on the map {b_memorial} (@spirit). There are no hand-made maps in the rotation.'))
    b.p(('Гравці з\'являються на випадковій безпечній землі, не біля самих країв карти (зазвичай не ближче 20 блоків).', 'Игроки появляются на случайной безопасной земле, не у самых краёв карты (обычно не ближе 20 блоков).', 'Players spawn on random safe ground, away from the map edges (usually at least 20 tiles).'))
    b.note(('Перемоги в режимі немає: раунд закінчують голосуванням «Next Map» (не частіше ніж раз на 10 хвилин; генерується нова карта) або адмін.',
            'Победы в режиме нет: раунд заканчивают голосованием «Next Map» (не чаще раза в 10 минут; генерируется новая карта) или админ.',
            'The mode has no victory condition: a round ends with a "Next Map" vote (at most every 10 minutes; a new map is generated) or by an admin.'))
    b.note(('<b>Голосування.</b> Є «Kick» (бан на 30 хвилин; за гріфінг, тімкілінг чи AFK голосують лише свої) і «Next Map». Меню «Surrender» у коді закоментоване.',
            '<b>Голосования.</b> Есть «Kick» (бан на 30 минут; за гриферство, тимкилл или AFK голосуют только свои) и «Next Map». Меню «Surrender» в коде закомментировано.',
            '<b>Votes.</b> There are "Kick" (a 30-minute ban; for griefing, team killing or AFK only your own side votes) and "Next Map". The "Surrender" menu entry is commented out in the code.'))
    b.h(('Доба', 'Сутки', 'Day cycle'))
    b.ul(('Доба триває 15 хвилин: ігрова година — 37.5 с. Старт раунду — світанок (06:00), годинник у кутку.',
          'Сутки длятся 15 минут: игровой час — 37.5 с. Старт раунда — рассвет (06:00), часы в углу.',
          'A day lasts 15 minutes, 37.5 s per game hour. Rounds start at dawn (06:00); the clock is in the corner.'),
         ('Ніч 21:00–06:00 (близько 5.6 хвилини), щоразу з подією (@nights). Світло Light-вівтаря набирається лише вдень.', 'Ночь 21:00–06:00 (около 5.6 минуты), каждый раз с событием (@nights). Свет Light-алтаря копится только днём.', 'Night runs 21:00–06:00 (about 5.6 minutes) and always brings an event (@nights). The Light altar only charges by day.'))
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
         ('Кури та бізон з\'являються знову, коли їх мало; бізон не з\'являється ближче ніж за 20 блоків від гравця.', 'Куры и бизон появляются снова, когда их мало; бизон не появляется ближе чем в 20 блоках от игрока.', 'Chickens and a bison respawn when they run low; the bison never appears within 20 tiles of a player.'))
    b.note(('Раз на 15 хвилин гра прибирає речі, що лежать покинуті понад 30 хвилин. Цінне складайте в скрині й на полиці.',
            'Раз в 15 минут игра убирает вещи, брошенные больше 30 минут назад. Ценное складывайте в сундуки и на полки.',
            'Every 15 minutes the game removes items left lying for over 30 minutes. Keep valuables in chests and on shelves.'))


@page('nights', ('Нічні події', 'Ночные события', 'Night events'), ('Сім напастей і як їх пережити', 'Семь напастей и как их пережить', 'Seven disasters and how to survive them'),
      ('Ночі', 'Ночи', 'Nights'))
def nights(b):
    b.p(('О 21:00 гра обирає одну з семи подій (рівні шанси) і пише про неї в чат. Першої ночі раунду — лише кажани або Корона. «День» нижче — номер доби від старту раунду (нова кожні 15 хвилин, на світанку).',
         'В 21:00 игра выбирает одно из семи событий (равные шансы) и пишет о нём в чат. В первую ночь раунда — только летучие мыши или Корона. «День» ниже — номер суток от старта раунда (новые каждые 15 минут, на рассвете).',
         'At 21:00 one of seven events is picked (equal odds) and announced in chat. The first night of a round brings only bats or the Crown. "Day" below is the day number of the round (a new one every 15 minutes, at dawn).'))
    b.table((('Повідомлення в чаті', 'Сообщение в чате', 'Chat message'), ('Подія', 'Событие', 'Event'), ('Що відбувається', 'Что происходит', 'What happens'), ('Як пережити', 'Как пережить', 'How to cope')), (
        ('<i>Tis a terrible day for rain...</i>', ('{c_bat} Кривавий дощ', '{c_bat} Кровавый дождь', '{c_bat} Blood rain'),
         ('Дощ до наступної ночі. Одразу «гравці × день» кажанів, далі по одному кожні 5 с до ранку.', 'Дождь до следующей ночи. Сразу «игроки × день» мышей, затем по одной каждые 5 с до утра.', 'Rain until the next nightfall. "Players × day" bats at once, then one every 5 s until morning.'),
         ('Дах над головою; бити, поки зграя мала.', 'Крыша над головой; бить, пока стая мала.', 'Get a roof; kill them while the flock is small.')),
        ('<i>Those are terribly big storm clouds...</i>', ('Повінь', 'Потоп', 'Flood'),
         ('Шторм до наступної ночі: низини поступово заливає, вітер притискає вниз усіх під небом. Вода сходить на світанку після шторму.', 'Шторм до следующей ночи: низины постепенно заливает, ветер прижимает вниз всех под небом. Вода уходит на рассвете после шторма.', 'A storm until the next nightfall: lowlands slowly flood and the wind drags down anyone under the sky. The water drains at the dawn after the storm.'),
         ('Будуйтесь вище; оберіг Flow дає повітря.', 'Стройтесь повыше; оберег Flow даёт воздух.', 'Build high; a Flow ward gives air.')),
        ('<i>It\'s a calm night...</i> → <i>The ground itself rises against you!</i>', ('{c_elemental_head} Елементалі', '{c_elemental_head} Элементали', '{c_elemental_head} Elementals'),
         ('«Спокійна ніч» — пастка: на світанку біля гравців встають кам\'яні велетні.', '«Спокойная ночь» — ловушка: на рассвете рядом с игроками встают каменные великаны.', 'The "calm night" is a trap: at dawn stone giants rise near the players.'),
         ('Зустрічайте разом і бийте голову й ядро.', 'Встречайте вместе и бейте голову и ядро.', 'Stand together and break the head and core.')),
        ('<i>The undead are restless...</i>', ('{body_zombie} Орда', '{body_zombie} Орда', '{body_zombie} Horde'),
         ('1 орда + ще по одній на кожних 5 гравців (неповна п\'ятірка теж). У кожній 3 зомбі першого дня, 6 — другого й так далі, до 30.', '1 орда + ещё по одной на каждых 5 игроков (неполная пятёрка тоже). В каждой 3 зомби в первый день, 6 — во второй и так далее, до 30.', 'One horde plus one per started group of 5 players. Each has 3 zombies on day 1, 6 on day 2, and so on up to 30.'),
         ('Стіни й двері; тримайтесь далі від кущів і дерев, звідки вони лізуть.', 'Стены и двери; держитесь подальше от кустов и деревьев, откуда они лезут.', 'Walls and doors; keep away from the bushes and trees they rise from.')),
        ('<i>This night seems to be unusually dark...</i>', ('{p_dark} Темрява', '{p_dark} Тьма', '{p_dark} Darkness'),
         ('Приблизно половина запалених ліхтарів гасне; подалі від гравців з-під землі встає темний стовп.', 'Примерно половина горящих фонарей гаснет; подальше от игроков из-под земли встаёт тёмный столб.', 'About half of the lit lanterns go out and a dark pillar erupts far from the players.'),
         ('Знайдіть і зруйнуйте стовп.', 'Найдите и разрушьте столб.', 'Find the pillar and destroy it.')),
        ('<i>The crown needs more gold for the Project.</i>', ('{c_air_castle} Корона', '{c_air_castle} Корона', '{c_air_castle} The Crown'),
         ('Уночі — «It\'s a calm night...», а на світанку прилітає повітряний замок по ваше золото.', 'Ночью — «It\'s a calm night...», а на рассвете прилетает воздушный замок за вашим золотом.', 'The night says "It\'s a calm night...", and at dawn an air castle arrives for your gold.'),
         ('Віддайте золото або готуйтесь до бою: @crown.', 'Отдайте золото или готовьтесь к бою: @crown.', 'Give up the gold or be ready to fight: @crown.')),
        ('<i>Tonight feels uncomfortably hot...</i>', ('{b_stickfire} Спека', '{b_stickfire} Жара', '{b_stickfire} Heat wave'),
         ('Дві доби спеки: вдень сонце підпалює дерев\'яні блоки під небом і перегріває тіла.', 'Двое суток жары: днём солнце поджигает деревянные блоки под небом и перегревает тела.', 'Two days of heat: by day the sun sets exposed wooden blocks alight and overheats bodies.'),
         ('Кам\'яний дах; @heat.', 'Каменная крыша; @heat.', 'A stone roof; see @heat.')),
    ))
    b.note(('Поки триває погода попередньої події (дощ, шторм, спека), нова подія обирається лише з тих, що погоду не міняють: елементалі, орда, темрява, Корона.',
            'Пока идёт погода прошлого события (дождь, шторм, жара), новое выбирается только из не меняющих погоду: элементали, орда, тьма, Корона.',
            'While an earlier event\'s weather lasts (rain, storm, heat), only events that leave the weather alone can happen: elementals, horde, darkness, the Crown.'))

    b.h(('Криваві кажани', 'Кровавые летучие мыши', 'Blood bats'))
    b.figs(('c_bat', ('Кажан', 'Летучая мышь', 'Bat')))
    b.ul(('2 здоров\'я. Укус — 1 ріжучої шкоди (кровотеча).', '2 здоровья. Укус — 1 режущего урона (кровотечение).', '2 health. A bite does 1 slashing damage and draws blood.'),
         ('Полюють на людей із плоттю чи кров\'ю, курей і бізона.', 'Охотятся на людей с плотью или кровью, кур и бизона.', 'They hunt people with flesh or blood, chickens and the bison.'),
         ('Вночі кидаються в атаку, коли поруч зібралося кажанів не менше за номер дня (мінімум 5), і відступають, коли лишилася п\'ята частина зграї. Удень атакують завжди.',
          'Ночью бросаются в атаку, когда рядом собралось мышей не меньше номера дня (минимум 5), и отступают, когда осталась пятая часть стаи. Днём атакуют всегда.',
          'At night they attack once at least as many bats as the day number (minimum 5) have gathered and give up when a fifth of the flock is left. By day they always attack.'),
         ('Вдаряючись об блоки, поволі їх прогризають (не частіше ніж раз на 15 с кожен).', 'Ударяясь о блоки, понемногу их разрушают (не чаще раза в 15 с каждая).', 'Bumping into blocks, they slowly break them (at most once every 15 s each).'),
         ('На денному світлі гинуть приблизно за 20 секунд.', 'На дневном свету гибнут примерно за 20 секунд.', 'Daylight kills them in about 20 seconds.'))

    b.h(('Кам\'яний елементаль', 'Каменный элементаль', 'Stone elemental'))
    b.figs(('c_elemental', ('Елементаль', 'Элементаль', 'Elemental')), ('c_life_boulder', 'Life Boulder'), ('c_elemental_head', ('Голова', 'Голова', 'Head')))
    b.p(('Складається з 12 живих брил: голова, ядро, по дві в нозі, по три в руці. Одинак отримує одного, група — двох з обох боків. Брили вилазять із землі приблизно за секунду.',
         'Состоит из 12 живых глыб: голова, ядро, по две в ноге, по три в руке. Одиночка получает одного, группа — двух с обеих сторон. Глыбы вылезают из земли примерно за секунду.',
         'Built of 12 living boulders: head, core, two per leg, three per arm. A lone player gets one, a group gets one on each side. The boulders climb out of the ground in about a second.'))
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
    b.ul(('Зомбі вилазять біля кущів і дерев та йдуть до найближчого гравця, а без гравців — до споруд. Рух орди веде маркер, який зникає на світанку.',
          'Зомби вылезают у кустов и деревьев и идут к ближайшему игроку, а без игроков — к постройкам. Движение орды ведёт маркер, исчезающий на рассвете.',
          'Zombies rise by bushes and trees and march on the nearest player, or on buildings. A marker leads the march and disappears at dawn.'),
         ('Відсталі під природним ґрунтом «прокопуються» й виринають біля орди.', 'Отставшие под природным грунтом «прокапываются» и выныривают у орды.', 'Stragglers under natural ground dig through and surface with the horde.'),
         ('Удар зомбі вночі — 2, удень — 0.5, раз на 2 с. Тримаючи атаку вночі, вони лізуть по задній стіні. Самі удари блоки не ламають: перешкоду на шляху пробивають, лише застрягши.', 'Удар зомби ночью — 2, днём — 0.5, раз в 2 с. Удерживая атаку ночью, они лезут по задней стене. Сами удары блоки не ломают: преграду на пути пробивают, только застряв.', 'A zombie hit does 2 at night, 0.5 by day, once every 2 s. While attacking at night they can climb back walls. The blows themselves do not break blocks: zombies only punch through an obstacle once stuck on their path.'),
         ('Орда загризає бізона й акул, повз яких проходить.', 'Орда загрызает бизона и акул, мимо которых идёт.', 'The horde also tears apart bison and sharks it passes.'))
    b.note(('Зомбі орди першими днями гнилі: кінцівки ледь тримаються, інколи без руки. З 10-го дня виходять цілими.',
            'Зомби орды в первые дни гнилые: конечности еле держатся, иногда без руки. С 10-го дня выходят целыми.',
            'Early horde zombies are rotten: limbs barely hang on and an arm may be missing. From day 10 they rise whole.'))

    b.h(('Темний стовп', 'Тёмный столб', 'Dark pillar'))
    b.figs(('c_dark_pillar', ('Стовп', 'Столб', 'Pillar')), ('body_shadow', ('Мисливець', 'Охотник', 'Hunter')), ('i_dark_sword', 'Dark Sword'))
    b.ul(('50 здоров\'я. Стоїть, доки не зруйнуєте (мечем, інструментом, стрілами чи Light Beam). Ближня зброя дістає будь-яку його частину, не лише основу.', '50 здоровья. Стоит, пока не разрушите (мечом, инструментом, стрелами или Light Beam). Ближнее оружие достаёт любую его часть, не только основание.', '50 health. It stands until destroyed with a sword, a tool, arrows or Light Beam. Melee reaches any part of it, not just the base.'),
         ('Поки він є, вночі ви з двома очима бачите як з одним.', 'Пока он есть, ночью вы с двумя глазами видите как с одним.', 'While it stands, two good eyes see like one at night.'),
         ('Породжує тіньових мисливців з темними мечами, доки біля нього їх не стане стільки, скільки гравців (або більше, якщо розмір загону більший). Поки хтось ближче 20 блоків, нові з\'являються не частіше ніж раз на 2 хвилини.',
          'Порождает теневых охотников с тёмными мечами, пока возле него их не станет столько, сколько игроков (или больше, если размер отряда больше). Пока кто-то ближе 20 блоков, новые появляются не чаще раза в 2 минуты.',
          'It spawns shadow hunters with dark swords until there are as many around it as there are players (more if the party size is larger). While someone is within 20 tiles, new ones appear at most once every 2 minutes.'),
         ('Раз на добу, на світанку, шле загін на випадкових гравців: 1 мисливець у дні 1–5, 2 у дні 6–10 і так далі. Світанок одразу після ночі появи пропускається. Мисливці проходять крізь стіни.',
          'Раз в сутки, на рассвете, шлёт отряд на случайных игроков: 1 охотник в дни 1–5, 2 в дни 6–10 и так далее. Рассвет сразу после ночи появления пропускается. Охотники проходят сквозь стены.',
          'Once a day, at dawn, it sends a party after random players: 1 hunter on days 1–5, 2 on days 6–10 and so on. The dawn right after the night it erupts is skipped. Hunters pass through walls.'),
         ('Вдарите по стовпу — усі мисливці за 40 блоків кинуться на вас.', 'Ударите по столбу — все охотники в 40 блоках бросятся на вас.', 'Strike the pillar and every hunter within 40 tiles comes for you.'),
         ('Загиблий мисливець кидає <b>Dark Sword</b> {i_dark_sword} — готовий темний меч.', 'Погибший охотник роняет <b>Dark Sword</b> {i_dark_sword} — готовый тёмный меч.', 'A slain hunter drops a ready <b>Dark Sword</b> {i_dark_sword}.'))
@page('crown', ('Повітряний замок Корони', 'Воздушный замок Короны', 'The Crown\'s air castle'), ('Збирачі золота з неба: як відкупитися чи перемогти', 'Сборщики золота с неба: как откупиться или победить', 'Gold collectors from the sky: pay them or beat them'),
      ('Корона', 'Корона', 'The Crown'))
def crown(b):
    b.figs(('c_air_castle', ('Замок', 'Замок', 'Air castle')), ('i_gold_warhammer', ('Паладин', 'Паладин', 'Paladin')), ('i_gold_staff', ('Жрець', 'Жрец', 'Priest')), ('i_bow', ('Лучник', 'Лучник', 'Archer')))
    b.p(('Подія «The crown needs more gold for the Project» (@nights). На світанку замок з\'являється біля лівого краю карти, летить праворуч і зупиняється над спорудами.',
         'Событие «The crown needs more gold for the Project» (@nights). На рассвете замок появляется у левого края карты, летит вправо и останавливается над постройками.',
         'The "The crown needs more gold for the Project" event (@nights). At dawn the castle appears at the left edge, flies right and stops above buildings.'))
    b.table((('Екіпаж', 'Экипаж', 'Crew'), ('Скільки', 'Сколько', 'Count'), ('Спорядження', 'Снаряжение', 'Gear')), (
        (('Лучники', 'Лучники', 'Archers'), '4', '{i_bow} {i_gold_armour} + 30 {i_mat_arrows}'),
        (('Жерці', 'Жрецы', 'Priests'), '2', '{i_gold_staff} {i_cloth_shirt} {i_eastern_hat}'),
        (('Паладини', 'Паладины', 'Paladins'), '3', '{i_gold_warhammer} {i_gold_armour} {i_metal_hat}'),
    ))
    b.p(('Усі володіють світлом: лікують і палять променем, а бар\'єром гасять перший удар і ще 2 с шкоди.',
         'Все владеют светом: лечат и жгут лучом, а барьером гасят первый удар и ещё 2 с урона.',
         'All of them wield light: they heal and sear with the beam, and a barrier swallows the first hit and 2 s more.'))
    b.h(('Як відбувається побір', 'Как проходит сбор', 'How the collection goes'))
    b.ol(('Паладин спускається й каже «Bring me your gold, all of it.» У вас 60 секунд.', 'Паладин спускается и говорит «Bring me your gold, all of it.» У вас 60 секунд.', 'A paladin lands and says "Bring me your gold, all of it." You have 60 seconds.'),
         ('Золото (злитки, руду, шматки) покладіть поряд: він забирає його сам у межах 20 блоків від зупинки.', 'Золото (слитки, руду, куски) положите рядом: он забирает его сам в пределах 20 блоков от остановки.', 'Leave gold (bars, ore, chunks) out: within 20 tiles of the stop the collector takes it.'),
         ('Коли час вийшов, він шукає золото сам, а з тим, хто несе його при собі, б\'ється («I warned you.»).', 'Когда время вышло, он ищет золото сам, а с тем, кто несёт его при себе, дерётся («I warned you.»).', 'When time runs out he goes looking, and attacks whoever carries gold ("I warned you.").'),
         ('Замок летить до наступної споруди, а біля правого краю карти зникає разом із зібраним.', 'Замок летит к следующей постройке, а у правого края карты исчезает вместе с собранным.', 'The castle moves on, and at the right edge of the map it leaves with everything.'))
    b.h(('Якщо воювати', 'Если воевать', 'If you fight'))
    b.ul(('Напад на екіпаж — вони б\'ються у відповідь; удар по замку піднімає тривогу на всіх поруч.', 'Нападение на экипаж — они отвечают; удар по замку поднимает тревогу на всех рядом.', 'Attack a crew member and they fight back; hit the castle and everyone nearby is a target.'),
         ('Убили когось із них — ви поза законом: наступні замки самі полюватимуть на вас.', 'Убили кого-то из них — вы вне закона: следующие замки будут сами охотиться на вас.', 'Kill one of them and you are an outlaw: later castles hunt you on sight.'),
         ('Замок має 120 здоров\'я. Якщо його збити, жерці зникають, а решта лишається на землі; з полеглих випадають спорядження, стріли й зібране золото.', 'У замка 120 здоровья. Если его сбить, жрецы исчезают, а остальные остаются на земле; с павших выпадают снаряжение, стрелы и собранное золото.', 'The castle has 120 health. Shoot it down and the priests vanish while the rest are stranded; the fallen drop their gear, arrows and collected gold.'),
         ('Без лучників і паладинів замок відлітає.', 'Без лучников и паладинов замок улетает.', 'With no archers or paladins left the castle flies off.'))


@page('plants', ('Рослини та дерева', 'Растения и деревья', 'Plants and trees'), ('Що росте і навіщо', 'Что растёт и зачем', 'What grows and why'),
      ('Рослини', 'Растения', 'Plants'))
def plants(b):
    b.table((('Рослина', 'Растение', 'Plant'), ('Дає', 'Даёт', 'Gives')), (
        (('Дерева (сосна, кущисте, велике)', 'Деревья (сосна, кустистое, большое)', 'Trees (pine, bushy, large)'), ('{i_log} колоди, {i_stick} палиці, {i_seed} насіння', '{i_log} брёвна, {i_stick} палки, {i_seed} семена', 'logs {i_log}, sticks {i_stick}, seeds {i_seed}')),
        (('Дерево життя', 'Дерево жизни', 'Life Tree'), ('накопичує до 1000 життя, народжує вогників {c_wisp} (кожен коштує дереву життя, і лише коли в ньому понад 900)', 'копит до 1000 жизни, рождает огоньков {c_wisp} (каждый стоит дереву жизни, и лишь когда в нём больше 900)', 'stores up to 1000 life and breeds wisps {c_wisp} (each costs the tree life, and only while it holds over 900)')),
        (('Кущ і великий кущ', 'Куст и большой куст', 'Bush and large bush'), ('{i_fibre} волокно', '{i_fibre} волокно', 'fibre {i_fibre}')),
        (('Квіти', 'Цветы', 'Flowers'), '{i_flower_bundle} Flower Bundle'),
        (('Лілія', 'Лилия', 'Lily'), ('випускає ектоплазму замість есенції', 'выпускает эктоплазму вместо эссенции', 'sheds ectoplasm instead of essence')),
        (('Колосся', 'Колосья', 'Grain plant'), '{i_grain} Grain'),
        (('Ягідна лоза', 'Ягодная лоза', 'Berry vine'), '{i_berry} Berry'),
        (('Гриби Denshy, Joomsh, Fizshrum', 'Грибы Denshy, Joomsh, Fizshrum', 'Denshy, Joomsh and Fizshrum mushrooms'), ('{i_denshy} {i_joomsh} їжа; ростуть у печерах, до 30 на карті', '{i_denshy} {i_joomsh} еда; растут в пещерах, до 30 на карте', 'food {i_denshy} {i_joomsh}; grow in caves, up to 30 per map')),
    ))
    b.warn(('Дерево життя одне на карту. Воно прив\'язує людей у межах 96 px і тягне з них по 1 життя за секунду, доки не набере 500. Life Flow дозволяє тягнути назад (@soul).',
            'Дерево жизни одно на карту. Оно привязывает людей в пределах 96 px и тянет из них по 1 жизни в секунду, пока не наберёт 500. Life Flow позволяет тянуть обратно (@soul).',
            'There is one Life Tree per map. It binds people within 96 px and drains 1 life a second from them until it holds 500. Life Flow lets you pull it back (@soul).'))
    b.ul(('<b>Дерево життя б\'ється у відповідь.</b> Кожен удар по ньому (не вогнем) випускає над ним Wisp\'s Kiss (раз на 0.5 с, 1 життя дерева), а коли дерево тримає понад 100 життя і удар сильніший за 1.5 — ще й дві великі кулі Unnerving Cage (100 життя, раз на 15 с); його іскри летять на нападника.',
          '<b>Дерево жизни бьёт в ответ.</b> Каждый удар по нему (не огнём) выпускает над ним Wisp\'s Kiss (раз в 0.5 с, 1 жизнь дерева), а когда дерево держит больше 100 жизни и удар сильнее 1.5 — ещё и два больших шара Unnerving Cage (100 жизни, раз в 15 с); его искры летят на нападающего.',
          '<b>The Life Tree strikes back.</b> Every hit on it (except fire) sends a Wisp\'s Kiss up (once per 0.5 s, 1 life from the tree), and if the tree holds over 100 life and the blow is stronger than 1.5 it also fires two large Unnerving Cage orbs (100 life, once per 15 s); its sparks fly at the attacker.'),
         ('Нападник із душею прив\'язується до дерева й втрачає по 1 життя за такт, поки душа не скінчиться: ці втрати йдуть дереву навіть коли воно повне.',
          'Нападающий с душой привязывается к дереву и теряет по 1 жизни за такт, пока душа не кончится: эти потери идут дереву даже когда оно полное.',
          'An attacker with a soul is bound to the tree and loses 1 life a tick until the soul is empty; the tree takes it even when it is full.'),
         ('Дикі вогники з дерева виходять, лише коли в ньому понад 900 життя, і кожен коштує дереву своєї душі.',
          'Дикие огоньки из дерева выходят, лишь когда в нём больше 900 жизни, и каждый стоит дереву своей души.',
          'Wild wisps leave the tree only while it holds over 900 life, and each costs the tree its own soul.'))
    b.p(('Живі рослини час від часу пускають <b>есенцію природи</b> — її видно лише з природним зором. Вона тече по ланцюжку рослин у вівтар Nature (@nature).',
         'Живые растения время от времени выпускают <b>эссенцию природы</b> — её видно лишь природным зрением. Она течёт по цепочке растений в алтарь Nature (@nature).',
         'Living plants release <b>nature essence</b> now and then, visible only with nature sight. It flows along a chain of plants into a Nature altar (@nature).'))
    b.p(('Насіння падає з дерев. Насіння колосся, квітів і кущів та спори грибів робить кухонний модуль Seedmaker (@build).',
         'Семена падают с деревьев. Семена колосьев, цветов и кустов и споры грибов делает кухонный модуль Seedmaker (@build).',
         'Trees drop seeds. Seeds of grain, flowers and bushes, and mushroom spores, come from the kitchen Seedmaker (@build).'))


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
        (('{c_landfish} LandFish', '{c_landfish} LandFish', '{c_landfish} LandFish'), ('{i_weak_gem} кожні 5 хв і після смерті', '{i_weak_gem} каждые 5 мин и после смерти', '{i_weak_gem} every 5 min and on death'), ('створюється в алхімії (@alchemy)', 'создаётся в алхимии (@alchemy)', 'made by alchemy (@alchemy)')),
        ('{c_slime} Slime', ('сік при дотику', 'сок при касании', 'sap on touch'), ('зливаються до розміру 8 й діляться від ударів', 'сливаются до размера 8 и делятся от ударов', 'merge up to size 8 and split when hurt')),
        ('{c_ent} Ent', ('+10 соку тим, хто поруч', '+10 сока тем, кто рядом', '+10 sap to those nearby'), ('кусає чужих; здоров\'я від кількості дерева', 'кусает чужих; здоровье от количества дерева', 'bites strangers; health depends on the wood used')),
    ))
    b.ul(('<b>Здоров\'я</b>: курка й LandFish 6, риба 4, бізон 32, акула 48, кажан 2.',
          '<b>Здоровье</b>: курица и LandFish 6, рыба 4, бизон 32, акула 48, летучая мышь 2.',
          '<b>Health</b>: chicken and LandFish 6, fish 4, bison 32, shark 48, bat 2.'),
         ('<b>Верхи.</b> На бізоні чи акулі їхати може будь-хто з тулубом (чужу звірину не обрати, лише нічию). Курку, рибу й LandFish осідлають лише тіла з тулубом феї чи гобліна, а таких тіл у грі немає, тож на практиці їх не осідлати.',
          '<b>Верхом.</b> На бизоне или акуле ехать может любой с туловищем (чужого зверя нельзя, только ничьего). Курицу, рыбу и LandFish седлают лишь тела с туловищем феи или гоблина, а таких тел в игре нет, так что на практике их не оседлать.',
          '<b>Riding.</b> Anyone with a torso can ride a bison or shark (an owned animal only for friends). Chickens, fish and LandFish take only fairy or goblin torsos, and no such body exists in the game, so in practice they cannot be ridden.'),
         ('Дикий бізон перші 3 с не слухається, потім ви керуєте ним лише ліворуч-праворуч (він виконує команди не завжди), ↑ — зіскочити. Коли він рухається, за 3 с після посадки він скидає вершника: приручити його в моді нічим.',
          'Дикий бизон первые 3 с не слушается, потом вы управляете им лишь влево-вправо (он выполняет команды не всегда), ↑ — спрыгнуть. Когда он движется, через 3 с после посадки он сбрасывает наездника: приручить его в моде нечем.',
          'A wild bison ignores you for the first 3 s, then you steer it left and right only (it obeys only some of the time), up jumps off. Once it is moving it throws the rider 3 s after mounting: the mod has no way to tame it.'))


@page('ghosts', ('Привиди та духи', 'Призраки и духи', 'Ghosts and spirits'), ('Що відбувається після смерті', 'Что происходит после смерти', 'What happens after death'),
      ('Привиди', 'Призраки', 'Ghosts'))
def ghosts(b):
    b.figs(('body_soul', ('Привид', 'Призрак', 'Ghost')), ('c_ghost_shard', ('Уламок', 'Осколок', 'Shard')), ('i_torch', ('Смолоскип', 'Факел', 'Torch')))
    b.h(('Ви — привид', 'Вы — призрак', 'You as a ghost'))
    b.ul(('Летите крізь стіни, невразливі для зброї; звичайні гравці вас не бачать.', 'Летаете сквозь стены, неуязвимы для оружия; обычные игроки вас не видят.', 'You fly through walls, weapons cannot hurt you, ordinary players do not see you.'),
         ('Не тиснете кнопок і тримаєте лише речі з ектоплазмовим насиченням.', 'Не жмёте кнопки и держите только вещи с эктоплазмовым насыщением.', 'You press no world buttons and can only hold ectoplasm-infused things.'),
         ('Говорите «по-ектоплазмовому»: чують лише привиди та ті, хто має духовний зір (він же пише привидам повідомленням, що починається з «s »).',
          'Говорите «по-эктоплазменному»: слышат лишь призраки и обладающие духовным зрением (они отвечают сообщением, начинающимся с «s »).',
          'Your chat is spectral: only ghosts and those with spirit sight hear it (they can answer by starting a message with "s ").'),
         ('Ектоплазма тане по 1 кожні 3 с. Скінчиться — з\'явитеся заново.', 'Эктоплазма тает по 1 каждые 3 с. Кончится — появитесь заново.', 'Ectoplasm drains 1 every 3 s. When it is gone you respawn.'),
         ('Якщо темряви більше, ніж 10 × ектоплазми, плату беруть темрявою: 1 темряви замість 1 ектоплазми.',
          'Если тьмы больше, чем 10 × эктоплазмы, плату берут тьмой: 1 тьмы вместо 1 эктоплазмы.',
          'When darkness exceeds 10 × ectoplasm, the upkeep is paid in darkness: 1 darkness instead of 1 ectoplasm.'))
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
         ('Бояться світла (радіус у блоках): ліхтар чи смолоскип — 4; багаття й топка — від 3 до 16 (що більше дров і жару, то ширше); Bright Beacon — 8; Дерево життя — 20; куля вівтаря Light.',
          'Боятся света (радиус в блоках): фонарь или факел — 4; костёр и топка — от 3 до 16 (чем больше дров и жара, тем шире); Bright Beacon — 8; Дерево жизни — 20; шар алтаря Light.',
          'They avoid light (radius in tiles): lantern or torch 4; campfire and hearth 3 to 16 (more fuel and heat, wider); Bright Beacon 8; Life Tree 20; a Light altar orb.'),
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
         ('Кує для свити (меню Abilities): Concentrate Darkness — перлина, 50 темряви; Forge Dark Sword — темний меч, 50 (вбивство ним дає зайву темряву, меч прив\'язаний до кувача); Forge Dark Great-Blade — єдиний на світ Shadow Blade, 200.', 'Куёт для свиты (меню Abilities): Concentrate Darkness — жемчужина, 50 тьмы; Forge Dark Sword — тёмный меч, 50 (убийство им даёт лишнюю тьму, меч привязан к кузнецу); Forge Dark Great-Blade — единственный в мире Shadow Blade, 200.', 'It forges for followers (Abilities menu): Concentrate Darkness, a pearl for 50 darkness; Forge Dark Sword, a dark sword for 50 (kills with it grant extra darkness, and the sword is bound to its forger); Forge Dark Great-Blade, the only Shadow Blade in the world, for 200.'),
         ('Гинучи, залишає нове темне осердя.', 'Погибая, оставляет новое тёмное ядро.', 'When it dies it leaves a new dark core.'),
         ('Здоров\'я 100. Стартує з 1000 темряви й гине, коли вона скінчиться; при появі випускає вісім хвиль темряви. Лікується по 1 здоров\'я за 14 тіків ціною 1 темряви.',
          'Здоровье 100. Стартует с 1000 тьмы и гибнет, когда она кончится; при появлении выпускает восемь волн тьмы. Лечится по 1 здоровью за 14 тиков ценой 1 тьмы.',
          'Health 100. It starts with 1000 darkness and dies when it is gone; on arrival it releases eight waves of darkness. It heals 1 health every 14 ticks for 1 darkness.'),
         ('Крізь стіни проходить лише там, де темно (світло ≤ 64) або у воді; на світлі стіни її зупиняють, а темрява тане по 1 за 20 с. Не стикається з іншими тілами.',
          'Сквозь стены проходит лишь там, где темно (свет ≤ 64) или в воде; на свету стены её останавливают, а тьма тает по 1 за 20 с. Не сталкивается с другими телами.',
          'It passes through walls only where it is dark (light ≤ 64) or in water; in the light walls stop it and darkness drains 1 every 20 s. It collides with no other body.'),
         ('ЛКМ — залп із п\'яти <b>Persistent Orb</b> (кожні 1/3 с по одній, 1 темряви за залп): куля пролітає крізь ворогів, прилипає до рельєфу на 10 с, шкодить дотиком і вибухає від щупальця. ПКМ — щупальце Tendrils of Pain раз на 0.5 с, від 10 темряви, 1 темряви за раз. Світловий промінь знімає темряву (десята частина дози за раз).',
          'ЛКМ — залп из пяти <b>Persistent Orb</b> (каждые 1/3 с по одному, 1 тьмы за залп): шар пролетает сквозь врагов, прилипает к рельефу на 10 с, вредит касанием и взрывается от щупальца. ПКМ — щупальце Tendrils of Pain раз в 0.5 с, от 10 тьмы, 1 тьмы за раз. Луч света снимает тьму (десятая доля дозы за раз).',
          'Left click fires a volley of five <b>Persistent Orbs</b> (one every 1/3 s, 1 darkness per volley): an orb passes through enemies, sticks to terrain for 10 s, hurts on contact and detonates from a tendril. Right click throws Tendrils of Pain every 0.5 s, from 10 darkness up, 1 darkness each. Beams of light strip darkness (a tenth of a dose at a time).'))
    b.h(('Золота істота', 'Золотое существо', 'The golden being'))
    b.figs(('c_golden_being', ''))
    b.ul(('Як стати: торкнутися кулі Light-вівтаря з 1000 золота (@altar).', 'Как стать: коснуться шара Light-алтаря с 1000 золота (@altar).', 'Touch a Light altar orb holding 1000 gold (@altar) to become one.'),
         ('Світловий зір, потужність світлових заклять ×5, темрява на нього не діє. ЛКМ — довгий промінь, що палить темних і лікує інших.',
          'Световое зрение, мощь световых заклинаний ×5, тьма на него не действует. ЛКМ — длинный луч, жгущий тёмных и лечащий остальных.',
          'Light sight, light spells ×5, immune to darkness. Left click fires a long beam that sears the dark and heals the rest.'),
         ('Набирає світло з куль вівтарів поруч, перелітає до них, викликає Golden Fish.', 'Набирает свет из шаров алтарей рядом, перелетает к ним, призывает Golden Fish.', 'Draws light from nearby orbs, flies to them, summons Golden Fish.'),
         ('Здоров\'я 1000, власне світло радіусом 16 блоків, нейтральна команда. Промінь б\'є на 100 блоків, ширшає, поки ви тримаєте ЛКМ, і коштує 1 світла за секунду.',
          'Здоровье 1000, собственный свет радиусом 16 блоков, нейтральная команда. Луч бьёт на 100 блоков, расширяется, пока вы держите ЛКМ, и стоит 1 света в секунду.',
          'Health 1000, its own light with a 16-tile radius, a neutral team. The beam reaches 100 tiles, widens while you hold left click and costs 1 light a second.'),
         ('Кажанів, темний стовп і злих привидів промінь шкодить (злий привид гине від будь-якого дотику, кажан отримує подвійно); решті віддає до 100 лікування за імпульс. Світло шкодить істоті темряви й тим, у кого понад 100 крові чи є темрява. Промінь у кулю вівтаря додає їй по 1 світла за секунду.',
          'Летучих мышей, тёмный столб и злых призраков луч ранит (злой призрак гибнет от любого касания, мышь получает вдвое); остальных лечит до 100 за импульс. Свет вредит существу тьмы и тем, у кого больше 100 крови или есть тьма. Луч в шар алтаря добавляет ему по 1 света в секунду.',
          'The beam hurts bats, the dark pillar and evil ghosts (an evil ghost dies at any touch, a bat takes double); everything else is restored for up to 100 a pulse. Light harms the dark being and anyone with over 100 blood or any darkness. Aimed at an altar orb it adds 1 light a second.'))
    b.h(('Істота природи', 'Существо природы', 'The nature being'))
    b.figs(('c_nature_being', ''))
    b.ul(('Як стати: лише випадково, коли згасає привид (шанс 1 з 20), якщо на сервері не менше 10 гравців, на карті є рослини й такої істоти (чи її могили) ще немає. З\'являється в найщільнішому скупченні рослин. Коштує одне життя; вийшли з сервера — істота гине.',
          'Как стать: только случайно, когда угасает призрак (шанс 1 из 20), если на сервере не меньше 10 игроков, на карте есть растения и такого существа (или его могилы) ещё нет. Появляется в самом плотном скоплении растений. Стоит одну жизнь; вышли с сервера — существо гибнет.',
          'Only by chance when a ghost fades (1 in 20), if the server has at least 10 players, the map has plants and no such being (or its grave) exists. It appears in the densest cluster of plants. It costs a life; if you leave the server it dies.'),
         ('Невидима для звичайних очей. Рухаючись, набирає «flow»; ЛКМ притягує ним предмети. Накладає природні закляття й Summon: Druid.',
          'Невидима обычному глазу. Двигаясь, набирает «flow»; ЛКМ притягивает им предметы. Колдует заклинания природы и Summon: Druid.',
          'Invisible to ordinary eyes. Moving gathers "flow", which pulls objects with left click. It casts nature spells and Summon: Druid.'),
         ('Здоров\'я 10; на відкритому повітрі помалу лікується. Літає крізь стіни й рельєф, бачить привидів і есенцію природи, має планки Nature і Flow. Кожні 4 px руху дають 1 flow; ЛКМ тягне до курсора (радіус 4 блоки) вільні предмети, по 1 flow за такт.',
          'Здоровье 10; на открытом воздухе понемногу лечится. Летает сквозь стены и рельеф, видит призраков и эссенцию природы, имеет полоски Nature и Flow. Каждые 4 px движения дают 1 flow; ЛКМ тянет к курсору (радиус 4 блока) свободные предметы, по 1 flow за такт.',
          'Health 10; it slowly heals in open air. It flies through walls and ground, sees ghosts and nature essence, and has Nature and Flow bars. Every 4 px of movement gives 1 flow; left click drags loose objects toward the cursor (4-tile radius) for 1 flow a tick.'))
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
        ('{=AscendIcon} Ascend', ('лишилося в коді як заклинання посохів, але вивчити його не можна', 'осталось в коде как заклинание посохов, но изучить его нельзя', 'kept in the code as a staff spell, but it cannot be studied')),
        ('{=ImbueCorpse} Imbue: Corpse, {=GuardianSwitch} Guardian\'s Switch', ('перше вимагає «memories», яких ніхто не дає; друге — лише для прив\'язаного привида-канібала', 'первое требует «memories», которых никто не даёт; второе — только для привязанного призрака-каннибала', 'the first needs "memories" nothing grants; the second is only for a tethered cannibal ghost')),
        ('{=CorruptOrb} Persistent Orb, {=CorruptTendril} Tendrils of Pain, {i_dark_staff} Greater Dark Staff', ('на панель заклять їх ніхто не отримує: Persistent Orb б\'є ще й Dark Staff, а Tendrils і Greater Dark Staff — лише істота темряви', 'на панель заклинаний их никто не получает: Persistent Orb бьёт ещё и Dark Staff, а Tendrils и Greater Dark Staff — только существо тьмы', 'nobody gets them for the hotbar: a Dark Staff also fires the Persistent Orb, while Tendrils and the Greater Dark Staff belong to the dark being only')),
        (('Закляття Flow', 'Заклинания Flow', 'Flow spells'), ('лише Flow Vision, і той лише з книги; вівтар Flow нічого не робить', 'только Flow Vision, и то лишь из книги; алтарь Flow ничего не делает', 'only Flow Vision, and only from a book; the Flow altar does nothing')),
        ('{body_fairy} {body_goblin} {body_gnome}', ('тіла без джерела', 'тела без источника', 'bodies with no source')),
        ('{i_mat_bullet}', ('виливаються, але стріляти ними нічим', 'отливаются, но стрелять ими нечем', 'can be cast but nothing fires them')),
        ('Volatiles, Ekonomy, Mechanics, Minting', ('технології без застосування або без рецепта', 'технологии без применения или рецепта', 'tech with no use or no recipe')),
        ('{i_drill} {i_pirate_hat}', ('не крафтяться й не продаються', 'не крафтятся и не продаются', 'neither crafted nor sold')),
        (('Могила природи', 'Могила природы', 'Nature\'s Grave'), ('мала б з\'являтися, коли гине «викликана» істота природи, але ніщо не виставляє цей прапор: вона перетворила б усі рослини на колючки, відкопала б шахту до дна й розривала б усе в радіусі 20 блоків', 'должна была бы появляться, когда гибнет «призванное» существо природы, но ничто не ставит этот флаг: она превратила бы все растения в колючки, прорыла бы шахту до дна и рвала бы всё в радиусе 20 блоков', 'would appear when a "summoned" nature being dies, but nothing sets that flag: it would turn every plant into thorns, dig a shaft to the bottom and gib everything within 20 tiles')),
        (('Метеорити', 'Метеориты', 'Meteors'), ('їхню появу вимкнено в коді погоди', 'их появление выключено в коде погоды', 'their spawning is commented out in the weather script')),
        (('Торговий пост, монети', 'Торговый пост, монеты', 'Trading post, coins'), ('згенерована карта не має посту', 'на сгенерированной карте поста нет', 'the generated map has no post')),
        (('Мана-жили та кристали', 'Мана-жилы и кристаллы', 'Mana deposits and crystals'), ('бувають лише на готових картах, яких немає', 'бывают только на готовых картах, которых нет', 'only hand-made maps have them, and there are none')),
        (('Конвеєр, підйомник, дроппер, авто-пила', 'Конвейер, подъёмник, дроппер, авто-пила', 'Conveyor, climber, dropper, auto-saw'), ('блоби є, меню будівництва їх не пропонує', 'блобы есть, меню стройки их не предлагает', 'the blobs exist but no menu builds them')),
    ))
    b.h(('Неперевірене', 'Непроверенное', 'Unverified'))
    b.ul(('Як саме голем зі штучною головою обирає, кого слухати: налаштування наказів схоже, не підключене.',
          'Как именно голем с искусственной головой выбирает, кого слушать: настройка приказов похоже, не подключена.',
          'How a golem with an artificial head picks whom to obey: the order settings seem not to be wired up.'),
         ('Точні швидкості ударів і відчуття керування.', 'Точные скорости ударов и ощущения управления.', 'Exact attack speeds and the feel of the controls.'))

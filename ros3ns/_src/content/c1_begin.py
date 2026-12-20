@page('about', ('Про мод', 'О моде', 'About the mod'),
      ('Що це за мод і чим він не схожий на ваніль', 'Что это за мод и чем он не похож на ваниль',
       'What the mod is and how it differs from vanilla'))
def about(b):
    b.p(('<b>Realm of Secrets 3</b> — пісочниця-виживання. Тут немає прапорів і переможця: є світ із печерами, '
         'рослинами й руїнами, а ваш персонаж складається з окремих частин тіла, які можна втратити, пришити чи замінити.',
         '<b>Realm of Secrets 3</b> — песочница на выживание. Здесь нет флагов и победителя: есть мир с пещерами, '
         'растениями и руинами, а ваш персонаж состоит из отдельных частей тела, которые можно потерять, пришить или заменить.',
         '<b>Realm of Secrets 3</b> is a survival sandbox. There are no flags or winners: there is a world with caves, '
         'plants and ruins, and your character is made of separate body parts that can be lost, sewn back or replaced.'))
    b.figs(('body_human', ('Людина', 'Человек', 'Human')), ('body_zombie', ('Зомбі', 'Зомби', 'Zombie')),
           ('body_wood', ('Дерево', 'Дерево', 'Wood')), ('body_golem', ('Камінь', 'Камень', 'Stone')),
           ('body_metal', ('Метал', 'Металл', 'Metal')), ('body_gold', ('Золото', 'Золото', 'Gold')))
    b.h(('Головне відмінне від ванілі', 'Главные отличия от ванили', 'What is different from vanilla'))
    b.ul(('<b>Тіло.</b> Голова, тулуб, дві руки, дві ноги й серце — кожне зі своїм здоров\'ям. Втрачену частину видно одразу: без ноги ви повільніші, без обох рук нічого не візьмете. @health',
          '<b>Тело.</b> Голова, туловище, две руки, две ноги и сердце — у каждого своё здоровье. Потерянную часть видно сразу: без ноги вы медленнее, без обеих рук ничего не возьмёте. @health',
          '<b>Body.</b> Head, torso, two arms, two legs and a heart, each with its own health. A lost part shows at once: with no leg you are slower, with no arms you cannot hold anything. @health'),
         ('<b>Обидві руки окремо.</b> ЛКМ — головна рука, ПКМ — друга. У кожній своя зброя чи інструмент. @controls',
          '<b>Обе руки по отдельности.</b> ЛКМ — главная рука, ПКМ — вторая. В каждой своё оружие или инструмент. @controls',
          '<b>Two separate hands.</b> Left click is the main hand, right click the off hand, each with its own weapon or tool. @controls'),
         ('<b>Три запаси поживності.</b> М\'ясо, зелень і крохмаль витрачаються окремо, а голод калічить тіло. @food',
          '<b>Три запаса питательности.</b> Мясо, зелень и крахмал тратятся по отдельности, а голод калечит тело. @food',
          '<b>Three nutrition stores.</b> Meat, plant and starch are spent separately, and starvation damages the body. @food'),
         ('<b>Ремесло з палиці.</b> Майже все починається з палиці й сокирки: від киянки до багаття й бази. @craft',
          '<b>Ремесло с палки.</b> Почти всё начинается с палки и топорика: от киянки до костра и базы. @craft',
          '<b>Crafting from a stick.</b> Almost everything starts with a stick and a hatchet: from a mallet to a campfire and a base. @craft'),
         ('<b>Ніч небезпечна.</b> Темно, холодно, а злі істоти сильніші. @night',
          '<b>Ночь опасна.</b> Темно, холодно, а злые существа сильнее. @night',
          '<b>The night is dangerous.</b> It is dark and cold, and hostile creatures are stronger. @night'))
    b.note(('Ця вікі — для тих, хто тільки починає. Вона розповідає, як освоїтися, і не розкриває всіх таємниць світу: решту краще відкривати самому.',
            'Эта вики — для тех, кто только начинает. Она рассказывает, как освоиться, и не раскрывает всех тайн мира: остальное лучше открывать самому.',
            'This wiki is for people who are just starting. It explains how to find your feet and does not give away every secret of the world: the rest is better discovered yourself.'))
    b.h(('Команди та стосунки', 'Команды и отношения', 'Teams and relations'))
    b.p(('Кожен гравець з\'являється в нейтральній «команді» з одного себе. Дружбу оголошують вручну: відкрийте інвентар біля '
         'іншого гравця (до 128 px) і в меню <b>Alliances</b> оберіть Enemy, Neutral чи Ally. Діє найгірша з двох оцінок: '
         'союзниками ви стаєте лише тоді, коли обидва натиснули Ally.',
         'Каждый игрок появляется в нейтральной «команде» из одного себя. Дружбу объявляют вручную: откройте инвентарь рядом '
         'с другим игроком (до 128 px) и в меню <b>Alliances</b> выберите Enemy, Neutral или Ally. Действует худшая из двух оценок: '
         'союзниками вы становитесь только когда оба нажали Ally.',
         'Every player spawns in a neutral "team" of their own. Friendship is declared by hand: open your inventory near another '
         'player (within 128 px) and pick Enemy, Neutral or Ally in the <b>Alliances</b> menu. The worse of the two stances counts: '
         'you are allies only when both pressed Ally.'))
    b.table((('Що', 'Что', 'What'), ('Ворог', 'Враг', 'Enemy'), ('Нейтрал', 'Нейтрал', 'Neutral'), ('Союзник', 'Союзник', 'Ally')),
            ((('Чужі двері (дерев\'яні)', 'Чужие двери (деревянные)', 'Someone\'s wooden door'), '—', ('відчиняються', 'открываются', 'open'), ('відчиняються', 'открываются', 'open')),
             (('Чужі металеві двері, скриня', 'Чужие металлические двери, сундук', 'Metal door, chest'), '—', '—', ('відчиняються', 'открываются', 'open')),
             (('Чужі шипи', 'Чужие шипы', 'Their spikes'), ('колють вас', 'колют вас', 'stab you'), '—', '—'),
             (('Ваші стріли', 'Ваши стрелы', 'Your arrows'), ('ранять', 'ранят', 'hurt'), ('ранять', 'ранят', 'hurt'), ('не шкодять', 'не вредят', 'harmless')),
             (('Дерев\'яні платформи', 'Деревянные платформы', 'Wooden platforms'), ('ламаються', 'ломаются', 'breakable'), ('ламаються', 'ломаются', 'breakable'), ('ламаються', 'ломаются', 'breakable'))))


@page('start', ('Швидкий старт', 'Быстрый старт', 'Quick start'),
      ('Перші кроки нового гравця', 'Первые шаги нового игрока', 'First steps for a new player'))
def start(b):
    b.h(('Клас і спорядження', 'Класс и снаряжение', 'Class and starting gear'))
    b.figs(('i_mallet', 'Mallet'), ('i_hachet', 'Hatchet'), ('i_rag_shirt', 'Rag shirt'), ('i_torch', ('Смолоскип (уночі)', 'Факел (ночью)', 'Torch (at night)')))
    b.ul(('Перед кожним новим життям відкривається меню «Choose a class». Клас коштує 0, 1 або 3 життя; спорядження — у таблиці нижче. Якщо не знаєте, що обрати, беріть <b>Migrant</b>: він безкоштовний.',
          'Перед каждым новым появлением открывается меню «Choose a class». Класс стоит 0, 1 или 3 жизни; снаряжение — в таблице ниже. Если не знаете, что выбрать, берите <b>Migrant</b>: он бесплатный.',
          'Before every fresh spawn a "Choose a class" menu opens. A class costs 0, 1 or 3 lives; the gear is in the table below. If you are unsure, pick <b>Migrant</b>: it is free.'),
         ('Клас Migrant вдень тримає киянку в головній руці, сокирку в другій, лахміття на тулубі (без тепла й захисту) й палицю {i_stick} у наплічнику. Уночі замість киянки в руку лягає смолоскип.',
          'Класс Migrant днём держит киянку в главной руке, топорик во второй, лохмотья на туловище (без тепла и защиты) и палку {i_stick} в рюкзаке. Ночью вместо киянки в руку ложится факел.',
          'The Migrant class holds a mallet in the main hand by day, a hatchet in the off hand, rags on the torso (no warmth, no protection) and a stick {i_stick} in the pack. At night a torch replaces the mallet in your hand.'),
         ('Ви з\'являєтесь на поверхні у випадковому місці.',
          'Вы появляетесь на поверхности в случайном месте.',
          'You appear on the surface at a random spot.'),
         ('<b>Життя.</b> На старті 3; клас забирає стільки, скільки коштує (Migrant і Hermit безкоштовні). Раз на 10 хвилин повертається одне, поки їх менше трьох. Без життів доведеться чекати.',
          '<b>Жизни.</b> На старте 3; класс забирает столько, сколько стоит (Migrant и Hermit бесплатны). Раз в 10 минут возвращается одна, пока их меньше трёх. Без жизней придётся ждать.',
          '<b>Lives.</b> You start with 3 and a class takes as many as it costs (Migrant and Hermit are free). One comes back every 10 minutes while you have fewer than three. With none you wait.'),
         ('Вийшли із сервера — тіло залишається у світі, і після повернення ви вселитесь у нього ж.',
          'Вышли с сервера — тело остаётся в мире, и после возвращения вы вселитесь в него же.',
          'If you disconnect, your body stays in the world and you get it back when you rejoin.'))
    b.table((('Клас', 'Класс', 'Class'), ('Життя', 'Жизни', 'Lives'), ('Спорядження', 'Снаряжение', 'Kit')), (
        ('Migrant', 0, ('лахміття, киянка, сокирка, палиця', 'лохмотья, киянка, топорик, палка', 'rags, mallet, hatchet, stick')),
        ('Hermit', 0, ('лахміття, палиця', 'лохмотья, палка', 'rags, stick')),
        ('Builder', 1, ('сорочка, кам\'яний молот, кам\'яна лопата', 'рубашка, каменный молот, каменная лопата', 'shirt, stone hammer, stone spade')),
        ('Sellsword', 1, ('сорочка, металевий меч', 'рубашка, металлический меч', 'shirt, metal sword')),
        ('Archer', 1, ('сорочка, лук, гак-линка, 60 стріл', 'рубашка, лук, крюк-верёвка, 60 стрел', 'shirt, bow, grappling hook, 60 arrows')),
    ))
    b.note(('У меню можуть з\'явитися й інші класи — вони відкриваються під час гри. Спершу вистачить п\'яти вище.',
            'В меню могут появиться и другие классы — они открываются по ходу игры. Сначала хватит пяти выше.',
            'Other classes may show up in the menu: they unlock as you play. The five above are enough at first.'))
    b.h(('Перші 15 хвилин', 'Первые 15 минут', 'The first 15 minutes'))
    b.ol(('Рубайте дерева сокиркою: колоди й палиці. Колоду порубайте сокиркою — отримаєте дерево (<code>wood</code>).',
          'Рубите деревья топориком: брёвна и палки. Бревно порубите топориком — получите дерево (<code>wood</code>).',
          'Chop trees with the hatchet for logs and sticks; chop a log for wood.'),
         ('Візьміть палицю {i_stick} в руки й натисніть «Create»: сокирка, киянка, спис, багаття та інше. @craft',
          'Возьмите палку {i_stick} в руки и нажмите «Create»: топорик, киянка, копьё, костёр и прочее. @craft',
          'Hold a stick {i_stick} and press "Create": hatchet, mallet, spear, campfire and more. @craft'),
         ('Киянкою поставте <b>Wooden Base</b> {b_wood_base} (50 дерева), а на ній — стіл, ліжко, полицю, скриню чи кухню. @craft',
          'Киянкой поставьте <b>Wooden Base</b> {b_wood_base} (50 дерева), а на ней — стол, кровать, полку, сундук или кухню. @craft',
          'With the mallet place a <b>Wooden Base</b> {b_wood_base} (50 wood) and turn it into a table, bed, shelf, chest or kitchen. @craft'),
         ('Поставте поруч багаття: уночі темно й холодно. @night',
          'Поставьте рядом костёр: ночью темно и холодно. @night',
          'Keep a fire nearby: nights are dark and cold. @night'),
         ('Знайдіть їжу: яйця, зерно, гриби, рибу. Голод поступово калічить кінцівки. @food',
          'Найдите еду: яйца, зерно, грибы, рыбу. Голод постепенно калечит конечности. @food',
          'Find food: eggs, grain, mushrooms, fish. Hunger slowly ruins your limbs. @food'),
         ('Дослідіть печери й руїни, але не заходьте надто далеко, поки не вмієте лікуватися. @health',
          'Исследуйте пещеры и руины, но не заходите слишком далеко, пока не умеете лечиться. @health',
          'Explore caves and ruins, but do not go too far until you know how to heal. @health'))
    b.note(('<b>Де взяти камінь без кайла.</b> Кайла на старті немає. Споряджена палиця {i_stick} (повний заряд удару) теж довбає породу: по 1 каменю з блока й зрідка руда. Лопата {i_spade} копає краще.',
            '<b>Где взять камень без кирки.</b> Кирки на старте нет. Экипированная палка {i_stick} (полный замах) тоже долбит породу: по 1 камню с блока и изредка руда. Лопата {i_spade} копает лучше.',
            '<b>Stone without a pickaxe.</b> You start without one. An equipped stick {i_stick} (fully charged) also breaks rock: 1 stone per block and now and then ore. A spade {i_spade} digs better.'))
    b.h(('Що вбиває новачків', 'Что убивает новичков', 'What kills newcomers'))
    b.ul(('<b>Кровотеча</b> від уколів і порізів. Тканина {i_cloth} зупиняє її кнопкою Bandage. @health',
          '<b>Кровотечение</b> от уколов и порезов. Ткань {i_cloth} останавливает его кнопкой Bandage. @health',
          '<b>Bleeding</b> from stabs and cuts. A piece of cloth {i_cloth} stops it with the Bandage button. @health'),
         ('<b>Вода.</b> Повітря вистачає на кілька секунд, далі тіло тоне.',
          '<b>Вода.</b> Воздуха хватает на несколько секунд, дальше тело тонет.',
          '<b>Water.</b> Your air lasts a few seconds, then you drown.'),
         ('<b>Вогонь і холод.</b> Перегрів палить, нуль температури заморожує на місці.',
          '<b>Огонь и холод.</b> Перегрев жжёт, нулевая температура замораживает на месте.',
          '<b>Fire and cold.</b> Overheating burns you, temperature zero freezes you in place.'),
         ('<b>Ніч.</b> З 21:00 до 06:00 світ небезпечніший, а зомбі сильніші. @night',
          '<b>Ночь.</b> С 21:00 до 06:00 мир опаснее, а зомби сильнее. @night',
          '<b>Night.</b> From 21:00 to 06:00 the world is more dangerous and zombies are stronger. @night'),
         ('<b>Стартові речі тимчасові.</b> Викинуті чи зняті киянка, смолоскип, сокирка, палиця й лахміття зникають за хвилину.',
          '<b>Стартовые вещи временные.</b> Выброшенные или снятые киянка, факел, топорик, палка и лохмотья исчезают через минуту.',
          '<b>Starter gear is temporary.</b> A dropped or removed mallet, torch, hatchet, stick or rag shirt vanishes after a minute.'),
         ('<b>Лахміття не гріє.</b> Голе тіло (30) мерзне й рухається повільніше, поки не вдягнете справжню сорочку чи шапку Beanie або не станете біля вогню.',
          '<b>Лохмотья не греют.</b> Голое тело (30) мёрзнет и двигается медленнее, пока не оденете настоящую рубашку или шапку Beanie или не встанете у огня.',
          '<b>Rags give no warmth.</b> A bare body (30) is cold and slow until you wear a real shirt or a Beanie, or stand by a fire.'))


@page('controls', ('Керування та інвентар', 'Управление и инвентарь', 'Controls and inventory'),
      ('Руки, слоти, інвентар', 'Руки, слоты, инвентарь', 'Hands, slots, inventory'), ('Керування', 'Управление', 'Controls'))
def controls(b):
    b.h(('Слоти спорядження', 'Слоты снаряжения', 'Equipment slots'))
    b.p(('Річ у наплічнику ще не вдягнена. Відкрийте інвентар і, тримаючи її, клацніть слот. Порожній слот знімає річ.',
         'Вещь в рюкзаке ещё не надета. Откройте инвентарь и, держа её, щёлкните слот. Пустой слот снимает вещь.',
         'A carried item is not equipped yet. Open the inventory and, while holding it, click the slot. An empty slot takes it off.'))
    b.table((('Слот', 'Слот', 'Slot'), ('Що туди йде', 'Что туда идёт', 'What goes there'), ('Використання', 'Использование', 'Use')),
            ((('Головна рука', 'Главная рука', 'Main hand'), ('зброя, інструмент', 'оружие, инструмент', 'weapon, tool'), ('ЛКМ', 'ЛКМ', 'LMB')),
             (('Друга рука', 'Вторая рука', 'Off hand'), ('зброя, щит, гак-линка', 'оружие, щит, крюк-верёвка', 'weapon, shield, grapple'), ('ПКМ', 'ПКМ', 'RMB')),
             (('Тулуб', 'Туловище', 'Torso'), ('сорочка або обладунок', 'рубашка или доспех', 'shirt or armour'), '—'),
             (('Голова', 'Голова', 'Head'), ('шапка чи шолом', 'шапка или шлем', 'hat or helmet'), '—'),
             (('Пояс', 'Пояс', 'Waist'), ('будь-що дрібне, напр. ліхтар', 'любая мелочь, напр. фонарь', 'any item, e.g. a lantern'), '—')))
    b.note(('Велике лезо {i_metal_blade} займає обидві руки.',
            'Большой клинок {i_metal_blade} занимает обе руки.',
            'A great blade {i_metal_blade} takes both hands.'))
    b.h(('Без рук, без ніг', 'Без рук, без ног', 'Missing limbs'))
    b.ul(('Без жодної руки ви не можете тримати речі й тиснути кнопки у світі.',
          'Без единой руки вы не можете держать вещи и нажимать кнопки в мире.',
          'With no usable arms you cannot hold things or press world buttons.'),
         ('Без ноги ви повільніші й нижче стрибаєте; без обох повзете.',
          'Без ноги вы медленнее и ниже прыгаете; без обеих ползёте.',
          'Losing a leg slows you and weakens your jump; without both you crawl.'))
    b.h(('Панель швидкого доступу', 'Панель быстрого доступа', 'Hotbar'))
    b.p(('Угорі екрана дев\'ять клітинок, клавіші <b>1–9</b>. Порожня клітинка програє емоцію, як у ванілі. Емоції є також на нумпаді.',
         'Вверху экрана девять клеток, клавиши <b>1–9</b>. Пустая клетка проигрывает эмоцию, как в ванили. Эмоции есть и на нумпаде.',
         'Nine cells at the top of the screen, keys <b>1–9</b>. An empty cell plays an emote as in vanilla. Emotes are also on the numpad.'))

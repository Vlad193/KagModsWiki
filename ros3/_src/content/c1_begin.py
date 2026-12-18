@page('about', ('Про мод', 'О моде', 'About the mod'),
      ('Що це за мод і чим він не схожий на ваніль', 'Что это за мод и чем он не похож на ваниль',
       'What the mod is and how it differs from vanilla'))
def about(b):
    b.p(('<b>Realm of Secrets 3</b> — пісочниця-виживання. Тут немає прапорів, класів і переможця: є світ із печерами, '
         'рослинами й руїнами, а ваш персонаж складається з окремих частин тіла, які можна втратити, пришити чи замінити.',
         '<b>Realm of Secrets 3</b> — песочница на выживание. Здесь нет флагов, классов и победителя: есть мир с пещерами, '
         'растениями и руинами, а ваш персонаж состоит из отдельных частей тела, которые можно потерять, пришить или заменить.',
         '<b>Realm of Secrets 3</b> is a survival sandbox. There are no flags, classes or winners: there is a world with caves, '
         'plants and ruins, and your character is made of separate body parts that can be lost, sewn back or replaced.'))
    b.figs(('body_human', ('Людина', 'Человек', 'Human')), ('body_zombie', ('Зомбі', 'Зомби', 'Zombie')),
           ('body_wood', ('Дерево', 'Дерево', 'Wood')), ('body_golem', ('Камінь', 'Камень', 'Stone')),
           ('body_metal', ('Метал', 'Металл', 'Metal')), ('body_gold', ('Золото', 'Золото', 'Gold')),
           ('body_shadow', ('Тінь', 'Тень', 'Shadow')), ('body_soul', ('Душа', 'Душа', 'Soul')))
    b.h(('Головне відмінне від ванілі', 'Главные отличия от ванили', 'What is different from vanilla'))
    b.ul(('<b>Тіло.</b> Голова, тулуб, дві руки, дві ноги, крила, серце й очі — кожне зі своїм здоров\'ям. @bodies',
          '<b>Тело.</b> Голова, туловище, две руки, две ноги, крылья, сердце и глаза — у каждого своё здоровье. @bodies',
          '<b>Body.</b> Head, torso, two arms, two legs, wings, heart and eyes, each with its own health. @bodies'),
         ('<b>Обидві руки окремо.</b> ЛКМ — головна рука, ПКМ — друга. У кожній своя зброя чи закляття. @controls',
          '<b>Обе руки по отдельности.</b> ЛКМ — главная рука, ПКМ — вторая. В каждой своё оружие или заклинание. @controls',
          '<b>Two separate hands.</b> Left click is the main hand, right click the off hand, each with its own weapon or spell. @controls'),
         ('<b>Магія без меню прокачки.</b> Сім шкіл, кожна живе на своєму ресурсі в тілі; закляття відкриваються самі, коли ресурс доростає. @magic',
          '<b>Магия без меню прокачки.</b> Семь школ, каждая живёт на своём ресурсе в теле; заклинания открываются сами, когда ресурс дорастает. @magic',
          '<b>Magic without a skill tree.</b> Seven schools, each fed by its own resource in the body; spells unlock by themselves as the resource grows. @magic'),
         ('<b>Наука замість покупки технологій.</b> Предмети розбирають на нотатки, з нотаток складають теорії. @research',
          '<b>Наука вместо покупки технологий.</b> Предметы разбирают на заметки, из заметок складывают теории. @research',
          '<b>Research instead of buying tech.</b> Items are taken apart into notes, notes are combined into theories. @research'),
         ('<b>Смерть — не одразу кінець.</b> Душа стає привидом, тіло можна оживити, а труп із часом встає зомбі. @ghosts',
          '<b>Смерть — не сразу конец.</b> Душа становится призраком, тело можно оживить, а труп со временем встаёт зомби. @ghosts',
          '<b>Death is not the end at once.</b> The soul turns into a ghost, the body can be revived, and a corpse may rise as a zombie. @ghosts'))
    b.ul(('<b>Кожна ніч — подія.</b> Кажани, повінь, кам\'яні велетні, орда зомбі, темний стовп, спека або повітряний замок Корони. @nights',
          '<b>Каждая ночь — событие.</b> Летучие мыши, потоп, каменные великаны, орда зомби, тёмный столб, жара или воздушный замок Короны. @nights',
          '<b>Every night brings an event.</b> Bats, a flood, stone giants, a zombie horde, a dark pillar, a heat wave or the Crown\'s air castle. @nights'))
    b.h(('Команди та стосунки', 'Команды и отношения', 'Teams and relations'))
    b.p(('Кожен гравець з\'являється у власній нейтральній «команді». Дружбу оголошують самі: відкрийте інвентар поруч '
         'з іншим гравцем (до 128 px) і в меню <b>Alliances</b> оберіть Enemy, Neutral чи Ally. Діє найгірша з двох оцінок: '
         'союзники тільки тоді, коли обоє натиснули Ally.',
         'Каждый игрок появляется в собственной нейтральной «команде». Дружбу объявляют сами: откройте инвентарь рядом '
         'с другим игроком (до 128 px) и в меню <b>Alliances</b> выберите Enemy, Neutral или Ally. Действует худшая из двух оценок: '
         'союзники только тогда, когда оба нажали Ally.',
         'Every player spawns in a neutral "team" of their own. Friendship is declared by hand: open your inventory near another '
         'player (within 128 px) and pick Enemy, Neutral or Ally in the <b>Alliances</b> menu. The worse of the two stances counts: '
         'you are allies only when both pressed Ally.'))
    b.table((('Що', 'Что', 'What'), ('Ворог', 'Враг', 'Enemy'), ('Нейтрал', 'Нейтрал', 'Neutral'), ('Союзник', 'Союзник', 'Ally')),
            ((('Чужі двері (дерев\'яні)', 'Чужие двери (деревянные)', 'Someone\'s wooden door'), '—', ('відчиняються', 'открываются', 'open'), ('відчиняються', 'открываются', 'open')),
             (('Чужі металеві двері, скриня', 'Чужие металлические двери, сундук', 'Metal door, chest'), '—', '—', ('доступні', 'доступны', 'usable')),
             (('Будь-який вівтар', 'Любой алтарь', 'Any altar'), ('доступний', 'доступен', 'usable'), ('доступний', 'доступен', 'usable'), ('доступний', 'доступен', 'usable')),
             (('Чужі шипи', 'Чужие шипы', 'Their spikes'), ('колють вас', 'колют вас', 'stab you'), '—', '—'),
             (('Ваші стріли', 'Ваши стрелы', 'Your arrows'), ('ранять', 'ранят', 'hurt'), ('ранять', 'ранят', 'hurt'), ('не ранять', 'не ранят', 'harmless'))))
    b.note(('Власник може закрити свої металеві двері чи скриню навіть від союзників: тримаючи золотий злиток {i_gold_bar}, натисніть «owner-only access». Злиток витрачається.',
            'Владелец может закрыть свои металлические двери или сундук даже от союзников: держа золотой слиток {i_gold_bar}, нажмите «owner-only access». Слиток тратится.',
            'An owner can lock their metal door or chest even against allies: hold a gold bar {i_gold_bar} and press "owner-only access". The bar is spent.'))


@page('start', ('Швидкий старт', 'Быстрый старт', 'Quick start'),
      ('Перші кроки нового гравця', 'Первые шаги нового игрока', 'First steps for a new player'))
def start(b):
    b.h(('З чим ви з\'являєтесь', 'С чем вы появляетесь', 'What you spawn with'))
    b.figs(('i_mallet', 'Mallet'), ('i_hachet', 'Hatchet'), ('i_rag_shirt', 'Rag shirt'), ('i_torch', ('Смолоскип (уночі)', 'Факел (ночью)', 'Torch (at night)')))
    b.ul(('Удень: киянка в головній руці, сокирка в другій, лахміття на тілі (не гріє й не захищає). Уночі замість киянки в руці смолоскип. У інвентарі лежить палиця {i_stick}.',
          'Днём: киянка в главной руке, топорик во второй, лохмотья на теле (не греют и не защищают). Ночью вместо киянки в руке факел. В инвентаре лежит палка {i_stick}.',
          'By day: a mallet in the main hand, a hatchet in the off hand, rags on the torso (no warmth, no protection). At night a torch replaces the mallet in your hand. A stick {i_stick} waits in the pack.'),
         ('Ви з\'являєтесь на поверхні у випадковому безпечному місці.', 'Вы появляетесь на поверхности в случайном безопасном месте.', 'You appear on the surface at a random safe spot.'),
         ('<b>Життя.</b> На старті 4, поява забирає одне. Раз на 10 хвилин повертається одне, поки їх менше трьох. Без життів треба чекати.',
          '<b>Жизни.</b> На старте 4, появление забирает одну. Раз в 10 минут возвращается одна, пока их меньше трёх. Без жизней придётся ждать.',
          '<b>Lives.</b> You start with 4 and each spawn costs one. One comes back every 10 minutes while you have fewer than three. With none you wait.'),
         ('Вийшли з сервера — тіло лишається у світі, і після повернення ви в нього ж і вселитесь.',
          'Вышли с сервера — тело остаётся в мире, и после возвращения вы вселитесь в него же.',
          'If you disconnect, your body stays in the world and you get it back when you rejoin.'))
    b.h(('Перші 15 хвилин', 'Первые 15 минут', 'The first 15 minutes'))
    b.ol(('Рубайте дерева сокирою: колоди й палиці. Колоду порубайте сокирою — отримаєте дерево (<code>wood</code>).',
          'Рубите деревья топором: брёвна и палки. Бревно порубите топором — получите дерево (<code>wood</code>).',
          'Chop trees with the hatchet for logs and sticks; chop a log for wood.'),
         ('Візьміть палицю {i_stick} в руки й натисніть «Create»: сокира, молоток, спис, посох, оберіг або багаття. @recipes',
          'Возьмите палку {i_stick} в руки и нажмите «Create»: топор, киянка, копьё, посох, оберег или костёр. @recipes',
          'Hold a stick {i_stick} and press "Create": hatchet, mallet, spear, staff, ward or campfire. @recipes'),
         ('Молотком поставте <b>Wooden Base</b> {b_wood_base} (50 дерева), а на ній — стіл, ліжко, полицю, скриню чи кухню. @build',
          'Киянкой поставьте <b>Wooden Base</b> {b_wood_base} (50 дерева), а на ней — стол, кровать, полку, сундук или кухню. @build',
          'With the mallet place a <b>Wooden Base</b> {b_wood_base} (50 wood) and turn it into a table, bed, shelf, chest or kitchen. @build'),
         ('Поставте поруч багаття: уночі темно, холодно, а в темряві бродять злі духи. @ghosts',
          'Поставьте рядом костёр: ночью темно, холодно, а в темноте бродят злые духи. @ghosts',
          'Keep a fire nearby: nights are dark and cold, and evil spirits roam the dark. @ghosts'),
         ('Знайдіть їжу: яйця, зерно, гриби, рибу. Голод поволі калічить кінцівки. @food',
          'Найдите еду: яйца, зерно, грибы, рыбу. Голод постепенно калечит конечности. @food',
          'Find food: eggs, grain, mushrooms, fish. Hunger slowly ruins your limbs. @food'),
         ('Далі обирайте: камінь і метал (@metal), наука (@research) чи магія (@spells).',
          'Дальше выбирайте: камень и металл (@metal), наука (@research) или магия (@spells).',
          'Then choose a path: stone and metal (@metal), research (@research) or magic (@spells).'))
    b.note(('<b>Де взяти камінь без кайла.</b> Кайла на старті немає, його кують із металу. Споряджена палиця {i_stick} (повний заряд удару) теж довбає породу: по 1 каменю з блока й зрідка руда. Лопата {i_spade} довбає повноцінно.',
            '<b>Где взять камень без кирки.</b> Кирки на старте нет, её куют из металла. Экипированная палка {i_stick} (полный замах) тоже долбит породу: по 1 камню с блока и изредка руда. Лопата {i_spade} копает полноценно.',
            '<b>Stone without a pickaxe.</b> You start without one and it has to be forged from metal. An equipped stick {i_stick} (fully charged) also breaks rock: 1 stone per block and now and then ore. A spade {i_spade} digs properly.'))
    b.h(('Що вбиває новачків', 'Что убивает новичков', 'What kills newcomers'))
    b.ul(('<b>Кровотеча</b> від уколів і порізів. Тканина {i_cloth} зупиняє її кнопкою Bandage. @damage',
          '<b>Кровотечение</b> от уколов и порезов. Ткань {i_cloth} останавливает его кнопкой Bandage. @damage',
          '<b>Bleeding</b> from stabs and cuts. A piece of cloth {i_cloth} stops it with the Bandage button. @damage'),
         ('<b>Вода.</b> Повітря вистачає на кілька секунд, далі тіло тоне.',
          '<b>Вода.</b> Воздуха хватает на несколько секунд, дальше тело тонет.',
          '<b>Water.</b> Your air lasts a few seconds, then you drown.'),
         ('<b>Вогонь і холод.</b> Перегрів палить, нуль температури заморожує на місці.',
          '<b>Огонь и холод.</b> Перегрев жжёт, нулевая температура замораживает на месте.',
          '<b>Fire and cold.</b> Overheating burns you, temperature zero freezes you in place.'),
         ('<b>Ніч.</b> З 21:00 до 05:00 щоразу стається випадкова подія (@nights), зомбі сильніші, а злі привиди шукають тих, хто в темряві.',
          '<b>Ночь.</b> С 21:00 до 05:00 каждый раз случается событие (@nights), зомби сильнее, а злые призраки ищут тех, кто в темноте.',
          '<b>Night.</b> From 21:00 to 05:00 a random event strikes (@nights), zombies are stronger and evil ghosts hunt those in the dark.'),
         ('<b>Стартові речі тимчасові.</b> Викинуті чи зняті киянка, смолоскип, сокирка, палиця й лахміття зникають за хвилину. Уночі ви з\'являєтесь зі смолоскипом у руці, а киянка лежить в інвентарі.',
          '<b>Стартовые вещи временные.</b> Выброшенные или снятые киянка, факел, топорик, палка и лохмотья исчезают за минуту. Ночью вы появляетесь с факелом в руке, а киянка лежит в инвентаре.',
          '<b>Starter gear is temporary.</b> A dropped or removed mallet, torch, hatchet, stick or rag shirt vanishes after a minute. A night spawn holds a torch and keeps the mallet in the pack.'),
         ('<b>Лахміття не гріє.</b> Голе тіло (30) мерзне й рухається повільніше, поки не вдягнете справжню сорочку чи шапку Beanie або не станете біля вогню. @damage',
          '<b>Лохмотья не греют.</b> Голое тело (30) мёрзнет и двигается медленнее, пока не наденете настоящую рубашку или шапку Beanie либо не встанете у огня. @damage',
          '<b>Rags give no warmth.</b> A bare body (30) is cold and slow until you wear a real shirt or a Beanie, or stand by a fire. @damage'))


@page('controls', ('Керування та інвентар', 'Управление и инвентарь', 'Controls and inventory'),
      ('Руки, слоти, кнопки заклять', 'Руки, слоты, кнопки заклинаний', 'Hands, slots, spell keys'), ('Керування', 'Управление', 'Controls'))
def controls(b):
    b.h(('Слоти спорядження', 'Слоты снаряжения', 'Equipment slots'))
    b.p(('Річ у руках ще не споряджена. Відкрийте інвентар і, тримаючи її, натисніть потрібний слот. Порожній слот — зняти.',
         'Вещь в руках ещё не экипирована. Откройте инвентарь и, держа её, нажмите нужный слот. Пустой слот — снять.',
         'A carried item is not equipped yet. Open the inventory and, while holding it, click the slot. An empty slot takes it off.'))
    b.table((('Слот', 'Слот', 'Slot'), ('Що туди йде', 'Что туда идёт', 'What goes there'), ('Керування', 'Управление', 'Use')),
            ((('Головна рука', 'Главная рука', 'Main hand'), ('зброя, інструмент, посох', 'оружие, инструмент, посох', 'weapon, tool, staff'), ('ЛКМ', 'ЛКМ', 'LMB')),
             (('Друга рука', 'Вторая рука', 'Off hand'), ('зброя, щит, гак-кішка', 'оружие, щит, крюк-кошка', 'weapon, shield, grapple'), ('ПКМ', 'ПКМ', 'RMB')),
             (('Тулуб', 'Туловище', 'Torso'), ('сорочка або обладунок', 'рубаха или доспех', 'shirt or armour'), '—'),
             (('Голова', 'Голова', 'Head'), ('шапка чи шолом', 'шапка или шлем', 'hat or helmet'), '—'),
             (('Спина', 'Спина', 'Back'), ('оберіг, клітка', 'оберег, клетка', 'ward, cage'), '—'),
             (('Пояс', 'Пояс', 'Waist'), ('будь-яка річ, напр. ліхтар', 'любая вещь, напр. фонарь', 'any item, e.g. a lantern'), '—'),
             (('Ноги', 'Ноги', 'Legs'), ('для них немає речей', 'для них нет вещей', 'there is nothing to wear there'), '—')))
    b.note(('Дворучний меч {i_metal_blade} займає обидві руки. Зачарований кров\'ю предмет зняти не можна.',
            'Двуручный меч {i_metal_blade} занимает обе руки. Зачарованный кровью предмет снять нельзя.',
            'A great blade {i_metal_blade} takes both hands. An item cursed with blood cannot be taken off.'))
    b.h(('Без руки, без ноги', 'Без руки, без ноги', 'Missing limbs'))
    b.ul(('Без обох рук ви не тримаєте предметів і не тиснете кнопок у світі.',
          'Без обеих рук вы не держите предметы и не жмёте кнопки в мире.',
          'With no usable arms you cannot hold things or press world buttons.'),
         ('Без ноги ви повільніші й нижче стрибаєте; без обох — повзаєте.',
          'Без ноги вы медленнее и ниже прыгаете; без обеих — ползаете.',
          'Losing a leg slows you and weakens your jump; without both you crawl.'))
    b.h(('Панель заклять', 'Панель заклинаний', 'Spell hotbar'))
    b.p(('Угорі екрана 9 комірок, клавіші <b>1–9</b>. Заповнюються в інвентарі: у меню <b>Hotbar</b> виберіть комірку, '
         'в <b>Assign to hotbar</b> — закляття. Порожня комірка програє емоцію, як у ванілі. Емоції також на цифровому блоці.',
         'Вверху экрана 9 ячеек, клавиши <b>1–9</b>. Заполняются в инвентаре: в меню <b>Hotbar</b> выберите ячейку, '
         'в <b>Assign to hotbar</b> — заклинание. Пустая ячейка проигрывает эмоцию, как в ванили. Эмоции также на цифровом блоке.',
         'Nine cells at the top of the screen, keys <b>1–9</b>. Fill them in the inventory: pick a cell in <b>Hotbar</b>, then a spell '
         'in <b>Assign to hotbar</b>. An empty cell plays an emote as in vanilla. Emotes are also on the numpad.'))
    b.table((('Тип закляття', 'Тип заклинания', 'Spell type'), ('Як застосувати', 'Как применить', 'How to cast')),
            ((('Рука', 'Рука', 'Hand'), ('вибрати цифрою; тримати ЛКМ/ПКМ порожньою рукою з увімкненим чаклуванням (або з посохом) і відпустити', 'выбрать цифрой; держать ЛКМ/ПКМ пустой рукой с включённым колдовством (или с посохом) и отпустить', 'select by number; hold LMB/RMB with an empty casting hand (or a staff) and release')),
             (('Миттєве', 'Мгновенное', 'Instant'), ('спрацьовує одразу з натисканням цифри', 'срабатывает сразу по нажатию цифры', 'fires as soon as you press the number')),
             (('Утримуване', 'Удерживаемое', 'Held'), ('тримати саму цифру й відпустити', 'держать саму цифру и отпустить', 'hold the number key and release')),
             (('Інвентарне', 'Инвентарное', 'Inventory'), ('кнопка в меню Abilities інвентаря, на панель не ставиться', 'кнопка в меню Abilities инвентаря, на панель не ставится', 'a button in the Abilities menu; it cannot go on the hotbar'))))
    b.note(('Щоб чаклувати голою рукою, натисніть у меню Equipment кнопку «Enable casting» біля порожньої руки. Така рука більше не б\'є кулаком.',
            'Чтобы колдовать голой рукой, нажмите в меню Equipment кнопку «Enable casting» у пустой руки. Такая рука больше не бьёт кулаком.',
            'To cast bare-handed press "Enable casting" next to an empty hand in the Equipment menu. That hand then stops punching.'))

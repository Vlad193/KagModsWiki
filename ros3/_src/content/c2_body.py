@page('bodies', ('Частини тіла', 'Части тела', 'Body parts'),
      ('15 видів плоті й матеріалів, серце, очі', '15 видов плоти и материалов, сердце, глаза', '15 kinds of flesh and material, core, eyes'),
      ('Частини тіла', 'Части тела', 'Body parts'))
def bodies(b):
    b.p(('Тіло має голову, тулуб, дві руки, дві ноги, крила, осердя (серце) й два ока. Кожну частину можна замінити іншим матеріалом. '
         'Здоров\'я кінцівок окреме: рука, нога й тулуб людини мають 4, 6 і 8.',
         'У тела есть голова, туловище, две руки, две ноги, крылья, сердцевина (сердце) и два глаза. Любую часть можно заменить другим материалом. '
         'Здоровье частей раздельное: у человека рука, нога и туловище имеют 4, 6 и 8.',
         'A body has a head, torso, two arms, two legs, wings, a core (heart) and two eyes. Any part can be swapped for another material. '
         'Each part has its own health: a human arm, leg and torso have 4, 6 and 8.'))
    head = (('', '', ''), ('Вид', 'Вид', 'Kind'), ('Рука/голова · нога · тулуб', 'Рука/голова · нога · туловище', 'Arm/head · leg · torso'),
            ('Сила', 'Сила', 'Strength'), ('Швидкість', 'Скорость', 'Speed'), ('Горить', 'Горит', 'Burns'), ('Звідки взяти', 'Откуда взять', 'How to get it'))

    def row(img, name, hp, strength, speed, burns, how):
        return ('{body_%s}' % img, name, hp, strength, speed, burns, how)
    b.table(head, (
        row('human', ('Людська', 'Человеческая', 'Human'), '4 · 6 · 8', '×1', '×1', '×1',
            ('з народження; пришити руку чи ногу {i_flesh_limb}', 'с рождения; пришить руку или ногу {i_flesh_limb}', 'from birth; sew on a {i_flesh_limb} limb')),
        row('pinkflesh', ('Рожева плоть', 'Розовая плоть', 'Pink flesh'), '3 · 5 · 6', '×1', '×1', '×1',
            ('сирий стейк {i_steak}, Hemoric Growth, оберіг крові', 'сырой стейк {i_steak}, Hemoric Growth, оберег крови', 'raw steak {i_steak}, Hemoric Growth, blood ward')),
        row('cannibal', ('Канібал', 'Каннибал', 'Cannibal'), '8 · 12 · 16', '×1.5', '×0.9', '×1',
            ('їсти трупи: кожні 3 трапези — шанс переродити частину', 'есть трупы: каждые 3 трапезы — шанс переродить часть', 'eat corpses: every 3 meals a part may turn')),
        row('zombie', ('Гнила (зомбі)', 'Гнилая (зомби)', 'Rotten (zombie)'), '3 · 5 · 6', '×1', '×1', '×1.5',
            ('гнила кінцівка {i_rotten_limb} або труп, що пролежав', 'гнилая конечность {i_rotten_limb} или пролежавший труп', 'a rotten limb {i_rotten_limb}, or a corpse left too long')),
        row('ghoul', ('Гуль', 'Гуль', 'Ghoul'), '6 · 10 · 13', '×1.5', '×0.9', '×0.5',
            ('частина канібала, яка згнила', 'часть каннибала, которая сгнила', 'a cannibal part that rots')),
        row('wood', ('Дерево', 'Дерево', 'Wood'), '3 · 5 · 6', '×1', '×1.25', '×2',
            ('палиця {i_stick}, колода {i_log} чи 50 дерева; Tranquil Growth', 'палка {i_stick}, бревно {i_log} или 50 дерева; Tranquil Growth', 'stick {i_stick}, log {i_log} or 50 wood; Tranquil Growth')),
        row('golem', ('Камінь', 'Камень', 'Stone'), '6 · 9 · 12', '×1.5', '×0.75', '—',
            ('50 каменю {i_mat_stone}; кам\'яний тулуб зі столу', '50 камня {i_mat_stone}; каменное туловище со стола', '50 stone {i_mat_stone}; stone frame from a table')),
        row('metal', ('Метал', 'Металл', 'Metal'), '8 · 12 · 16', '×1.5', '×0.75', '—',
            ('металевий злиток {i_metal_bar}; тулуб на ковадлі', 'металлический слиток {i_metal_bar}; туловище на наковальне', 'metal bar {i_metal_bar}; torso forged on an anvil')),
        row('gold', ('Золото', 'Золото', 'Gold'), '8 · 12 · 16', '×1.5', '×0.5', '—',
            ('золотий злиток {i_gold_bar}; дотик Golden Fish', 'золотой слиток {i_gold_bar}; касание Golden Fish', 'gold bar {i_gold_bar}; touching a Golden Fish')),
        row('shadow', ('Тінь', 'Тень', 'Shadow'), '4 · 6 · 8', '×1', '×1', '×1',
            ('@dark: Dark Growth; зникає, коли темрява 0', '@dark: Dark Growth; исчезает, когда тьма 0', '@dark: Dark Growth; vanishes when darkness hits 0')),
        row('soul', ('Ефірна', 'Эфирная', 'Ethereal'), '2 · 3 · 4', '—', '—', '—',
            ('виростає на місці втраченої, якщо в вас є ектоплазма', 'вырастает на месте потерянной, если у вас есть эктоплазма', 'fills a missing part while you hold ectoplasm')),
        row('wraith', ('Примарна', 'Призрачная', 'Wraith'), '3 · 5 · 6', '×1', '×1', '×0.5',
            ('@spirit: Ethereal Manifest', '@spirit: Ethereal Manifest', '@spirit: Ethereal Manifest')),
    ))
    b.note(('Ще в коді є тіла феї, гобліна й гнома, але жодна дія їх не створює: @unknown.',
            'Ещё в коде есть тела феи, гоблина и гнома, но ни одно действие их не создаёт: @unknown.',
            'The code also has fairy, goblin and gnome bodies, but nothing creates them: @unknown.'))
    b.figs(('body_fairy', 'Fairy'), ('body_goblin', 'Goblin'), ('body_gnome', 'Gnome'))
    b.h(('Осердя', 'Сердцевина', 'Core'))
    b.table((('Осердя', 'Сердцевина', 'Core'), ('Що означає', 'Что значит', 'Meaning')),
            ((('{i_heart} Серце, що б\'ється', '{i_heart} Бьющееся сердце', '{i_heart} Beating heart'), ('звичайне живе тіло', 'обычное живое тело', 'an ordinary living body')),
             (('{i_heart} Зупинене серце', '{i_heart} Остановленное сердце', '{i_heart} Stopped heart'), ('жива плоть втрачає 0.5 за секунду; з кров\'ю або соком серце запускається знову', 'живая плоть теряет 0.5 в секунду; с кровью или соком сердце запускается снова', 'living flesh loses 0.5 per second; with blood or sap the heart restarts')),
             (('{i_core} Осердя з душею (дерево, камінь, золото)', '{i_core} Ядро с душой (дерево, камень, золото)', '{i_core} Soul core (wood, stone, gold)'), ('оживляє штучне тіло; @altar', 'оживляет искусственное тело', 'animates an artificial body')),
             (('{i_core} Осердя з духом', '{i_core} Ядро с духом', '{i_core} Spirit core'), ('те саме на ектоплазмі', 'то же на эктоплазме', 'the same, powered by ectoplasm'))))
    b.p(('Порожнє осердя {i_core}: зі столу (40 дерева) або вирізане з колоди. Покращення: 50 каменю (вдвічі міцніше), потім золотий злиток (втричі). '
         'Зарядити: принесіть до нього уламок привида {c_ghost_shard} або вогник {c_wisp}.',
         'Пустое ядро {i_core}: со стола (40 дерева) или вырезанное из бревна. Улучшение: 50 камня (вдвое прочнее), затем золотой слиток (втрое). '
         'Зарядить: поднесите к нему осколок призрака {c_ghost_shard} или огонёк {c_wisp}.',
         'An empty core {i_core} comes from a table (40 wood) or is carved from a log. Upgrades: 50 stone (twice as tough), then a gold bar (three times). '
         'Charge it by bringing a ghost shard {c_ghost_shard} or a wisp {c_wisp} to it.'))
    b.h(('Очі', 'Глаза', 'Eyes'))
    b.ul(('<b>Звичайне</b> — з народження.', '<b>Обычный</b> — с рождения.', '<b>Normal</b>: from birth.'),
         ('<b>Випалене</b>: кожен опік голови з шансом 1% псує око. Дає тепловий зір і відкриває школу @heat.',
          '<b>Выжженный</b>: каждый ожог головы с шансом 1% портит глаз. Даёт тепловое зрение и открывает школу @heat.',
          '<b>Seared</b>: every burn to the head has a 1% chance to sear an eye. It grants heat vision and opens the @heat school.'),
         ('<b>Немає ока</b>: довге лікування світлом забирає очі по одному й натомість дає «світловий зір».',
          '<b>Нет глаза</b>: долгое лечение светом забирает глаза по одному и даёт взамен «световое зрение».',
          '<b>No eye</b>: long exposure to restorative light takes the eyes one by one and gives "light vision" instead.'))
    b.note(('Око можна випалити навмисно: маючи натхнення Through Flame (@books), одягніть собі на слот голови запалений ліхтар.',
            'Глаз можно выжечь намеренно: имея вдохновение Through Flame (@books), наденьте себе в слот головы зажжённый фонарь.',
            'You can sear an eye on purpose: with the Through Flame inspiration (@books), put a lit lantern into your own head slot.'))


@page('damage', ('Шкода, кров і смерть', 'Урон, кровь и смерть', 'Damage, blood and death'),
      ('Куди влучає удар, як рятує броня, коли гинуть', 'Куда попадает удар, как спасает броня, когда гибнут', 'Where hits land, what armour does, when you die'),
      ('Шкода', 'Урон', 'Damage'))
def damage(b):
    b.h(('Куди влучає удар', 'Куда попадает удар', 'Where a hit lands'))
    b.table((('Звідки удар', 'Откуда удар', 'Direction'), ('Що страждає', 'Что страдает', 'What is hit')),
            ((('Зверху', 'Сверху', 'From above'), ('голова (якщо її немає — тулуб)', 'голова (если её нет — туловище)', 'head (torso if there is none)')),
             (('Знизу', 'Снизу', 'From below'), ('ноги; колючий удар — одна випадкова', 'ноги; колющий удар — одна случайная', 'legs; a piercing hit takes one at random')),
             (('Збоку, рублячий чи тупий', 'Сбоку, рубящий или тупой', 'From the side, slash or blunt'), ('рука з кращим захистом; якщо на тулубі є захист і в тій руці не щит, шкода ділиться з тулубом', 'рука с лучшей защитой; если на туловище есть защита и в той руке не щит, урон делится с туловищем', 'the better-protected arm; with torso armour and no shield in that hand the damage is split with the torso')),
             (('Збоку, колючий', 'Сбоку, колющий', 'From the side, pierce'), ('тулуб 50%, рука 50%', 'туловище 50%, рука 50%', 'torso 50%, an arm 50%')),
             (('Падіння', 'Падение', 'Fall'), ('ноги', 'ноги', 'legs')),
             (('Вибух', 'Взрыв', 'Explosion'), ('усе, крім голови', 'всё, кроме головы', 'everything but the head'))))
    b.h(('Типи ударів', 'Типы ударов', 'Hit types'))
    b.table((('Тип', 'Тип', 'Type'), ('Чим', 'Чем', 'From'), ('Проти броні', 'Против брони', 'Against armour'), ('Оглушення людини (шкода від 2)', 'Оглушение человека (урон от 2)', 'Stun on the living (2+ damage)')),
            ((('Тупий', 'Тупой', 'Blunt'), ('кулак, молоток, лопата, щит, камінь', 'кулак, молот, лопата, щит, камень', 'fist, hammer, spade, shield, boulder'), ('захист = ½ броні ÷ шкода: чим сильніший удар, тим менше рятує', 'защита = ½ брони ÷ урон: чем сильнее удар, тем меньше спасает', 'defence = ½ armour ÷ damage: the harder the blow, the less it helps'), ('0.5 с', '0.5 с', '0.5 s')),
             (('Колючий', 'Колющий', 'Pierce'), ('спис, піка, ніж, стріла, шипи, укус', 'копьё, пика, нож, стрела, шипы, укус', 'spear, pike, knife, arrow, spikes, bite'), ('якщо сильніший за броню — проходить повністю', 'если сильнее брони — проходит полностью', 'if stronger than the armour, ignores it'), ('0.17 с', '0.17 с', '0.17 s')),
             (('Рублячий', 'Рубящий', 'Hack'), ('сокира, алебарда', 'топор, алебарда', 'axe, halberd'), ('звичайне віднімання', 'обычное вычитание', 'plain subtraction'), ('0.33 с', '0.33 с', '0.33 s')),
             (('Ріжучий', 'Режущий', 'Slash'), ('меч, укус', 'меч, укус', 'sword, bite'), ('звичайне віднімання', 'обычное вычитание', 'plain subtraction'), ('0.07 с', '0.07 с', '0.07 s'))))
    b.p(('Час указано для тулуба; голова — удвічі довше, кінцівка — удвічі коротше. Броня не знімає удар повністю: щонайменше 0.125 проходить завжди. '
         'Захист кожної речі — на сторінці @armour; кожен вагомо заблокований удар зношує обладунок, і зрештою він ламається.',
         'Время указано для туловища; голова — вдвое дольше, конечность — вдвое короче. Броня не снимает удар полностью: хотя бы 0.125 проходит всегда. '
         'Защита каждой вещи — на странице @armour; каждый весомо заблокированный удар изнашивает доспех, и в конце концов он ломается.',
         'Times are for the torso; the head doubles them and a limb halves them. Armour never removes a hit entirely: at least 0.125 gets through. '
         'Protection values are on @armour; every hit the armour really blocks wears it, and in the end it breaks.'))
    b.h(('Втрата кінцівки', 'Потеря конечности', 'Losing a limb'))
    b.p(('На 0 здоров\'я кінцівка з живої плоті перестає слухатися. Щоб відірвати, треба вибити ще: людську руку 3, ногу 2, голову 3, тулуб 12 (у гнилого 4). '
         'Дерев\'яні, кам\'яні, металеві, золоті й примарні руки та ноги відлітають одразу на нулі. Добитий тулуб — тіло зникає, а з нього випадають цілі кінцівки.',
         'На 0 здоровья конечность из живой плоти перестаёт слушаться. Чтобы оторвать, нужно выбить ещё: человеческую руку 3, ногу 2, голову 3, туловище 12 (у гнилого 4). '
         'Деревянные, каменные, металлические, золотые и призрачные руки и ноги отлетают сразу на нуле. Добитое туловище — тело исчезает, из него выпадают целые конечности.',
         'At 0 health a living limb stops obeying. To tear it off you must deal more: 3 for a human arm, 2 for a leg, 3 for the head, 12 for the torso (4 for a rotten one). '
         'Wooden, stone, metal, gold and wraith arms and legs come off right at zero. A finished torso destroys the body, dropping its intact limbs.'))
    b.h(('Кров і сік', 'Кровь и сок', 'Blood and sap'))
    b.ul(('Колючий удар по живій плоті дає кровотечу «шкода × 4», ріжучий — «× 2», відірвана кінцівка — ще 40.',
          'Колющий удар по живой плоти даёт кровотечение «урон × 4», режущий — «× 2», оторванная конечность — ещё 40.',
          'A piercing hit on living flesh adds bleeding of damage × 4, a slash × 2, a torn-off limb 40 more.'),
         ('Поки триває кровотеча, щосекунди витікає 1 крові (або соку). Тканина {i_cloth} знімає 50 одиниць кровотечі.',
          'Пока идёт кровотечение, каждую секунду вытекает 1 крови (или сока). Ткань {i_cloth} снимает 50 единиц кровотечения.',
          'While you bleed, 1 blood (or sap) leaks every second. A cloth {i_cloth} removes 50 bleeding.'),
         ('Немає ні крові, ні соку з природою — смерть. Кров поволі відновлюється з м\'ясної їжі (@food).',
          'Нет ни крови, ни сока с природой — смерть. Кровь понемногу восстанавливается из мясной пищи (@food).',
          'No blood and no sap with nature means death. Blood slowly returns from meat in your stomach (@food).'))
    b.h(('Вода, вогонь, холод', 'Вода, огонь, холод', 'Water, fire, cold'))
    b.ul(('<b>Вода.</b> Живій людині повітря вистачає приблизно на 6 секунд, далі по 1 шкоди. Без живого тулуба дихати не треба.',
          '<b>Вода.</b> Живому человеку воздуха хватает примерно на 6 секунд, дальше по 1 урона. Без живого туловища дышать не нужно.',
          '<b>Water.</b> A living human has about 6 seconds of air, then takes 1 damage at a time. Without a living torso you need no air.'),
         ('<b>Вогонь</b> палить кожну горючу частину окремо; золото, камінь і метал не горять.',
          '<b>Огонь</b> жжёт каждую горючую часть отдельно; золото, камень и металл не горят.',
          '<b>Fire</b> burns every flammable part separately; gold, stone and metal do not burn.'),
         ('<b>Оглушення.</b> Удар, що після броні забрав менше 1 здоров\'я, не оглушує; від 1 до 2 — оглушення вдвічі коротше за вказане в таблиці.',
          '<b>Оглушение.</b> Удар, снявший после брони меньше 1 здоровья, не оглушает; от 1 до 2 — оглушение вдвое короче указанного в таблице.',
          '<b>Stun.</b> A blow that takes less than 1 health after armour does not stun; from 1 to 2 the stun is half what the table says.'),
         ('<b>Температура</b> (голе тіло — 30): нижче 35 живі руки й ноги на 30% повільніші (і лук натягується довше), нижче 10 — удвічі, на 0 заморожені й невразливі, відтаєте по 1 за 5 секунд. '
          '+10 сорочка (не лахміття), +10 шапка Beanie чи Санти, +10 з ліхтарем, +25 біля топки, +10 під ясним небом удень; −25 у воді, −20 під дощем, −10 під мрякою.',
          '<b>Температура</b> (голое тело — 30): ниже 35 живые руки и ноги на 30% медленнее (и лук натягивается дольше), ниже 10 — вдвое, на 0 заморожены и неуязвимы, оттаиваете по 1 за 5 секунд. '
          '+10 рубашка (не лохмотья), +10 шапка Beanie или Санты, +10 с фонарём, +25 у топки, +10 под ясным небом днём; −25 в воде, −20 под дождём, −10 под моросью.',
          '<b>Temperature</b> (a bare body sits at 30): below 35 living arms and legs are 30% slower (and bows draw slower), below 10 half speed, at 0 you freeze solid and cannot be hurt, thawing 1 per 5 s. '
          '+10 shirt (not rags), +10 Beanie or Santa hat, +10 lantern, +25 by a hearth, +10 under a clear day sky; −25 in water, −20 in rain, −10 in drizzle.'))
    b.h(('Коли настає смерть', 'Когда наступает смерть', 'When death comes'))
    b.ul(('Голова перестала бути живою плоттю або не слухається.', 'Голова перестала быть живой плотью или не слушается.', 'The head stops being usable living flesh.'),
         ('Знищений тулуб.', 'Уничтожено туловище.', 'The torso is destroyed.'),
         ('Немає кровообігу (ні крові, ні соку).', 'Нет кровообращения (ни крови, ни сока).', 'No circulation (neither blood nor sap).'))
    b.p(('Душа (life) при смерті перетворюється на ектоплазму, і ви стаєте привидом (@ghosts), поки вона не вичерпається. Потім — нова поява за рахунок життя.',
         'Душа (life) при смерти превращается в эктоплазму, и вы становитесь призраком (@ghosts), пока она не иссякнет. Затем — новое появление за счёт жизни.',
         'On death your soul turns into ectoplasm and you become a ghost (@ghosts) until it runs out. Then you spawn again, spending a life.'))
    b.note(('Труп за 2 хвилини (у воді за 1) гниє в «Rotting Corpse». Ще через 2 хвилини половина трупів (і всі, кого вкусив зомбі) встають мерцями, які вночі полюють здалеку.',
            'Труп за 2 минуты (в воде за 1) гниёт в «Rotting Corpse». Ещё через 2 минуты половина трупов (и все, кого укусил зомби) встают мертвецами, которые ночью охотятся издалека.',
            'After 2 minutes (1 in water) a corpse rots into a "Rotting Corpse". Two minutes later half of them, and everyone a zombie has bitten, rise and hunt far at night.'))


@page('surgery', ('Хірургія та конструкти', 'Хирургия и конструкты', 'Surgery and constructs'),
      ('Відрізати, пришити, вийняти серце, зібрати голема', 'Отрезать, пришить, вынуть сердце, собрать голема', 'Amputate, attach, remove the heart, build a golem'),
      ('Хірургія', 'Хирургия', 'Surgery'))
def surgery(b):
    b.figs(('b_bed', ('Ліжко', 'Кровать', 'Bed')), ('b_table', ('Стіл', 'Стол', 'Table')), ('altar_plain', ('Вівтар', 'Алтарь', 'Altar')))
    b.ol(('Пацієнт лягає на ліжко, стіл чи вівтар (або напарник кладе його туди, тримаючи на руках).',
          'Пациент ложится на кровать, стол или алтарь (или напарник кладёт его туда, держа на руках).',
          'The patient lies on a bed, table or altar (or a partner carries them there).'),
         ('Лікар натискає «Perform Surgery» і обирає частину тіла.', 'Врач нажимает «Perform Surgery» и выбирает часть тела.',
          'The surgeon presses "Perform Surgery" and picks a body part.'),
         ('<b>Порожні руки + гострий інструмент</b> — ампутація. <b>Матеріал у руках</b> — пришити на порожнє місце або підлікувати таку саму частину.',
          '<b>Пустые руки + острый инструмент</b> — ампутация. <b>Материал в руках</b> — пришить на пустое место или подлечить такую же часть.',
          '<b>Empty hands with a sharp tool</b> amputate. <b>Material in hand</b> fills an empty place or heals a part of the same kind.'))
    b.p(('Гострі: {i_stone_knife} {i_metal_knife} {i_dirty_knife} ножі, {i_metal_sword} мечі, {i_metal_blade} великі клинки, {i_metal_axe} металева й {i_gold_axe} золота сокири. '
         'Кам\'яна Hatchet не підходить.',
         'Острые: {i_stone_knife} {i_metal_knife} {i_dirty_knife} ножи, {i_metal_sword} мечи, {i_metal_blade} большие клинки, {i_metal_axe} металлический и {i_gold_axe} золотой топоры. '
         'Каменный Hatchet не подходит.',
         'Sharp: {i_stone_knife} {i_metal_knife} {i_dirty_knife} knives, {i_metal_sword} swords, {i_metal_blade} great blades, {i_metal_axe} metal and {i_gold_axe} gold axes. '
         'The stone Hatchet does not count.'))
    b.table((('Матеріал', 'Материал', 'Material'), ('Яка вийде частина', 'Какая получится часть', 'Resulting part')),
            (('{i_flesh_limb} Fleshy Limb', ('людська', 'человеческая', 'human')),
             ('{i_steak} Steak', ('рожева плоть', 'розовая плоть', 'pink flesh')),
             ('{i_rotten_limb} Rotten Limb', ('гнила', 'гнилая', 'rotten')),
             (('{i_stick} палиця, {i_log} колода, {i_mat_wood} 50 дерева', '{i_stick} палка, {i_log} бревно, {i_mat_wood} 50 дерева', '{i_stick} stick, {i_log} log, {i_mat_wood} 50 wood'), ('дерево', 'дерево', 'wood')),
             (('{i_mat_stone} 50 каменю', '{i_mat_stone} 50 камня', '{i_mat_stone} 50 stone'), ('камінь', 'камень', 'stone')),
             ('{i_metal_bar} Metal Bar', ('метал', 'металл', 'metal')),
             ('{i_gold_bar} Gold Bar', ('золото', 'золото', 'gold'))))
    b.p(('Ампутована людська кінцівка випадає як {i_flesh_limb} (через 5 хвилин згниває), дерев\'яна — палицею чи колодою, металева — шматком металу.',
         'Ампутированная человеческая конечность выпадает как {i_flesh_limb} (через 5 минут сгнивает), деревянная — палкой или бревном, металлическая — куском металла.',
         'An amputated human limb drops as {i_flesh_limb} (rots after 5 minutes), a wooden one as a stick or log, a metal one as a metal chunk.'))
    b.warn(('Без <b>Tek Book: Surgery</b> {i_tek_surgery} (у лікаря або в інвентарі стола) кожна операція знімає 0.5 здоров\'я тулуба, а ампутація живої плоті викликає кровотечу.',
            'Без <b>Tek Book: Surgery</b> {i_tek_surgery} (у врача или в инвентаре стола) каждая операция снимает 0.5 здоровья туловища, а ампутация живой плоти вызывает кровотечение.',
            'Without <b>Tek Book: Surgery</b> {i_tek_surgery} (carried by the surgeon or stored in the table) every operation costs 0.5 torso health, and cutting living flesh makes it bleed.'))
    b.h(('Торсовий слот: серце, осердя, самоцвіти', 'Торсовый слот: сердце, ядро, самоцветы', 'The torso slot: heart, core, gems'))
    b.ul(('Гострий інструмент і порожні руки виймають серце {i_heart} або осердя {i_core}.', 'Острый инструмент и пустые руки вынимают сердце {i_heart} или ядро {i_core}.', 'A sharp tool and empty hands remove the heart {i_heart} or core {i_core}.'),
         ('Порожнє місце приймає серце (воно буде зупиненим, доки не піде кров) або заряджене осердя.', 'Пустое место принимает сердце (оно будет остановленным, пока не пойдёт кровь) или заряженное ядро.', 'An empty place takes a heart (stopped until blood flows) or a charged core.'),
         ('Уламок привида {c_ghost_shard} вселяє його власника в це тіло.', 'Осколок призрака {c_ghost_shard} вселяет его владельца в это тело.', 'A ghost shard {c_ghost_shard} moves its owner into the body.'),
         ('{i_weak_gem} {i_gem} {i_strong_gem} {i_unstable_gem} Самоцвіт зачаровує тіло (@enchants); два однакові підвищують ранг, нестабільний вибухає.',
          '{i_weak_gem} {i_gem} {i_strong_gem} {i_unstable_gem} Самоцвет зачаровывает тело (@enchants); два одинаковых повышают ранг, нестабильный взрывается.',
          '{i_weak_gem} {i_gem} {i_strong_gem} {i_unstable_gem} A gem enchants the body (@enchants); two of a kind raise the rank, an unstable one explodes.'))
    b.h(('Конструкти', 'Конструкты', 'Constructs'))
    b.ol(('Зробіть тулуб: Wooden Frame (50 дерева) чи Stone Frame (100 каменю) на столі — він одразу лежить на ньому; металевий чи золотий тулуб кують на ковадлі (@anvil).',
          'Сделайте туловище: Wooden Frame (50 дерева) или Stone Frame (100 камня) на столе — оно сразу лежит на нём; металлическое или золотое куют на наковальне (@anvil).',
          'Make a torso: a Wooden Frame (50 wood) or Stone Frame (100 stone) at a table, where it appears lying; forge metal or gold torsos on an anvil (@anvil).'),
         ('Пришийте кінцівки й голову.', 'Пришейте конечности и голову.', 'Attach limbs and a head.'),
         ('Вставте заряджене осердя: тіло стане «animated» і зможе рухатися; у нього ж може вселитися привид (@spirit).',
          'Вставьте заряженное ядро: тело станет «animated» и сможет двигаться; в него же может вселиться призрак (@spirit).',
          'Insert a charged core: the body becomes "animated" and can move; a ghost can also move into it (@spirit).'))


@page('food', ('Їжа та голод', 'Еда и голод', 'Food and hunger'),
      ('Три запаси поживності та всі страви кухні', 'Три запаса питательности и все блюда кухни', 'Three nutrition stores and every kitchen dish'),
      ('Їжа', 'Еда', 'Food'))
def food(b):
    b.p(('Живий тулуб має три запаси: <b>крохмаль</b>, <b>м\'ясо</b> і <b>зелень</b> (0–100; на старті 80, 100, 60). Приблизно кожні 36 секунд витрачається 1 крохмалю; '
         'коли його мало, травлення пришвидшується до 18 секунд.',
         'У живого туловища три запаса: <b>крахмал</b>, <b>мясо</b> и <b>зелень</b> (0–100; на старте 80, 100, 60). Примерно каждые 36 секунд тратится 1 крахмала; '
         'когда его мало, пищеварение ускоряется до 18 секунд.',
         'A living torso keeps three stores: <b>starch</b>, <b>meat</b> and <b>plant</b> (0–100; you start with 80, 100, 60). About every 36 seconds 1 starch is used; '
         'when it runs low digestion speeds up to 18 seconds.'))
    b.ul(('М\'ясо від 80 — поволі гоїться найслабша частина тіла. Лежачи в ліжку з м\'ясом від 60, гоїтесь ще.',
          'Мясо от 80 — понемногу заживает самая слабая часть тела. Лёжа в кровати с мясом от 60, заживаете ещё.',
          'Meat of 80 or more slowly heals your weakest part. Lying in a bed with 60 or more heals more.'),
         ("М'ясо відновлює кров, коли її менше 100 і немає кровотечі (або просто тратиться, якщо його не менше, ніж крохмалю); зелень так само відновлює сік дерев'яним тілам. У холоді травлення швидше. Кожне травлення повертає по 2 крові чи соку.", 'Мясо восстанавливает кровь, когда её меньше 100 и нет кровотечения (или просто тратится, если его не меньше крахмала); зелень так же восстанавливает сок деревянным телам. На холоде пищеварение быстрее. Каждое пищеварение возвращает по 2 крови или сока.', 'Meat rebuilds blood while it is below 100 and you are not bleeding (and is spent anyway while it is at least as high as starch); greens rebuild sap in wooden bodies the same way. Cold speeds digestion up. Each digestion returns 2 blood or sap.'),
         ('Усі три запаси ≤ 20 — голод калічить тулуб і кінцівки.', 'Все три запаса ≤ 20 — голод калечит туловище и конечности.', 'All three at 20 or less: starvation damages torso and limbs.'))
    b.p(('Їсти: візьміть страву в руки й застосуйте закляття <b>Eat</b> {=EatIcon} (є в кожного; поставте на панель або натисніть у меню).',
         'Есть: возьмите блюдо в руки и примените заклинание <b>Eat</b> {=EatIcon} (есть у каждого; поставьте на панель или нажмите в меню).',
         'To eat, hold the dish and use the <b>Eat</b> ability {=EatIcon} (everyone has it; put it on the hotbar or press it in the menu).'))
    b.h(('Кухня', 'Кухня', 'Kitchen'))
    b.p(('{b_kitchen} Будується на дерев\'яній базі за 50 дерева.', '{b_kitchen} Строится на деревянной базе за 50 дерева.', '{b_kitchen} Built on a wooden base for 50 wood.'))
    head = (('Страва', 'Блюдо', 'Dish'), ('З чого', 'Из чего', 'Ingredients'), ('М\'ясо', 'Мясо', 'Meat'), ('Зелень', 'Зелень', 'Plant'), ('Крохмаль', 'Крахмал', 'Starch'))
    rows = (('herb', 'Herbs', '{i_flower_bundle}', 0, 10, 0), ('salad', 'Salad', '2×{i_herb}', 0, 30, 0),
            ('egg_salad', 'Egg Salad', '2×{i_boiled_egg} {i_salad}', 75, 50, 0), ('bread', 'Bread', '{i_grain}', 0, 0, 30),
            ('toast', 'Toast', '{i_bread}', 0, 0, 40), ('garlic_bread', 'Garlic Bread', '{i_herb} {i_toast}', 0, 40, 40),
            ('cooked_steak', 'Steak', '{i_steak}', 30, 0, 0), ('steak_salad', 'Steak with Salad', '{i_cooked_steak} {i_salad}', 50, 50, 0),
            ('burger', 'Burger', '{i_bread} {i_cooked_steak} {i_salad}', 60, 60, 60), ('boiled_egg', 'Boiled Egg', '{i_egg}', 30, 0, 0),
            ('fried_egg', 'Fried Egg', '{i_egg} {i_oil_jar}', 60, 0, 10), ('breakfast', 'Breakfast', '{i_fried_egg} {i_cooked_steak} {i_toast}', 100, 0, 75),
            ('cooked_denshy', 'Fried Denshies', '{i_denshy}', 0, 15, 15), ('cooked_joomsh', 'Fried Joomsh', '{i_joomsh}', 30, 15, 0),
            ('stirfry', 'Mushroom Stirfry', '{i_cooked_joomsh} {i_cooked_denshy} {i_salad} {i_oil_jar}', 75, 100, 75))
    b.table(head, [('{i_%s} %s' % (k, n), mats, m, p, s) for k, n, mats, m, p, s in rows])
    b.h(('Сирі продукти', 'Сырые продукты', 'Raw food'))
    b.table((('Що', 'Что', 'What'), ('М\'ясо · зелень · крохмаль', 'Мясо · зелень · крахмал', 'Meat · plant · starch'), ('Звідки', 'Откуда', 'Source')),
            (('{i_grain} Grain', '0 · 0 · 10', ('колосся', 'колосья', 'grain plants')),
             ('{i_denshy} Denshy', '0 · 5 · 5', ('гриби в печерах', 'грибы в пещерах', 'cave mushrooms')),
             ('{i_joomsh} Joomsh', '10 · 5 · 0', ('гриби в печерах', 'грибы в пещерах', 'cave mushrooms')),
             ('{i_egg} Egg', '10 · 0 · 0', ('кури', 'куры', 'chickens')),
             ('{i_steak} Steak', '10 · 0 · 0', ('бізон; добита мертва курка', 'бизон; добитая мёртвая курица', 'a bison, or a dead chicken finished off')),
             ('{c_fishy} Fishy', '10 · 0 · 0', ('вода', 'вода', 'water')),
             ('{i_fish_stick} Fish on a Stick', '30 · 0 · 0', ('рибу кинути в багаття', 'бросить рыбу в костёр', 'drop a fish into a campfire')),
             ('{i_flower_bundle} Flower Bundle', ('0 · 0 · 0, +5 соку', '0 · 0 · 0, +5 сока', '0 · 0 · 0, +5 sap'), ('квіти', 'цветы', 'flowers'))))
    b.note(('Банки теж годують і напоюють — @jars. Будь-хто може з\'їсти труп, який тримає, кнопкою Consume: це лікує всю плоть і веде до канібалізму.',
            'Банки тоже кормят и поят — @jars. Любой может съесть труп, который держит, кнопкой Consume: это лечит всю плоть и ведёт к каннибализму.',
            'Jars feed you too, see @jars. Anyone can eat a held corpse with "Consume": it heals every flesh part and leads to cannibalism.'))
    b.note(('Herbs із квітів можна зробити й на столі.', 'Herbs из цветов можно сделать и на столе.', 'Herbs can also be made from flowers at a table.'))

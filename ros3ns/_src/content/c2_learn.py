W = '{i_mat_wood}'
S = '{i_mat_stone}'


@page('health', ('Здоров\'я, кров і лікування', 'Здоровье, кровь и лечение', 'Health, blood and healing'),
      ('Куди влучає удар, кровотеча, втрата кінцівок', 'Куда попадает удар, кровотечение, потеря конечностей', 'Where hits land, bleeding, lost limbs'),
      ('Здоров\'я', 'Здоровье', 'Health'))
def health(b):
    b.p(('У вас немає однієї смужки життя. Кожна частина тіла (голова, тулуб, руки, ноги) має своє здоров\'я, а ще є кров. '
         'Тому важливо, <b>куди</b> влучили.',
         'У вас нет одной полоски жизни. Каждая часть тела (голова, туловище, руки, ноги) имеет своё здоровье, а ещё есть кровь. '
         'Поэтому важно, <b>куда</b> попали.',
         'You do not have a single health bar. Every body part (head, torso, arms, legs) has its own health, and there is blood too. '
         'So it matters <b>where</b> you are hit.'))
    b.h(('Куди влучає удар', 'Куда попадает удар', 'Where a hit lands'))
    b.table((('Звідки удар', 'Откуда удар', 'Direction'), ('Що страждає', 'Что страдает', 'What is hit')),
            ((('Зверху', 'Сверху', 'From above'), ('голова (якщо її немає — тулуб)', 'голова (если её нет — туловище)', 'head (torso if there is none)')),
             (('Знизу', 'Снизу', 'From below'), ('ноги', 'ноги', 'legs')),
             (('Збоку', 'Сбоку', 'From the side'), ('руки й тулуб', 'руки и туловище', 'arms and torso')),
             (('Падіння', 'Падение', 'Fall'), ('ноги', 'ноги', 'legs')),
             (('Вибух', 'Взрыв', 'Explosion'), ('усе, крім голови', 'всё, кроме головы', 'everything but the head'))))
    b.h(('Кровотеча', 'Кровотечение', 'Bleeding'))
    b.ul(('Колоті й різані удари відкривають кровотечу: кров тече, поки її не зупинити.',
          'Колющие и режущие удары открывают кровотечение: кровь течёт, пока её не остановить.',
          'Piercing and cutting hits open a wound: blood keeps flowing until you stop it.'),
         ('Шматок тканини {i_cloth} у руках і кнопка <b>Bandage</b> зупиняють кровотечу. Завжди тримайте тканину в запасі.',
          'Кусок ткани {i_cloth} в руках и кнопка <b>Bandage</b> останавливают кровотечение. Всегда держите ткань в запасе.',
          'A piece of cloth {i_cloth} in your hands and the <b>Bandage</b> button stop the bleeding. Always keep some cloth in reserve.'),
         ('Кров відновлюється їжею, а м\'ясо ще й поволі гоїть найслабшу частину тіла. @food',
          'Кровь восстанавливается едой, а мясо ещё и понемногу лечит самую слабую часть тела. @food',
          'Food restores blood, and meat also slowly heals your weakest part. @food'),
         ('Лежачи в ліжку {b_bed} після м\'ясної їжі, гоїтесь швидше.',
          'Лёжа в кровати {b_bed} после мясной еды, лечитесь быстрее.',
          'Resting in a bed {b_bed} after a meaty meal heals you faster.'))
    b.h(('Втрата кінцівки', 'Потеря конечности', 'Losing a limb'))
    b.p(('На 0 здоров\'я кінцівка перестає слухатися. Щоб її відірвати, треба вибити ще: руку 3, ногу 2, голову 3. '
         'Дерев\'яні й кам\'яні кінцівки відлітають одразу на нулі. Без ноги ви повільніші, без обох рук нічого не візьмете.',
         'На 0 здоровья конечность перестаёт слушаться. Чтобы её оторвать, нужно выбить ещё: руку 3, ногу 2, голову 3. '
         'Деревянные и каменные конечности отлетают сразу на нуле. Без ноги вы медленнее, без обеих рук ничего не возьмёте.',
         'At 0 health a limb stops obeying. To tear it off you must deal more: 3 for an arm, 2 for a leg, 3 for the head. '
         'Wooden and stone limbs come off right at zero. With no leg you are slower, with no arms you cannot hold anything.'))
    b.note(('Нова кінцівка прищеплюється у хірургії, але це вже не для першого вечора: спершу навчіться не втрачати старі.',
            'Новая конечность пришивается в хирургии, но это уже не для первого вечера: сначала научитесь не терять старые.',
            'A new limb can be sewn on with surgery, but that is not for the first evening: first learn not to lose the old ones.'))
    b.h(('Інші загрози', 'Другие угрозы', 'Other dangers'))
    b.ul(('<b>Вода.</b> Повітря вистачає на кілька секунд, далі тіло тоне.',
          '<b>Вода.</b> Воздуха хватает на несколько секунд, дальше тело тонет.',
          '<b>Water.</b> Your air lasts a few seconds, then you drown.'),
         ('<b>Падіння</b> б\'є по ногах.', '<b>Падение</b> бьёт по ногам.', '<b>Falls</b> hit your legs.'),
         ('<b>Вогонь і холод.</b> Перегрів палить, нуль температури заморожує на місці. Голе тіло мерзне; біля багаття теплішає.',
          '<b>Огонь и холод.</b> Перегрев жжёт, нулевая температура замораживает на месте. Голое тело мёрзнет; у костра теплеет.',
          '<b>Fire and cold.</b> Overheating burns you, temperature zero freezes you in place. A bare body is cold; a campfire warms you.'),
         ('<b>Голод.</b> Коли всі три запаси поживності закінчуються, голод калічить тулуб і кінцівки. @food',
          '<b>Голод.</b> Когда все три запаса питательности кончаются, голод калечит туловище и конечности. @food',
          '<b>Hunger.</b> When all three nutrition stores run out, starvation damages your torso and limbs. @food'))


@page('food', ('Їжа та голод', 'Еда и голод', 'Food and hunger'),
      ('Три запаси поживності та проста кухня', 'Три запаса питательности и простая кухня', 'Three nutrition stores and the simple kitchen'))
def food(b):
    b.p(('Їжа в цьому моді складається з трьох запасів: <b>м\'ясо</b>, <b>зелень</b> і <b>крохмаль</b>. Кожен витрачається окремо, '
         'і організм перетравлює їх по черзі. Коли всі три ≤ 20, голод калічить тулуб і кінцівки.',
         'Еда в этом моде состоит из трёх запасов: <b>мясо</b>, <b>зелень</b> и <b>крахмал</b>. Каждый тратится отдельно, '
         'и организм переваривает их по очереди. Когда все три ≤ 20, голод калечит туловище и конечности.',
         'Food in this mod is made of three stores: <b>meat</b>, <b>plant</b> and <b>starch</b>. Each is spent separately '
         'and the body digests them in turn. When all three are at 20 or less, starvation damages your torso and limbs.'))
    b.ul(('М\'ясо від 80 — поволі гоїться найслабша частина тіла. Лежачи в ліжку з м\'ясом від 60, гоїтесь ще.',
          'Мясо от 80 — понемногу заживает самая слабая часть тела. Лёжа в кровати с мясом от 60, заживаете ещё.',
          'Meat of 80 or more slowly heals your weakest part. Lying in a bed with 60 or more heals more.'),
         ('М\'ясо відновлює кров, коли її менше 100 і немає кровотечі; кожне травлення повертає по 2 крові.',
          'Мясо восстанавливает кровь, когда её меньше 100 и нет кровотечения; каждое переваривание возвращает по 2 крови.',
          'Meat restores blood when it is under 100 and nothing is bleeding; each digestion gives back 2 blood.'))
    b.p(('Їсти: візьміть страву в руки й застосуйте <b>Eat</b> {=EatIcon} (є в кожного; поставте на панель або натисніть у меню).',
         'Есть: возьмите блюдо в руки и примените <b>Eat</b> {=EatIcon} (есть у каждого; поставьте на панель или нажмите в меню).',
         'To eat, hold the dish and use <b>Eat</b> {=EatIcon} (everyone has it; put it on the hotbar or press it in the menu).'))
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
    b.h(('Кухня', 'Кухня', 'Kitchen'))
    b.p(('{b_kitchen} Будується на дерев\'яній базі за 50 дерева. Страви, що годують найкраще:',
         '{b_kitchen} Строится на деревянной базе за 50 дерева. Блюда, которые кормят лучше всего:',
         '{b_kitchen} Built on a wooden base for 50 wood. The dishes that feed best:'))
    head = (('Страва', 'Блюдо', 'Dish'), ('З чого', 'Из чего', 'Ingredients'), ('М\'ясо', 'Мясо', 'Meat'), ('Зелень', 'Зелень', 'Plant'), ('Крохмаль', 'Крахмал', 'Starch'))
    rows = (('herb', 'Herbs', '{i_flower_bundle}', 0, 10, 0), ('salad', 'Salad', '2×{i_herb}', 0, 30, 0),
            ('bread', 'Bread', '{i_grain}', 0, 0, 30), ('toast', 'Toast', '{i_bread}', 0, 0, 40),
            ('cooked_steak', 'Steak', '{i_steak}', 30, 0, 0), ('steak_salad', 'Steak with Salad', '{i_cooked_steak} {i_salad}', 50, 50, 0),
            ('burger', 'Burger', '{i_bread} {i_cooked_steak} {i_salad}', 60, 60, 60), ('boiled_egg', 'Boiled Egg', '{i_egg}', 30, 0, 0),
            ('breakfast', 'Breakfast', '{i_fried_egg} {i_cooked_steak} {i_toast}', 100, 0, 75))
    b.table(head, [('{i_%s} %s' % (k, n), mats, m, p, s) for k, n, mats, m, p, s in rows])
    b.note(('Herbs із квітів можна зробити й на столі.', 'Herbs из цветов можно сделать и на столе.', 'Herbs can also be made from flowers at a table.'))


@page('craft', ('Перший крафт і будівництво', 'Первый крафт и строительство', 'First crafting and building'),
      ('Палиця, колода, стіл, багаття, база', 'Палка, бревно, стол, костёр, база', 'Stick, log, table, campfire, base'), ('Крафт', 'Крафт', 'Crafting'))
def craft(b):
    head = (('Результат', 'Результат', 'Result'), ('Ціна', 'Цена', 'Cost'))
    b.h(('З палиці {i_stick}', 'Из палки {i_stick}', 'From a stick {i_stick}'))
    b.p(('Візьміть палицю в руки: кнопка «Create». Палиця витрачається.', 'Возьмите палку в руки: кнопка «Create». Палка тратится.',
         'Hold the stick and press "Create". The stick is used up.'))
    b.table(head, (('{i_hachet} Hatchet', '25 ' + S), ('{i_mallet} Mallet', '1 {i_log}'), ('{i_spear} Spear', '25 ' + S),
                   (('{b_stickfire} Багаття', '{b_stickfire} Костёр', '{b_stickfire} Campfire'), '—'),
                   ('{i_wood_spade} Wooden Spade', '—'), ('{i_torch} Torch', '—')))
    b.h(('З колоди {i_log}', 'Из бревна {i_log}', 'From a log {i_log}'))
    b.note(('Колода сама зникає за хвилину, якщо її не використати. Рубайте її сокиркою на дерево (<code>wood</code>).',
            'Бревно само исчезает через минуту, если его не использовать. Рубите его топориком на дерево (<code>wood</code>).',
            'A log left lying disappears after a minute. Chop it with the hatchet into wood (<code>wood</code>).'))
    b.h(('Дерев\'яна база', 'Деревянная база', 'Wooden base'))
    b.p(('Споруди ставляться у два кроки: киянкою ви ставите <b>базу</b> {b_wood_base} (50 дерева), а потім, підійшовши, обираєте, на що її перетворити.',
         'Постройки ставятся в два шага: киянкой вы ставите <b>базу</b> {b_wood_base} (50 дерева), а затем, подойдя, выбираете, во что её превратить.',
         'Buildings go up in two steps: with the mallet place a <b>base</b> {b_wood_base} (50 wood), then walk up and choose what it becomes.'))
    b.table((('Що', 'Что', 'What'), ('Ціна', 'Цена', 'Cost'), ('Для чого', 'Для чего', 'Use')), (
        ('{b_table} Table', '50 ' + W, ('крафт предметів, склад', 'крафт предметов, склад', 'crafting items, storage')),
        ('{b_bed} Bed', '2 {i_cloth}', ('лежати; з м\'ясом у шлунку лікує', 'лежать; с мясом в желудке лечит', 'rest; heals if you have eaten meat')),
        ('{b_shelf} Shelf', '50 ' + W, ('склад', 'склад', 'storage')),
        ('{b_chest} Chest', '50 ' + W, ('склад; чужим не відчиняється', 'склад; чужим не открывается', 'storage; locked to non-allies')),
        ('{b_kitchen} Kitchen', '50 ' + W, ('їжа; @food', 'еда; @food', 'food; @food'))))
    b.h(('На столі', 'На столе', 'At a table'))
    b.table(head, (
        ('{i_stone_knife} Stone Knife', '20 ' + W + ' 10 ' + S), ('{i_bow} Bow', '40 ' + W + ' 2 {i_fibre}'),
        ('{i_lantern} Lantern', '50 ' + W + ' 1 {i_glass_drop}'), ('{i_jar} Glass Jar', '1 {i_glass_drop}'),
        ('{i_herb} Herbs', '1 {i_flower_bundle}'), ('{i_bucket} Bucket', '10 ' + W),
        ('{i_cloth_shirt} Cloth Shirt', '1 {i_cloth}'), ('{i_cloth_hat} Beanie', '1 {i_cloth}')))
    b.h(('Багаття', 'Костёр', 'Campfire'))
    b.ul(('Горить, поки є паливо: палиці, колоди, дошки, тканина, волокно, ліхтар, киянка.',
          'Горит, пока есть топливо: палки, брёвна, доски, ткань, волокно, фонарь, киянка.',
          'Burns while it has fuel: sticks, logs, wood, cloth, fibre, a lantern, a mallet.'),
         ('{c_fishy} Риба, кинута в нього → {i_fish_stick}.', '{c_fishy} Рыба, брошенная в него → {i_fish_stick}.', '{c_fishy} Fish dropped into it → {i_fish_stick}.'),
         ('Вода гасить його назовсім.', 'Вода гасит его насовсем.', 'Water puts it out for good.'))


@page('night', ('Ніч і безпека', 'Ночь и безопасность', 'Night and safety'),
      ('Як пережити темряву й холод', 'Как пережить темноту и холод', 'How to survive the dark and cold'), ('Ніч', 'Ночь', 'Night'))
def night(b):
    b.p(('У світі є своя доба: <b>вночі з 21:00 до 06:00</b> стає темно й холодно, зомбі сильніші, '
         'а щоночі щось стається. Що саме — дізнаєтесь самі; тут лише те, як не загинути.',
         'В мире есть своя смена дня и ночи: <b>ночью с 21:00 до 06:00</b> становится темно и холодно, зомби сильнее, '
         'а каждую ночь что-то случается. Что именно — узнаете сами; здесь только то, как не погибнуть.',
         'The world has its own day and night: <b>at night, 21:00 to 06:00</b>, it is dark and cold, zombies are stronger '
         'and something happens every night. What exactly is for you to find out; here is only how to stay alive.'))
    b.ol(('Ще вдень поставте <b>базу</b> {b_wood_base} з ліжком, скринею й багаттям поруч. @craft',
          'Ещё днём поставьте <b>базу</b> {b_wood_base} с кроватью, сундуком и костром рядом. @craft',
          'Build a <b>base</b> {b_wood_base} with a bed, a chest and a campfire nearby while it is still day. @craft'),
         ('Майте тканину {i_cloth} для перев\'язки й трохи їжі. @health',
          'Имейте ткань {i_cloth} для перевязки и немного еды. @health',
          'Carry cloth {i_cloth} for bandages and some food. @health'),
         ('Уночі в руку лягає смолоскип {i_torch}: без світла у темряві небезпечно.',
          'Ночью в руку ложится факел {i_torch}: без света в темноте опасно.',
          'At night a torch {i_torch} takes your hand: it is dangerous in the dark without light.'),
         ('Не відходьте від укриття далеко й не лізьте у печери без запасу.',
          'Не отходите далеко от укрытия и не лезьте в пещеры без запаса.',
          'Do not stray far from shelter and do not enter caves without supplies.'),
         ('Якщо щось пішло не так, перечекайте до ранку за стінами: світанок о 06:00.',
          'Если что-то пошло не так, переждите до утра за стенами: рассвет в 06:00.',
          'If things go wrong, wait for morning behind walls: dawn comes at 06:00.'))

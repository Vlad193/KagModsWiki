@page('weapons', ('Зброя та інструменти', 'Оружие и инструменты', 'Weapons and tools'),
      ('Шкода, удари й що чим добувати', 'Урон, удары и что чем добывать', 'Damage, attacks and what gathers what'),
      ('Зброя', 'Оружие', 'Weapons'))
def weapons(b):
    b.p(('Шкода — повний удар звичайною людською рукою. Сильні кінцівки (метал, золото, камінь, канібал) множать її на 1.5. Зброю беруть у слот руки (@controls). Частину зброї й броні безкоштовно дають класи при появі (@start).',
         'Урон — полный удар обычной человеческой рукой. Сильные конечности (металл, золото, камень, каннибал) умножают его на 1.5. Оружие берут в слот руки (@controls). Часть оружия и брони бесплатно дают классы при появлении (@start).',
         'Damage is a full blow with an ordinary human arm. Strong limbs (metal, gold, stone, cannibal) multiply it by 1.5. Weapons go into a hand slot (@controls). Spawn classes hand out some weapons and armour for free (@start).'))
    head = (('Зброя', 'Оружие', 'Weapon'), ('Шкода', 'Урон', 'Damage'), ('Особливість', 'Особенность', 'Notes'), ('Як отримати', 'Как получить', 'How to get it'))
    wood = ('з палиці {i_stick}', 'из палки {i_stick}', 'carved from a stick {i_stick}')
    table_ = ('стіл', 'стол', 'table')
    anvil = ('ковадло', 'наковальня', 'anvil')

    b.h(('Мечі та клинки', 'Мечи и клинки', 'Swords and blades'))
    sword = ('короткий клік — укол за половину; заряд — удар, довший заряд — подвійний; перетримаєте — оглушите себе', 'короткий клик — укол за половину; заряд — удар, долгий заряд — двойной; передержите — оглушите себя', 'a tap stabs for half; charge to slash, longer for a double; hold too long and you stun yourself')
    b.table(head, (
        ('{i_metal_sword} Metal Sword', 2, sword, anvil),
        ('{i_gold_sword} Gold Sword', 3, ('вдвічі повільніший', 'вдвое медленнее', 'half as fast'), anvil),
        ('{i_dark_sword} Dark Sword', 2, ('темна зброя', 'тёмное оружие', 'a dark weapon'), ('@dark: істота темряви; ковадло: Sword із перлини {i_dark_pearl}; мисливці темного стовпа (@nights)', '@dark: существо тьмы; наковальня: Sword из жемчужины {i_dark_pearl}; охотники тёмного столба (@nights)', '@dark: the dark being; anvil: Sword from a dark pearl {i_dark_pearl}; dark pillar hunters (@nights)')),
        ('{i_metal_blade} Metal Blade', 3, ('дві руки; удар із ривком уперед', 'две руки; удар с рывком вперёд', 'two hands; the swing lunges forward'), anvil),
        ('{i_gold_blade} Gold Blade', 4.5, ('ривок сильніший, удар повільний', 'рывок сильнее, удар медленный', 'longer lunge, slow'), anvil),
        ('{i_shadow_blade} Shadow Blade', 3, ('тримайте ПКМ і летіть, доки є темрява', 'держите ПКМ и летите, пока есть тьма', 'hold right click to fly while you have darkness'), ('лише істота темряви', 'только существо тьмы', 'the dark being only')),
        ('{i_halberd} Halberd', 2, ('швидка, довга; укол і рубка', 'быстрая, длинная; укол и рубка', 'fast and long; stab and hack'), ('ковадло з великого злитка', 'наковальня из большого слитка', 'anvil, large bar')),
    ))
    b.h(('Древкова зброя, щит, лук', 'Древковое оружие, щит, лук', 'Polearms, shield, bow'))
    b.table(head, (
        ('{i_stick} Stick', 0.25, ('відштовхує вас від місця удару (стрибки з палицею); довбає камінь', 'отталкивает вас от места удара; долбит камень', 'pogo-jumps you off whatever you hit; breaks rock'), ('з дерев', 'с деревьев', 'from trees')),
        ('{i_spade} Spade', 0.5, ('копає камінь і ґрунт (ґрунт удвічі), добуває пісок; кам\'яні споруди не бере', 'копает камень и грунт (грунт вдвое), добывает песок; каменные постройки не берёт', 'digs rock and soil (soil twice as hard), collects sand; does not break stone structures'), ('стіл + Grand Masonry', 'стол + Grand Masonry', 'table + Grand Masonry')),
        ('{i_wood_spade} Wooden Spade', 0.5, ('дерев\'яна лопата', 'деревянная лопата', 'a wooden spade'), ('з палиці {i_stick}', 'из палки {i_stick}', 'from a stick {i_stick}')),
        ('{i_metal_spade} Metal Spade', 0.75, ('краща лопата', 'лучшая лопата', 'the better spade'), ('ковадло: Pick з великого злитка', 'наковальня: Pick из большого слитка', 'anvil: Pick from a large bar')),
        ('{i_spear} Spear', 0.5, ('колючий удар здалеку', 'колющий удар издалека', 'long pierce'), wood),
        ('{i_pike} Pike', 1, ('найдовший укол', 'самый длинный укол', 'the longest stab'), anvil),
        ('{i_metal_shield} Metal Shield', '—', ('блокує з боку прицілу; вгору — планер, вниз — ковзання; відбиває вибух', 'блокирует со стороны прицела; вверх — планер, вниз — скольжение; отражает взрыв', 'blocks where you aim; up glides, down slides; rides explosions'), anvil),
        ('{i_bow} Bow', 1, ('стріли звичайні, водяні, вогняні, бомбові; довгий заряд — три постріли поспіль; недотягнута стріла — 0.5', 'стрелы обычные, водяные, огненные, бомбовые; долгий заряд — три выстрела подряд; недотянутая стрела — 0.5', 'normal, water, fire and bomb arrows; a long charge gives a triple shot; a weak arrow does 0.5'), table_),
        ('{i_grapple} Grapple', '—', ('гак-кішка на ПКМ-слот', 'крюк-кошка', 'grappling hook'), ('лише з класу Archer (@start)', 'только из класса Archer (@start)', 'only from the Archer class (@start)')),
    ))
    b.warn(('Стріл {i_mat_arrows} не крафтять і не продають. 60 штук (два стеки по 30) дає клас Archer (@start), по 30 носять лучники Корони (@crown); встромлені стріли можна підбирати.',
            'Стрелы {i_mat_arrows} не крафтят и не продают. 60 штук (два стека по 30) выдаёт класс Archer (@start), по 30 носят лучники Короны (@crown); воткнувшиеся стрелы можно подбирать.',
            'Arrows {i_mat_arrows} are neither crafted nor sold. The Archer class gives 60 (two stacks of 30, @start) and Crown archers carry 30 each (@crown); stuck arrows can be picked up again.'))
    b.h(('Бойові молоти', 'Боевые молоты', 'Warhammers'))
    b.p(('Дві руки. Удар іде знизу вгору й підкидає ціль, ламає споруди, двері, шипи, драбини й скрині — зокрема й свої. Збудовані блоки теж, але приблизно половину за удар; природний ґрунт і камінь гравцеві не піддаються. Кують на ковадлі (@anvil).',
         'Две руки. Удар идёт снизу вверх и подбрасывает цель, ломает постройки, двери, шипы, лестницы и сундуки — в том числе свои. Построенные блоки тоже, но примерно половину за удар; природный грунт и камень игроку не поддаются. Куют на наковальне (@anvil).',
         'Two hands. The upswing throws the target upwards and wrecks buildings, doors, spikes, ladders and chests, your own included. Built blocks too, but only about half per swing; natural soil and rock do not give way to a player. Forged on an anvil (@anvil).'))
    b.table((('Молот', 'Молот', 'Warhammer'), ('Шкода', 'Урон', 'Damage'), ('Особливість', 'Особенность', 'Notes'), ('З чого кують', 'Из чего куют', 'Forged from')), (
        ('{i_wooden_warhammer} Wooden Warhammer', 2, ('найслабший', 'самый слабый', 'the weakest'), '{i_log}'),
        ('{i_metal_warhammer} Metal Warhammer', 5, ('повільніший замах', 'замах медленнее', 'slower swing'), '{i_metal_bar}'),
        ('{i_duram_warhammer} Duram Warhammer', 6, ('повільніший замах', 'замах медленнее', 'slower swing'), '{i_duram_bar}'),
        ('{i_gold_warhammer} Gold Warhammer', 8, ('удвічі повільніший', 'вдвое медленнее', 'half as fast'), '{i_gold_bar}'),
    ))
    b.h(('Інструменти й легка зброя', 'Инструменты и лёгкое оружие', 'Tools and light weapons'))
    b.table(head, (
        (('Кулак', 'Кулак', 'Fist'), 0.25, ('порожня рука без чаклування', 'пустая рука без колдовства', 'an empty hand with casting off'), '—'),
        ('{i_stone_knife} Stone Knife', 1, ('гострий; тримати — часті уколи по 0.5', 'острый; держать — частые уколы по 0.5', 'sharp; holding it stabs repeatedly for 0.5'), table_),
        ('{i_metal_knife} Metal Knife', 1.5, ('гострий', 'острый', 'sharp'), anvil),
        ('{i_dirty_knife} Dirty Knife', 1.5, ('удвічі швидший', 'вдвое быстрее', 'twice as fast'), ('ковадло зі шлаку {i_metal_drop_dirty}', 'наковальня из шлака {i_metal_drop_dirty}', 'anvil with slag {i_metal_drop_dirty}')),
        ('{i_hachet} Hatchet', 2, ('рубає дерево; не годиться для операцій', 'рубит дерево; не годится для операций', 'chops wood; no good for surgery'), wood),
        ('{i_metal_axe} Metal Axe', 3, ('гостра', 'острый', 'sharp'), anvil),
        ('{i_gold_axe} Gold Axe', 4, ('гостра, повільна', 'острый, медленный', 'sharp, slow'), anvil),
        ('{i_mallet} Mallet', 0.5, ('швидкий; будує дерев\'яне', 'быстрый; строит деревянное', 'fast; builds wood'), wood),
        ('{i_torch} Torch', 0.5, ('б\'є вогнем (людей обпікає, але не підпалює), світить і відганяє злих привидів', 'бьёт огнём (людей обжигает, но не поджигает), светит и отгоняет злых призраков', 'hits with fire (burns people without setting them alight), gives light and wards off evil ghosts'), ('з палиці {i_stick}', 'из палки {i_stick}', 'from a stick {i_stick}')),
        ('{i_stone_hammer} Stone Hammer', 1, ('будує дерев\'яне й кам\'яне', 'строит деревянное и каменное', 'builds wood and stone'), ('стіл + Grand Masonry', 'стол + Grand Masonry', 'table + Grand Masonry')),
        ('{i_metal_hammer} Metal Hammer', 1.5, ('будує все, зокрема метал і скло', 'строит всё, включая металл и стекло', 'builds everything, metal and glass too'), anvil),
        ('{i_gold_hammer} Golden Hammer', 2, ('будує все, повільний удар', 'строит всё, медленный удар', 'builds everything, slow swing'), anvil),
        ('{i_metal_pick} Metal Pick', 1.5, ('добуває камінь і золото', 'добывает камень и золото', 'mines stone and gold'), anvil),
        ('{i_gold_pick} Gold Pick', 2, ('те саме, повільніше для слабких рук', 'то же, медленнее для слабых рук', 'the same, slower for weak arms'), anvil),
        ('{i_drill} Drill', '0.5–1', ('тримається в руках; перегрівається й обпікає, вода охолоджує', 'держится в руках; перегревается и обжигает, вода охлаждает', 'carried, not equipped; overheats and burns you, water cools it'), ('джерела немає', 'источника нет', 'no source')),
    ))


@page('armour', ('Одяг і обладунки', 'Одежда и доспехи', 'Clothing and armour'), ('Захист і міцність кожної речі', 'Защита и прочность каждой вещи', 'Defence and durability of every piece'),
      ('Броня', 'Броня', 'Armour'))
def armour(b):
    b.p(('<b>Захист</b> віднімається від удару. <b>Міцність</b> — скільки вагомих ударів річ витримає, перш ніж зламатися. Зношеність лишається на вас: нова слабша річ, одягнена замість зламаної, теж може одразу розсипатися.',
         '<b>Защита</b> вычитается из удара. <b>Прочность</b> — сколько весомых ударов вещь выдержит. Износ остаётся на вас: более слабая вещь, надетая вместо сломанной, тоже может сразу рассыпаться.',
         '<b>Defence</b> is subtracted from a hit. <b>Durability</b> is how many real blocks the piece survives. The wear stays on you, so a weaker piece put on afterwards may crumble at once.'))
    head = (('Річ', 'Вещь', 'Item'), ('Захист', 'Защита', 'Defence'), ('Міцність', 'Прочность', 'Durability'), ('Як отримати', 'Как получить', 'How to get it'))
    table_ = ('стіл', 'стол', 'table')
    rack = ('@build[стійка для шкіри]', '@build[стойка для кожи]', '@build[leather rack]')
    anvil = ('ковадло + Armour Tek', 'наковальня + Armour Tek', 'anvil + Armour Tek')
    b.h(('Тулуб (захищає також руки й ноги)', 'Туловище (защищает также руки и ноги)', 'Torso (covers arms and legs too)'))
    b.table(head, (
        ('{i_rag_shirt} Rag Shirt', 0, '—', ('стартова', 'стартовая', 'starting gear')),
        ('{i_cloth_shirt} Cloth Shirt', 0.5, 4, table_),
        ('{i_chicken_shirt} Tribal Dress', 0.5, 4, rack),
        ('{i_human_shirt} Human Jacket', 1, 6, rack),
        ('{i_bison_shirt} Hide Tunic', 1.5, 8, rack),
        ('{i_blood_shirt} Blood Shirt', 1.5, 8, ('@blood: Hemoric Congealing', '@blood: Hemoric Congealing', '@blood: Hemoric Congealing')),
        ('{i_metal_armour} Metal Armour', 2, 12, ('ковадло + Armour Tek; клас Knight (@start)', 'наковальня + Armour Tek; класс Knight (@start)', 'anvil + Armour Tek; the Knight class (@start)')),
        ('{i_gold_armour} Gold Armour', 2, 12, anvil),
    ))
    b.h(('Голова', 'Голова', 'Head'))
    b.table(head, (
        ('{i_cloth_hat} Beanie', 1, 4, table_),
        ('{i_eastern_hat} Eastern Hat', 1, 4, table_),
        ('{i_santa_hat} Santa Hat', 0.5, 4, table_),
        ('{i_chicken_hat} Chicken Headdress', 1, 4, rack),
        ('{i_western_hat} Western Hat', 2, 6, rack),
        ('{i_bison_hat} Bison Skull', 3, 8, rack),
        ('{i_metal_hat} Metal Helmet', 4, 12, anvil),
        ('{i_pirate_hat} Floppy Hat', 0.5, 4, ('джерела немає', 'источника нет', 'no source')),
    ))
    b.note(('Щит додає 0.5 захисту руці, що його тримає, і цілком зупиняє удар з боку прицілу.',
            'Щит добавляет 0.5 защиты руке, что его держит, и целиком останавливает удар со стороны прицела.',
            'A shield adds 0.5 defence to the arm holding it and stops a hit from the aimed side completely.'))
    b.h(('Тепло', 'Тепло', 'Warmth'))
    b.p(('Сорочка чи шкіряна куртка дає +10 тепла (стартове лахміття — ні), шапки Beanie й Santa Hat ще +10. Нагрудники (Blood, Metal, Gold) не гріють. На сонці Western Hat знімає 20, Eastern Hat — 10. Холод сповільнює: @damage.',
         'Рубашка или кожаная куртка даёт +10 тепла (стартовые лохмотья — нет), шапки Beanie и Santa Hat ещё +10. Нагрудники (Blood, Metal, Gold) не греют. На солнце Western Hat снимает 20, Eastern Hat — 10. Холод замедляет: @damage.',
         'A shirt or leather jacket gives +10 warmth (starting rags give none), a Beanie or Santa Hat +10 more. Breastplates (Blood, Metal, Gold) give none. In the sun the Western Hat takes 20 off, the Eastern Hat 10. Cold slows you: @damage.'))
    b.note(('Золоті й металеві обладунки, шоломи, посохи та молоти можна також зняти з полеглих слуг Корони (@crown).',
            'Золотые и металлические доспехи, шлемы, посохи и молоты можно также снять с павших слуг Короны (@crown).',
            'Gold and metal armour, helmets, staffs and warhammers can also be taken from fallen Crown servants (@crown).'))


@page('staffs', ('Посохи', 'Посохи', 'Staffs'), ('15 посохів, їх зливання та бонуси', '15 посохов, их слияние и бонусы', 'Fifteen staffs, how to combine them, their bonuses'))
def staffs(b):
    b.p(('Перший посох вирізають із палиці. Далі посох лежить на землі, ви берете в руки інгредієнт (або другий посох), підходите й тиснете <b>Combine</b>. '
         'Бонус у відсотках діє на закляття, чаклувані цією рукою.',
         'Первый посох вырезают из палки. Затем посох лежит на земле, вы берёте в руки ингредиент (или второй посох), подходите и жмёте <b>Combine</b>. '
         'Бонус в процентах действует на заклинания этой руки.',
         'The first staff is carved from a stick. Then, with the staff lying on the ground, hold an ingredient (or a second staff), stand on it and press <b>Combine</b>. '
         'The percentage bonus applies to spells cast from that hand.'))
    head = (('Посох', 'Посох', 'Staff'), ('Рецепт', 'Рецепт', 'Recipe'), ('Бонуси', 'Бонусы', 'Bonuses'))
    soul, spirit, blood, nat = ('@soul', '@soul', '@soul'), ('@spirit', '@spirit', '@spirit'), ('@blood', '@blood', '@blood'), ('@nature', '@nature', '@nature')

    def bonus(ua, ru, en):
        return (ua, ru, en)
    b.table(head, (
        ('{i_staff} Flow Staff', ('з палиці', 'из палки', 'from a stick'), bonus('Flow +20%', 'Flow +20%', 'Flow +20%')),
        ('{i_gold_staff} Gold Staff', ('Flow + благословенне золото {i_gold_bar}', 'Flow + благословенное золото {i_gold_bar}', 'Flow + blessed gold {i_gold_bar}'), bonus('Light +30, Dark −30', 'Light +30, Dark −30', 'Light +30, Dark −30')),
        ('{i_soul_staff} Soul Staff', ('Flow + вогник {c_wisp} чи {i_wisp_jar}', 'Flow + огонёк {c_wisp} или {i_wisp_jar}', 'Flow + wisp {c_wisp} or {i_wisp_jar}'), bonus('Soul +20, Spirit +10', 'Soul +20, Spirit +10', 'Soul +20, Spirit +10')),
        ('{i_nature_staff} Nature Staff', ('Flow + насіння {i_seed}, трава {i_herb} чи квіти {i_flower_bundle}', 'Flow + семя {i_seed}, трава {i_herb} или цветы {i_flower_bundle}', 'Flow + seed {i_seed}, herbs {i_herb} or flowers {i_flower_bundle}'), bonus('Nature +30, Blood −30', 'Nature +30, Blood −30', 'Nature +30, Blood −30')),
        ('{i_dark_staff} Dark Staff', 'Flow + {i_dark_pearl}', bonus('Light −30, Dark +30', 'Light −30, Dark +30', 'Light −30, Dark +30')),
        ('{i_blood_staff} Blood Staff', 'Flow + {i_heart}', bonus('Nature −30, Blood +30', 'Nature −30, Blood +30', 'Nature −30, Blood +30')),
        ('{i_fire_staff} Fire Staff', 'Flow + {i_lantern}', bonus('Heat +20', 'Heat +20', 'Heat +20')),
        ('{i_spirit_staff} Spirit Staff', ('Flow + ектоплазма {i_loose_ectoplasm}', 'Flow + эктоплазма {i_loose_ectoplasm}', 'Flow + ectoplasm {i_loose_ectoplasm}'), bonus('Spirit +30, Soul −10', 'Spirit +30, Soul −10', 'Spirit +30, Soul −10')),
        ('{i_death_staff} Death Staff', 'Dark + Spirit', bonus('Spirit +30, Soul −10, Dark +30, Light −30', 'Spirit +30, Soul −10, Dark +30, Light −30', 'Spirit +30, Soul −10, Dark +30, Light −30')),
        ('{i_war_staff} War Staff', 'Blood + Fire', bonus('Blood +30, Heat +20, Nature −30', 'Blood +30, Heat +20, Nature −30', 'Blood +30, Heat +20, Nature −30')),
        ('{i_life_staff} Life Staff', 'Gold + Soul', bonus('Soul +20, Spirit +10, Light +30, Dark −30', 'Soul +20, Spirit +10, Light +30, Dark −30', 'Soul +20, Spirit +10, Light +30, Dark −30')),
        ('{i_peace_staff} Peace Staff', 'Flow + Nature', bonus('Flow +20, Nature +30, Blood −30', 'Flow +20, Nature +30, Blood −30', 'Flow +20, Nature +30, Blood −30')),
        ('{i_holy_staff} Holy Staff', 'Life + Peace', bonus('Flow, Nature, Soul, Light +40, Spirit +20; Blood, Dark −40', 'Flow, Nature, Soul, Light +40, Spirit +20; Blood, Dark −40', 'Flow, Nature, Soul, Light +40, Spirit +20; Blood, Dark −40')),
        ('{i_evil_staff} Evil Staff', 'Death + War', bonus('Heat, Blood, Spirit, Dark +40; Nature, Light −40, Soul −20', 'Heat, Blood, Spirit, Dark +40; Nature, Light −40, Soul −20', 'Heat, Blood, Spirit, Dark +40; Nature, Light −40, Soul −20')),
        ('{i_omni_staff} Omni Staff', 'Holy + Evil', bonus('усе +50%', 'всё +50%', 'everything +50%')),
    ))
    b.note(('Самоцвіт вставляють так само, через Combine. Під час злиття двох посохів зачарування складаються: два однакові самоцвіти дають наступний ранг, надлишок нестабільного випадає.',
            'Самоцвет вставляют так же, через Combine. При слиянии двух посохов зачарования складываются: два одинаковых самоцвета дают следующий ранг, лишний нестабильный выпадает.',
            'Gems go in the same way, with Combine. When two staffs merge their enchantments add up: two equal gems make the next rank, a spare unstable gem drops out.'))
    b.h(('Що кастує посох сам', 'Что колдует посох сам', 'What a staff casts by itself'))
    b.table((('Посох', 'Посох', 'Staff'), ('Закляття', 'Заклинание', 'Spell'), ('Ціна', 'Цена', 'Cost'), ('Дія', 'Действие', 'Effect')), (
        ('{i_staff} Flow', '<b>Vortex</b>', '—', ('Смерч уперед: тягне істот і речі, по 0.125 шкоди двічі на секунду, відхиляє стріли й магічні снаряди, відбиває кинуті брили.',
                                                 'Смерч вперёд: тащит существ и вещи, по 0.125 урона дважды в секунду, отклоняет стрелы и магические снаряды, отбивает брошенные глыбы.',
                                                 'A gust forward: it drags creatures and items, deals 0.125 twice a second, deflects arrows and magic bolts and throws boulders back.')),
        ('{i_fire_staff} Fire', '<b>Searing Bolt</b> {=SearingBolt}', ('30 тепла', '30 тепла', '30 heat'), ('Вогняна куля: @heat.', 'Огненный шар: @heat.', 'Fireball: @heat.')),
        ('{i_blood_staff} Blood', '<b>Hemoric Bolt</b> {c_blood_bolt}', ('5 крові', '5 крови', '5 blood'), ('Залп кривавих стріл: @blood.', 'Залп кровавых стрел: @blood.', 'A volley of blood bolts: @blood.')),
        ('{i_gold_staff} Gold', '<b>Light Beam</b> {=LightBeam}', ('1 світла; вдень 0', '1 света; днём 0', '1 light; 0 by day'), ('Промінь: @light.', 'Луч: @light.', 'Beam: @light.')),
        ('{i_spirit_staff} Spirit', '<b>Siphon</b>', '—', ('Тягне ектоплазму з привидів і духів-вартових у конусі 45° на 5 блоків; збирається дотиком, не діє при 1000 ектоплазми. Поки посох у руці, ви бачите духів (Spirit Vision).', 'Тянет эктоплазму из призраков и духов-стражей в конусе 45° на 5 блоков; собирается касанием, не работает при 1000 эктоплазмы. Пока посох в руке, вы видите духов (Spirit Vision).', 'Draws ectoplasm from ghosts and guardian spirits in a 45° cone out to 5 tiles; collected on contact, unusable at 1000 ectoplasm. While the staff is in hand you see spirits (Spirit Vision).')),
        ('{i_dark_staff} Dark', '<b>Persistent Orb</b> {=CorruptOrb}', ('1 темряви; 0 у темряві (немає ні дня, ні світла біля вас)', '1 тьмы; 0 в темноте (нет ни дня, ни света рядом с вами)', '1 darkness; free in the dark (no daylight and no light around you)'),
         ('Темна куля прямо вперед: пролітає крізь ворогів і шкодить дотиком, а влучивши в рельєф, прилипає на 10 с і лишається міною для тих, хто торкнеться. Перехоплений снаряд (Vortex, стріла) обеззброює її. Шкода росте з силою Dark.',
          'Тёмный шар прямо вперёд: пролетает сквозь врагов и вредит касанием, а попав в рельеф, прилипает на 10 с и остаётся миной для тех, кто коснётся. Перехваченный снаряд (Vortex, стрела) обезвреживает её. Урон растёт с силой Dark.',
          'A dark orb straight ahead: it passes through enemies hurting on contact, and when it hits terrain it sticks for 10 s as a mine for anyone who touches it. Intercepting it (Vortex, an arrow) disarms it. Damage grows with Dark power.')),
        (('Усі інші', 'Все остальные', 'All others'), '<b>Magic Missile</b> {=MagicMissileIcon}', ('1 життя', '1 жизнь', '1 life'), ('Магічні стріли: @magic.', 'Магические стрелы: @magic.', 'Magic bolts: @magic.')),
    ))

    b.h(('Bright Beacon у руці', 'Bright Beacon в руке', 'Bright Beacon in hand'))
    b.p(('Світну кульку {=lo_icon} <b>Bright Beacon</b> із Light-шляху можна підняти: вона стає посохом без злиття (Combine немає). У руці вона дає той самий <b>Light Beam</b>, що й Gold Staff, але без безкоштовного дня, і ще тримає на відстані тих, хто боїться світла, у радіусі 64 px (8 блоків).',
         'Светящийся шарик {=lo_icon} <b>Bright Beacon</b> с Light-пути можно поднять: он становится посохом без слияния (Combine нет). В руке он даёт тот же <b>Light Beam</b>, что и Gold Staff, но без бесплатного дня, и ещё держит на расстоянии тех, кто боится света, в радиусе 64 px (8 блоков).',
         'The glowing orb {=lo_icon} <b>Bright Beacon</b> from the Light path can be picked up: it becomes a staff that cannot be combined (no Combine). In hand it gives the same <b>Light Beam</b> as the Gold Staff but without the free daytime casting, and also keeps away those who fear light within 64 px (8 tiles).'))

@page('ward', ('Обереги', 'Обереги', 'Wards'), ('Тотеми з аурою на вісім стихій', 'Тотемы с аурой восьми стихий', 'Totems with an aura, one per element'))
def ward(b):
    b.p(('Оберіг вирізають із палиці. Узявши його в руки, тисніть <b>Infuse</b> й обирайте руну — один раз і назавжди. Потім носіть на спині чи поставте на землю.',
         'Оберег вырезают из палки. Взяв его в руки, жмите <b>Infuse</b> и выбирайте руну — один раз и навсегда. Потом носите на спине или поставьте на землю.',
         'A ward is carved from a stick. Hold it, press <b>Infuse</b> and pick a rune, once and for good. Then wear it on your back or set it down.'))
    b.table((('Руна', 'Руна', 'Rune'), ('Що треба для Infuse', 'Что нужно для Infuse', 'To infuse'), ('Дія', 'Действие', 'Effect'), ('Заряджається в руках, коли', 'Заряжается на носителе, когда', 'Recharges while carried if')),
            (('{ward_flow} Flow', ('стояти у воді', 'стоять в воде', 'stand in water'), ('повітря під водою; повільне падіння й висхідний потік', 'воздух под водой; медленное падение и восходящий поток', 'air under water; slow fall and updraft'), ('стоїте на суші', 'стоите на суше', 'you stand on dry ground')),
             ('{ward_heat} Heat', ('ліхтар при собі чи вогонь поруч', 'фонарь при себе или огонь рядом', 'a lantern on you or fire nearby'), ('гріє, гасить вас, не дає горіти', 'греет, тушит вас, не даёт гореть', 'warms, puts you out, keeps you from burning'), ('маєте ліхтар', 'есть фонарь', 'you carry a lantern')),
             ('{ward_nature} Nature', ('насіння, волокно чи рослини поруч', 'семя, волокно или растения рядом', 'seed, fibre or plants nearby'), ('лікує дерев\'яні й живі кінцівки (за дерев\'яного тулуба відрощує втрачені); нестабільний дає зачарування Nature, перетворює плоть на дерево й ранить її', 'лечит деревянные и живые конечности (при деревянном туловище отращивает потерянные); нестабильный даёт зачарование Nature, превращает плоть в дерево и ранит её', 'heals wooden and living limbs (with a wooden torso it regrows lost ones); unstable, it gives the Nature enchant, turns flesh to wood and hurts it'), ('ви у воді', 'вы в воде', 'you are in water')),
             ('{ward_blood} Blood', ('1 серце {i_heart}', '1 сердце {i_heart}', 'a heart {i_heart}'), ('лікує плоть, відрощує рожеві кінцівки, виліковує зомбі; нестабільний ранить гравців і з цієї шкоди вирощує ворожих плотників', 'лечит плоть, отращивает розовые конечности, исцеляет зомби; нестабильный ранит игроков и из этого урона выращивает враждебных плотьлингов', 'heals flesh, regrows pink limbs, cures rot; unstable, it wounds players and grows hostile fleshlings out of the damage'), ('є кінцівка з плоті на половині здоров\'я', 'есть конечность из плоти на половине здоровья', 'a flesh limb is at half health')),
             ('{ward_soul} Soul', ('вогник поруч (зникне)', 'огонёк рядом (исчезнет)', 'a wisp nearby (used up)'), ('не дає померти тим, хто поруч', 'не даёт умереть тем, кто рядом', 'keeps those nearby from dying'), ('вогник у радіусі', 'огонёк в радиусе', 'a wisp is in range')),
             ('{ward_spirit} Spirit', ('уламок привида {c_ghost_shard}', 'осколок призрака {c_ghost_shard}', 'a ghost shard {c_ghost_shard}'), ('заселяє трупи духом, проявляє привидів', 'заселяет трупы духом, проявляет призраков', 'stirs corpses, reveals ghosts'), ('власник уламка ще в грі', 'владелец осколка ещё в игре', 'the shard\'s owner is still playing')),
             ('{ward_light} Light', ('1 шматок золота {i_gold_drop}', '1 кусок золота {i_gold_drop}', 'a deformed gold chunk {i_gold_drop}'), ('лікує кінцівки; нестабільний перетворює їх на золото', 'лечит конечности; нестабильный превращает их в золото', 'heals limbs; unstable turns them to gold'), ('ви не в темряві', 'вы не в темноте', 'you are not in the dark')),
             ('{ward_dark} Dark', ('1 перлина темряви {i_dark_pearl}', '1 жемчужина тьмы {i_dark_pearl}', 'a dark pearl {i_dark_pearl}'), ('темрява всім поруч до 50 (+10 за кожен інший темний); нестабільний б\'є щупальцями', 'тьма всем рядом до 50 (+10 за каждый другой тёмный); нестабильный бьёт щупальцами', 'raises darkness nearby to 50 (+10 per other dark ward); unstable lashes tendrils'), ('завжди', 'всегда', 'always'))))
    b.h(('Матеріал і самоцвіт', 'Материал и самоцвет', 'Material and gem'))
    b.figs(('ward_mat0', ('дерево', 'дерево', 'wood')), ('ward_mat1', ('камінь', 'камень', 'stone')), ('ward_mat2', ('метал', 'металл', 'metal')),
           ('ward_mat3', ('золото', 'золото', 'gold')), ('ward_mat4', ('лецит', 'лецит', 'lecit')))
    b.ul(('Камінь: 25 {i_mat_stone}. Метал чи золото: шматок {i_metal_drop} / {i_gold_drop} на кам\'яний оберіг. Лецит: обидва по черзі або краплина лециту {i_lecit_drop} на кам\'яний оберіг; він ще й сильніший.',
          'Камень: 25 {i_mat_stone}. Металл или золото: кусок {i_metal_drop} / {i_gold_drop} на каменный оберег. Лецит: оба по очереди или капля лецита {i_lecit_drop} на каменный оберег; он ещё и сильнее.',
          'Stone: 25 {i_mat_stone}. Metal or gold: a chunk {i_metal_drop} / {i_gold_drop} on a stone ward. Lecit: both in turn, or a lecit drop {i_lecit_drop} on a stone ward; it is also stronger.'),
         ('Камінь і метал заряджаються швидше, золотий має найбільший радіус.', 'Камень и металл заряжаются быстрее, золотой имеет наибольший радиус.', 'Stone and metal recharge faster, gold reaches farthest.'),
         ('Самоцвіт підсилює й розширює ауру; нестабільний {i_unstable_gem} дає червону руну з побічними ефектами.',
          'Самоцвет усиливает и расширяет ауру; нестабильный {i_unstable_gem} даёт красную руну с побочными эффектами.',
          'A gem strengthens and widens the aura; an unstable one {i_unstable_gem} turns it red with side effects.'),
         ('Кілька оберегів поруч ділять заряджання між собою.', 'Несколько оберегов рядом делят зарядку между собой.', 'Wards close together share their recharge.'))


@page('enchants', ('Зачарування та самоцвіти', 'Зачарования и самоцветы', 'Enchantments and gems'),
      ('Що дають самоцвіти й насичення', 'Что дают самоцветы и насыщение', 'What gems and infusions do'), ('Зачарування', 'Зачарования', 'Enchants'))
def enchants(b):
    b.h(('Самоцвіти', 'Самоцветы', 'Gems'))
    b.figs(('i_weak_gem', 'Weak'), ('i_gem', 'Gem'), ('i_strong_gem', 'Strong'), ('i_unstable_gem', 'Unstable'))
    b.p(('Випадають, коли ви руйнуєте золотий блок (слабкий 1 з 5, звичайний 1 з 50, сильний і нестабільний 1 з 500).',
         'Выпадают, когда вы разрушаете золотой блок (слабый 1 из 5, обычный 1 из 50, сильный и нестабильный 1 из 500).',
         'They drop when you destroy a gold block (weak 1 in 5, gem 1 in 50, strong and unstable 1 in 500).'))
    b.table((('Самоцвіт', 'Самоцвет', 'Gem'), ('У тілі: сила · швидкість ніг', 'В теле: сила · скорость ног', 'In a body: strength · leg speed'), ('На посохові', 'На посохе', 'On a staff')),
            (('{i_weak_gem} Weak', '+25% · +10%', '+25%'), ('{i_gem} Gem', '+25% · +20%', '+50%'), ('{i_strong_gem} Strong', '+50% · +30%', '+75%'),
             ('{i_unstable_gem} Unstable', ('+50% · +30%, вибухає від ударів', '+50% · +30%, взрывается от ударов', '+50% · +30%, explodes when hit'), '+100%')))
    b.note(('Самоцвіт вставляють на операції в порожнє місце серця (серце потім можна повернути). Тіло з самоцвітом після смерті віддає його назад (слабкий — з шансом 1/2).',
            'Самоцвет вставляют на операции в пустое место сердца (сердце потом можно вернуть). Тело с самоцветом после смерти отдаёт его обратно (слабый — с шансом 1/2).',
            'A gem goes into the empty heart slot during surgery (the heart can go back afterwards). A gemmed body gives it up when it dies (a weak gem half the time).'))
    b.warn(('Нестабільний самоцвіт сам вибухає час від часу й від удару об землю. Тримати його в тілі — небезпечно для всіх поруч.',
            'Нестабильный самоцвет сам взрывается время от времени и от удара о землю. Держать его в теле опасно для всех рядом.',
            'An unstable gem blows up now and then and when it hits the ground. Keeping one in your body endangers everyone near.'))
    b.h(('Насичення', 'Насыщения', 'Infusions'))
    b.p(('Накладаються закляттями <b>Infuse</b> на предмет у руці. Споряджений предмет зберігає зачарування.',
         'Накладываются заклинаниями <b>Infuse</b> на предмет в руке. Экипированный предмет сохраняет зачарование.',
         'Cast with an <b>Infuse</b> spell on the held item. Equipping the item keeps the enchantment.'))
    b.table((('Насичення', 'Насыщение', 'Infusion'), ('Дія', 'Действие', 'Effect'), ('Школа', 'Школа', 'School')),
            ((('{=LifeInfuse} Життя', '{=LifeInfuse} Жизнь', '{=LifeInfuse} Life'), ('предмет левітує, з ним можна зв\'язатися', 'предмет левитирует, с ним можно связаться', 'floats, can be soul-linked'), '@soul'),
             (('{=DeathlyInfusion} Ектоплазма', '{=DeathlyInfusion} Эктоплазма', '{=DeathlyInfusion} Ectoplasm'), ('бачить і б\'є привидів; проти примарних удвічі', 'бьёт призраков; по призрачным вдвое', 'hurts ghosts; double against manifested ones'), '@spirit'),
             (('{=SearingInfusion} Тепло', '{=SearingInfusion} Тепло', '{=SearingInfusion} Heat'), ('5 с жару: запалює, плавить метал', '5 с жара: поджигает, плавит металл', '5 s of heat: ignites, melts metal'), '@heat'),
             (('{=HemoricInfusion} Кров', '{=HemoricInfusion} Кровь', '{=HemoricInfusion} Blood'), ('не можна зняти', 'нельзя снять', 'cannot be taken off'), '@blood'),
             (('{=LightInfuse} Світло', '{=LightInfuse} Свет', '{=LightInfuse} Light'), ('удари лікують; золото летить угору', 'удары лечат; золото летит вверх', 'blows heal; gold floats'), '@light'),
             (('{=DarkInfuse} Темрява', '{=DarkInfuse} Тьма', '{=DarkInfuse} Darkness'), ('отруює темрявою носія й сусідів', 'отравляет тьмой носителя и соседей', 'corrupts bearer and neighbours'), '@dark'),
             (('{=InfuseNature} Природа', '{=InfuseNature} Природа', '{=InfuseNature} Nature'), ('10 есенції; кінцівки тіла на 25% сильніші й на 25% повільніші', '10 эссенции; конечности тела на 25% сильнее и на 25% медленнее', '10 essence; on a body limbs are 25% stronger and slower'), '@nature')))
    b.note(('Слабкі самоцвіти також дає LandFish (@alchemy). Ними ж роблять Duram (@metal).',
            'Слабые самоцветы даёт и LandFish (@alchemy). Из них же делают Duram (@metal).',
            'The landfish also yields weak gems (@alchemy), and they turn metal into Duram (@metal).'))

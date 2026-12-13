"""One page per class."""
from gen import *

HOW = ('Як отримати', 'Как получить', 'How to get it')
CAN = ('Що вміє', 'Что умеет', 'What it does')
CLASS_COLORS = {}


def _peasant():
    rows = [('camp', 'Found a Faction!', [(100, 'mat_wood'), (75, 'mat_stone')], 50), ('tavern', 'Tavern', [(250, 'mat_wood'), (100, 'mat_stone')], 0),
            ('banditshack', 'Bandit Shack', [(150, 'mat_wood'), (25, 'mat_stone')], 0), ('fireplace', 'Campfire', [(50, 'mat_wood'), (25, 'mat_stone')], 0),
            ('woodchest', 'Wooden Chest', [(100, 'mat_wood')], 0), ('neutral_door', 'Neutral Door', [(50, 'mat_wood')], 0),
            ('wooden_platform', 'Wooden Platform', [(15, 'mat_wood')], 0), ('ladder', 'Ladder', [(10, 'mat_wood')], 0), ('lantern', 'Lantern', [(30, 'mat_wood')], 0),
            ('wood_block', 'Wood Block', [(10, 'mat_wood')], 0), ('stone_block', 'Stone Block', [(5, 'mat_stone')], 0)]
    out = []
    for b, label, mats, c in rows:
        reqs = [['blob', m, m, str(n)] for n, m in mats] + ([['coin', '', 'Coins', str(c)]] if c else [])
        out.append([lambda l, b=b, label=label: '%s <b>%s</b>' % (pic(b), label), lambda l, reqs=reqs: cost(reqs, l)])
    return table([ITEM, COST], out)


PEASANT = _peasant()


def klass(pid, name, color, blob, blurb, how, can, extra=(), pictures=None):
    CLASS_COLORS[pid] = (color, pictures[0] if pictures else blob)
    hp = BLOBS[blob]['hp'].rstrip('f')
    hearts = int(float(hp) * 2)
    page(pid, name, blurb, [
        figures(*[('c_%s.png' % b, BLOBS_NAMES.get(b, b)) for b in (pictures or [blob])]),
        p(('Здоров’я: <b>%d сердець</b>.' % hearts, 'Здоровье: <b>%d сердец</b>.' % hearts, 'Health: <b>%d hearts</b>.' % hearts)),
        h(HOW), p(how), h(CAN), ul(*can), *extra])


BLOBS_NAMES = {'peasant': 'Peasant', 'builder': 'Builder', 'knight': 'Knight', 'archer': 'Archer', 'soldat': 'Soldier',
               'royalguard': 'Royal Guard', 'engineer': 'Engineer', 'susengineer': 'Suspicious Engineer', 'bandit': 'Bandit',
               'slave': 'Slave', 'hardworkingslave': 'Hard Working Slave', 'hazmat': 'Hazmat', 'ninja': 'Ninja',
               'grappleknight': 'Grapple Knight', 'juggernaut': 'Juggernaut', 'freak': 'Freak', 'exosuit': 'Exosuit',
               'robosuit': 'Robosuit', 'mound': 'Mound', 'amogus': 'Amogus', 'viltrumite': 'Viltrumite', 'grandpa': 'Grandpa'}

klass('peasant', 'Peasant', '#b7a58a', 'peasant',
      ('Стартовий клас нейтралів', 'Стартовый класс нейтралов', 'The neutral starting class'),
      ('З’являєтесь ним, будучи нейтралом.', 'Появляетесь им, будучи нейтралом.', 'You spawn as it while neutral.'),
      [('Найслабший: копає, носить, будує найпростіше.', 'Самый слабый: копает, носит, строит простейшее.', 'The weakest: digs, carries, builds the basics.'),
       ('Може заснувати фракцію, вступити в наявну, поставити таверну чи бандитську халупу.', 'Может основать фракцию, вступить в существующую, поставить таверну или бандитскую лачугу.', 'Can found a faction, join one, or build a tavern or bandit shack.'),
       ('Помираючи, втрачає мало монет.', 'Умирая, теряет мало монет.', 'Loses few coins on death.'),
       ('Потрібен як жертва для деяких вівтарів.', 'Нужен как жертва для некоторых алтарей.', 'Used as a sacrifice at some altars.')],
      extra=[h(('Меню будівництва селянина', 'Меню строительства крестьянина', 'Peasant build menu')), PEASANT])

klass('builder', 'Builder', '#e6b85c', 'builder',
      ('Будує блоки та майстерні', 'Строит блоки и мастерские', 'Places blocks and workshops'),
      ('Вступ у фракцію, відродження після будівельника, або <b>Building for Dummies</b>.', 'Вступление во фракцию, возрождение после строителя, или <b>Building for Dummies</b>.', 'Join a faction, respawn after being one, or use <b>Building for Dummies</b>.'),
      [('Добуває дерево, камінь, руди; ставить блоки, двері, майстерні, заводи.', 'Добывает дерево, камень, руды; ставит блоки, двери, мастерские, заводы.', 'Mines wood, stone and ores; places blocks, doors, workshops, factories.'),
       ('Отримує безкоштовні матеріали біля своїх таборів.', 'Получает бесплатные материалы у своих лагерей.', 'Gets free materials near its camps.'),
       lambda l: link('building', ('Повний список споруд', 'Полный список построек', 'Full list of structures'))(l)])

klass('engineer', 'Engineer', '#f0933a', 'engineer',
      ('Міцніший будівельник для заводів', 'Более крепкий строитель для заводов', 'A sturdier builder for industry'),
      ('<b>Engineer’s Tools</b>: крафт у Mechanist’s Workshop, Wardrobe, у торговців і деяких богів.', '<b>Engineer’s Tools</b>: крафт в Mechanist’s Workshop, Wardrobe, у торговцев и некоторых богов.', '<b>Engineer’s Tools</b>: Mechanist’s Workshop, Wardrobe, some merchants and gods.'),
      [('Будує все те саме, що й будівельник, і має більше здоров’я.', 'Строит всё то же, что и строитель, и имеет больше здоровья.', 'Builds what a builder does, with more health.'),
       ('Його меню не вимагає адмінських деталей для фільтрів, насосів, сховищ і реакторів, які в меню будівельника заблоковані.', 'В его меню нет админского требования, которым в меню строителя заблокированы лаунчеры, сепараторы, баки, реакторы и т. п.', 'Its menu lacks the admin-only requirement that locks launchers, separators, tanks and reactors in the builder menu.'),
       ('Ракетний майданчик він ставить з ключем Wrench.', 'Стартовую площадку ракет он ставит с Wrench.', 'Launch pads need a Wrench.')],
      pictures=['engineer', 'susengineer'],
      extra=[h('Suspicious Engineer'), p(('<b>Suspicious Engineer’s Tools</b> (Wardrobe: залізо + 1000 монет) роблять нейтрального інженера-«шпигуна» з тим самим меню.', '<b>Suspicious Engineer’s Tools</b> (Wardrobe: железо + 1000 монет) делают нейтрального инженера-«шпиона» с тем же меню.', '<b>Suspicious Engineer’s Tools</b> (Wardrobe: iron + 1000 coins) make a neutral “spy” engineer with the same menu.'))])

klass('knight', 'Knight', '#e06a6a', 'knight',
      ('Меч, щит і бомби', 'Меч, щит и бомбы', 'Sword, shield and bombs'),
      ('Відродження воїном у фракції.', 'Возрождение воином во фракции.', 'Respawn as a fighter of a faction.'),
      [('Рубає мечем, блокує щитом, кидає бомби.', 'Рубит мечом, блокирует щитом, бросает бомбы.', 'Slashes, shields, throws bombs.'),
       ('Може носити бочку (Keg).', 'Может носить бочку (Keg).', 'Can carry a keg.'),
       ('Користується вогнепальною зброєю та бронею, як і інші людські класи.', 'Пользуется огнестрелом и бронёй, как и другие людские классы.', 'Uses guns and armour like other human classes.')])

klass('archer', 'Archer', '#8fd06a', 'archer',
      ('Лук і стріли', 'Лук и стрелы', 'Bow and arrows'),
      ('Відродження після лучника.', 'Возрождение после лучника.', 'Respawn after being an archer.'),
      [('Стріляє звичайними, вогняними, водяними та бомбовими стрілами.', 'Стреляет обычными, огненными, водяными и бомбовыми стрелами.', 'Shoots regular, fire, water and bomb arrows.'),
       ('Має гак.', 'Имеет крюк.', 'Has a grapple.')])

klass('soldat', 'Soldier', '#6fb3e6', 'soldat',
      ('Мобільний стрілець із ножем', 'Мобильный стрелок с ножом', 'A mobile gunner with a knife'),
      ('<b>Soldier’s Suit of Armor</b> з Wardrobe (8 залізних зливків + 250 монет).', '<b>Soldier’s Suit of Armor</b> из Wardrobe (8 железных слитков + 250 монет).', '<b>Soldier’s Suit of Armor</b> from the Wardrobe (8 iron ingots + 250 coins).'),
      [('Швидкий і гнучкий клас для стрілецької зброї.', 'Быстрый и гибкий класс для стрелкового оружия.', 'A fast, flexible class for gunplay.'),
       ('Має добрий ніж на випадок втрати зброї.', 'Имеет хороший нож на случай потери оружия.', 'Carries a good knife as a fallback.')])

klass('royalguard', 'Royal Guard', '#c9a0ff', 'royalguard',
      ('Важка броня та великий щит', 'Тяжёлая броня и большой щит', 'Heavy armour and a big shield'),
      ('<b>Royal Guard Armor</b>: Armory або Wardrobe.', '<b>Royal Guard Armor</b>: Armory или Wardrobe.', '<b>Royal Guard Armor</b>: Armory or Wardrobe.'),
      [('Сильно зменшує шкоду; щит витримує багато, але рух повільний.', 'Сильно снижает урон; щит выдерживает многое, но движение медленное.', 'Takes much less damage; the shield is tough, movement is slow.'),
       ('Коли гине, броня падає й її можна підібрати.', 'При гибели броня выпадает и её можно подобрать.', 'Drops the armour on death.')])

klass('grappleknight', 'Grapple Knight', '#55c8c0', 'grappleknight',
      ('Лицар із гаком', 'Рыцарь с крюком', 'A knight with a grapple'),
      ('<b>Grappling Hook for Dummies</b>. Постійної крамниці для нього в коді не знайдено.', '<b>Grappling Hook for Dummies</b>. Постоянной лавки для него в коде не найдено.', '<b>Grappling Hook for Dummies</b>. No regular shop for it was found in the code.'),
      [('Меч і щит лицаря плюс гак-кішка.', 'Меч и щит рыцаря плюс крюк-кошка.', 'Knight’s sword and shield plus a grappling hook.')])

klass('bandit', 'Bandit', '#c98a4b', 'bandit',
      ('Нейтральний розбійник', 'Нейтральный разбойник', 'A neutral outlaw'),
      ('Біля <b>Bandit Shack</b> (селянин може збудувати її: 150 дерева, 25 каменю).', 'У <b>Bandit Shack</b> (крестьянин может построить её: 150 дерева, 25 камня).', 'At a <b>Bandit Shack</b> (a peasant can build one: 150 wood, 25 stone).'),
      [('Нейтрал: не належить фракції.', 'Нейтрал: не принадлежит фракции.', 'Neutral, belongs to no faction.'),
       ('Отримує +10 монет за кожен удар по гравцю.', 'Получает +10 монет за каждый удар по игроку.', 'Gets +10 coins for each hit on a player.'),
       ('Бореться ножем і бомбами, купує дешеву бандитську зброю.', 'Дерётся ножом и бомбами, покупает дешёвое бандитское оружие.', 'Fights with a blade and bombs; buys cheap bandit guns.')])

klass('slave', 'Slave', '#9a9aa8', 'slave',
      ('Раб із ядром на ланцюгу', 'Раб с ядром на цепи', 'A slave on a ball and chain'),
      ('Лідер поневолює учасника, або вас заковують кайданами (<b>Slavemaster’s Kit</b>).', 'Лидер порабощает участника, или вас заковывают кандалами (<b>Slavemaster’s Kit</b>).', 'A leader enslaves a member, or someone shackles you with the <b>Slavemaster’s Kit</b>.'),
      [('Прикутий до залізного ядра; може копати й будувати для господаря.', 'Прикован к железному ядру; может копать и строить для хозяина.', 'Chained to an iron ball; can mine and build for the owner.'),
       ('Додає 1 до утримання фракції-власника.', 'Добавляет 1 к содержанию фракции-хозяина.', 'Adds 1 upkeep to the owning faction.'),
       ('Майже не втрачає монет при смерті.', 'Почти не теряет монет при смерти.', 'Loses hardly any coins on death.')],
      pictures=['slave', 'hardworkingslave'],
      extra=[h('Hard Working Slave'), p(('Витриваліший різновид (13 сердець) із золотим ядром.', 'Более выносливая разновидность (13 сердец) с золотым ядром.', 'A tougher variant (13 hearts) with a golden ball.'))])

klass('hazmat', 'Hazmat', '#e6d84a', 'hazmat',
      ('Костюм хімічного захисту', 'Костюм химзащиты', 'Hazardous materials suit'),
      ('<b>Hazmat Suit</b>: Mechanist’s Workshop або Wardrobe (75 мітрилу + 500 монет).', '<b>Hazmat Suit</b>: Mechanist’s Workshop или Wardrobe (75 мифрила + 500 монет).', '<b>Hazmat Suit</b>: Mechanist’s Workshop or Wardrobe (75 mithril + 500 coins).'),
      [('Захищає від вогню, отруйних газів, радіації та утоплення.', 'Защищает от огня, ядовитых газов, радиации и утопления.', 'Protects from fire, toxic gas, radiation and drowning.'),
       ('Незамінний біля реактора, мітрилу та в мертвих біомах.', 'Незаменим у реактора, мифрила и в мёртвых биомах.', 'Essential around reactors, mithril and dead biomes.')])

klass('ninja', 'Ninja', '#7a7ad0', 'ninja',
      ('Швидкий майстер кодексу ніндзя', 'Быстрый мастер кодекса ниндзя', 'A fast master of the ninja codex'),
      ('<b>Ancient Weaboo Scroll</b>: Wardrobe (4000 монет, колода, клаксон, ящик-компаньйон і Bobomax) або з Mystery Box.', '<b>Ancient Weaboo Scroll</b>: Wardrobe (4000 монет, бревно, клаксон, ящик-компаньон и Bobomax) или из Mystery Box.', '<b>Ancient Weaboo Scroll</b>: Wardrobe (4000 coins, a log, a klaxon, a companion box and Bobomax) or a Mystery Box.'),
      [('Стрибає вище й бігає швидше.', 'Прыгает выше и бегает быстрее.', 'Jumps higher and runs faster.'),
       ('Б’ється клинком.', 'Дерётся клинком.', 'Fights with a blade.')])

klass('juggernaut', 'Juggernaut / Freak', '#e2503f', 'juggernaut',
      ('Гіганти з молотом', 'Гиганты с молотом', 'Giants with a hammer'),
      ('<b>Juggernaut’s Hammer</b> (лут: Mystery Box тощо). <b>Freak</b> — 24 серця — виходить зі стероїдів, коли минає їхня дія.', '<b>Juggernaut’s Hammer</b> (лут: Mystery Box и т. п.). <b>Freak</b> — 24 сердца — получается из стероидов, когда проходит их действие.', '<b>Juggernaut’s Hammer</b> (loot such as a Mystery Box). <b>Freak</b> (24 hearts) is what steroids turn you into when they wear off.'),
      [('40 сердець; вибухи завдають половину шкоди.', '40 сердец; взрывы наносят половину урона.', '40 hearts; explosions deal half damage.'),
       ('Нищить блоки та людей молотом, хапає жертв (права кнопка).', 'Крушит блоки и людей молотом, хватает жертв (правая кнопка).', 'Smashes blocks and people, grabs victims (right click).'),
       ('Молот падає після смерті.', 'Молот выпадает после смерти.', 'The hammer drops on death.')],
      pictures=['juggernaut', 'freak'])

klass('exosuit', 'Exosuit / Robosuit', '#7fd6ff', 'exosuit',
      ('Екзоскелети', 'Экзоскелеты', 'Powered suits'),
      ('<b>Exosuit</b>: молекулярний фабрикатор (пласталь, сталь, мітрил або реконструкція). <b>Robosuit</b>: Wardrobe (2000 монет, 100 титану, 200 дроту, 200 батарей).', '<b>Exosuit</b>: молекулярный фабрикатор. <b>Robosuit</b>: Wardrobe (2000 монет, 100 титана, 200 провода, 200 батарей).', '<b>Exosuit</b>: the molecular fabricator. <b>Robosuit</b>: Wardrobe (2000 coins, 100 titanium, 200 wire, 200 batteries).'),
      [('Сильний захист від куль, дробу, радіації та молотів.', 'Сильная защита от пуль, дроби, радиации и молотов.', 'Strong protection against bullets, shot, radiation and hammers.'),
       ('Швидші й стрибучіші за людину.', 'Быстрее и прыгучее человека.', 'Faster and jumpier than a human.'),
       ('<b>Струм завдає у 10 разів більше шкоди.</b>', '<b>Ток наносит в 10 раз больше урона.</b>', '<b>Electricity deals 10× damage.</b>')],
      pictures=['exosuit', 'robosuit'])

klass('mound', 'Mound', '#6fae5a', 'mound',
      ('Жива купа з темної магії', 'Живая куча из тёмной магии', 'A living heap of dark magic'),
      ('<b>Dark Magic Scroll</b>. Звичайного джерела в крамницях не знайдено; ще можна стати ним від Polymorphine.', '<b>Dark Magic Scroll</b>. Обычного источника в лавках не найдено; ещё можно стать им от Polymorphine.', '<b>Dark Magic Scroll</b>. No shop source was found; Polymorphine can also turn you into one.'),
      [('60 сердець, повільний.', '60 сердец, медленный.', '60 hearts, slow.'),
       ('Радіація майже не шкодить; породжує Pigger.', 'Радиация почти не вредит; порождает Pigger.', 'Barely hurt by radiation; spawns Piggers.')])

klass('amogus', ('Інші створіння', 'Прочие существа', 'Other beings'), '#ff6f91', 'amogus',
      ('Amogus, Viltrumite, Grandpa та перетворення', 'Amogus, Viltrumite, Grandpa и превращения', 'Amogus, Viltrumite, Grandpa and transformations'),
      ('Перетворення від препаратів (Polymorphine) та подій; Viltrumite й Grandpa — особливі, звичайного джерела не знайдено.', 'Превращения от препаратов (Polymorphine) и событий; Viltrumite и Grandpa — особые, обычного источника не найдено.', 'Transformations from drugs (Polymorphine) and events; Viltrumite and Grandpa are special, with no regular source found.'),
      [('<b>Amogus</b>: 20 сердець, імунітет до газів, гине в плюшевого Amogus.', '<b>Amogus</b>: 20 сердец, иммунитет к газам, после смерти остаётся плюшевый Amogus.', '<b>Amogus</b>: 20 hearts, gas immune, leaves an Amogus plushie.'),
       ('<b>Viltrumite</b>: 30 сердець, літає, вибухає з ядерною силою.', '<b>Viltrumite</b>: 30 сердец, летает, бьёт с ядерной силой.', '<b>Viltrumite</b>: 30 hearts, flies, hits with nuclear force.'),
       ('<b>Grandpa</b>: левітує, невразливий, не захоплює баз.', '<b>Grandpa</b>: левитирует, неуязвим, не захватывает базы.', '<b>Grandpa</b>: levitates, invulnerable, cannot capture.')],
      pictures=['amogus', 'viltrumite', 'grandpa'])

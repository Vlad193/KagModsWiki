HEAD = (('Закляття', 'Заклинание', 'Spell'), ('Шлях і ціна', 'Путь и цена', 'Path and price'), ('Ціна', 'Цена', 'Cost'),
        ('Тип', 'Тип', 'Type'), ('Перезарядка', 'Перезарядка', 'Cooldown'), ('Що робить', 'Что делает', 'What it does'))
H = ('Рука', 'Рука', 'Hand')
I = ('Миттєве', 'Мгновенное', 'Instant')
T = ('Утримуване', 'Удерживаемое', 'Held')
V = ('Інвентарне', 'Инвентарное', 'Inventory')
P = ('Пасивне', 'Пассивное', 'Passive')


def spell(icon, name, need, cost, kind, cd, what):
    return ('<span style="white-space:nowrap">{=%s} <b>%s</b></span>' % (icon, name), need, cost, kind, ('%s с' % cd, '%s с' % cd, '%s s' % cd) if cd else '—', what)


def amount(n, ua, ru, en):
    return ('%s %s' % (n, ua), '%s %s' % (n, ru), '%s %s' % (n, en))


def life(n):
    return amount(n, 'життя', 'жизни', 'life')


def ecto(n):
    return amount(n, 'ектоплазми', 'эктоплазмы', 'ectoplasm')


def blood(n):
    return amount(n, 'крові', 'крови', 'blood')


def nature_(n):
    return amount(n, 'природи', 'природы', 'nature')


def heat_(n):
    return amount(n, 'тепла', 'тепла', 'heat')


def light_(n):
    return amount(n, 'світла', 'света', 'light')


def dark_(n):
    return amount(n, 'темряви', 'тьмы', 'darkness')


def need(res, n):
    return amount('≥ %s' % n, *res)

PATHS = {
    'InnerFire': 'Inner Fire', 'OuterFire': 'Outer Fire', 'Tranquil': 'Tranquil', 'Summon': 'Summon',
    'Transformation': 'Transformation', 'Bloodletting': 'Bloodletting', 'Manifestation': 'Manifestation',
    'Harvest': 'Harvest', 'Unnerving': 'Unnerving', 'Soul': 'Soul', 'Illusion': 'Illusion', 'Healing': 'Healing',
    'Teleport': 'Teleport', 'Pact': 'Pact', 'Murder': 'Murder', 'Water': 'Water', 'Wind': 'Wind',
}


def pth(path, base, kind='study'):
    name = '<b>%s</b>' % PATHS[path]
    if kind == 'starter':
        return ('%s: стартове, безкоштовне' % name, '%s: стартовое, бесплатное' % name, '%s: starter, free' % name)
    if kind == 'sustained':
        return ('%s: база %s XP; XP йде, поки діє' % (name, base), '%s: база %s XP; XP идёт, пока действует' % (name, base),
                '%s: base %s XP; trains while active' % (name, base))
    return ('%s: база %s XP' % (name, base), '%s: база %s XP' % (name, base), '%s: base %s XP' % (name, base))


LIFE = ('життя', 'жизни', 'life')
ECTO = ('ектоплазми', 'эктоплазмы', 'ectoplasm')
BLOOD = ('крові', 'крови', 'blood')
NAT = ('природи', 'природы', 'nature')
TEMP = ('температура', 'температура', 'temperature')
LIG = ('світла', 'света', 'light')
DARK = ('темряви', 'тьмы', 'darkness')


@page('soul', ('Soul — життя', 'Soul — жизнь', 'Soul — life'), ('Зв\'язки душ і кулі життя', 'Связи душ и шары жизни', 'Soul links and orbs of life'))
def soul(b):
    b.figs(('c_wisp', ('Вогник', 'Огонёк', 'Wisp')), ('i_wisp_jar', 'Wisp jar'), ('i_life_oil_jar', 'Life oil'), ('altar_life', ('Вівтар Life', 'Алтарь Life', 'Life altar')))
    b.h(('Як накопичити', 'Как накопить', 'Filling the store'))
    b.ul(('Жива людина має 20 і сама відновлює по 1 кожні 10 с, але лише до 100 і лише поки ектоплазми не більше, ніж життя.',
          'У живого человека есть 20, и он сам восстанавливает по 1 каждые 30 с, но только до 100 и только пока эктоплазмы не больше, чем жизни.',
          'A living human has 20 and regains 1 every 30 s, only up to 100 and only while ectoplasm does not exceed life.'),
         ('Вище 100 — тільки ззовні: {i_wisp_jar} банка з вогником (+5, але ранить), {i_life_oil_jar} життєва олія (+10). Як зробити — @jars.',
          'Выше 100 — только извне: {i_wisp_jar} банка с огоньком (+5, но ранит), {i_life_oil_jar} жизненное масло (+10). Как сделать — @jars.',
          'Above 100 only from outside: a wisp jar {i_wisp_jar} (+5, but it hurts) or life oil {i_life_oil_jar} (+10). See @jars.'),
         ('Вогники летять із Дерева життя (@plants); вівтар Life тримає біля себе до 8, беручи силу з дерева поруч.',
          'Огоньки вылетают из Дерева жизни (@plants); алтарь Life держит возле себя до 8, беря силу у дерева рядом.',
          'Wisps come from the Life Tree (@plants); a Life altar keeps up to 8 around it, drawing on a tree nearby.'),
         ('Після Life Link + Life Flow можна тягнути життя просто з Дерева життя.', 'После Life Link + Life Flow можно тянуть жизнь прямо из Дерева жизни.',
          'Once you have Life Link and Life Flow you can draw life straight from the Life Tree.'))
    b.note(('Понад 100 життя ви бачите душі («soul vision»).', 'Свыше 100 жизни вы видите души («soul vision»).', 'Above 100 life you can see souls.'))
    b.h(('Закляття', 'Заклинания', 'Spells'))
    b.table(HEAD, (
        spell('LifeLink', 'Life Link', pth('Soul', 0, 'starter'), '—', I, 0.2, ('Зв\'язати душу з ціллю біля курсора (до 320 px × сила). Бачите очима одне одного. Повторно — розірвати.', 'Связать душу с целью у курсора (до 320 px × сила). Видите глазами друг друга. Повторно — разорвать.', 'Link souls with a target at the cursor (up to 320 px × power). You see through each other. Cast again to break.')),
        spell('LifeFlow', 'Life Flow', pth('Soul', 1, 'sustained'), '—', I, 0.3, ('Перемикач по колу: вимк → тягнути життя зі зв\'язаного → вимк → віддавати.', 'Переключатель по кругу: выкл → тянуть жизнь из связанного → выкл → отдавать.', 'Cycles off → drain the linked one → off → give to it.')),
        spell('LifeKiss', "Wisp's Kiss", pth('Unnerving', 0, 'starter'), life(1), H, 0, ('Самонавідна іскра: шкода і +1 життя цілі.', 'Самонаводящаяся искра: урон и +1 жизни цели.', 'A homing mote: damage and +1 life to the target.')),
        spell('LifeInfuse', 'Infuse: Life', pth('Soul', 2, 'study'), life(50), V, 5, ('Дає цілі в руці 50 душі. Гуманоїд оживає, доки душа не скінчиться; інші предмети левітують і ними можна керувати.', 'Даёт цели в руке 50 души. Гуманоид оживает, пока душа не кончится; другие предметы левитируют и ими можно управлять.', 'Gives the held target 50 soul. A humanoid is animated until its soul runs out; other objects float and can be steered.')),
        spell('LifeBurst', 'Unnerving Burst', pth('Unnerving', 3, 'study'), life(10), H, 0, ('Куля, що розпадається на 8 менших.', 'Шар, распадающийся на 8 меньших.', 'An orb that bursts into 8 smaller ones.')),
        spell('LifeFalter', 'Unnerving Falter', pth('Unnerving', 3, 'study'), life(4), H, 0, ('8 іскор навсібіч, інші кулі летять назад.', '8 искр во все стороны, остальные шары летят назад.', '8 sparks around you; other orbs reverse.')),
        spell('LifeForceOrb', 'Unnerving Force', pth('Unnerving', 4, 'study'), life(5), H, 0, ('Куля, що штовхає інші кулі.', 'Шар, толкающий другие шары.', 'An orb that shoves other orbs.')),
        spell('SummonWisp', 'Summon: Wisp', pth('Soul', 4, 'study'), life(10), I, 5, ('Власний вогник, дружній людям.', 'Свой огонёк, дружественный людям.', 'A wisp of your own, friendly to humans.')),
        spell('LifeParting', 'Unnerving Parting', pth('Unnerving', 5, 'study'), life(40), H, 0, ('Дві великі кулі вгору; всі кулі діляться.', 'Два больших шара вверх; все шары делятся.', 'Two large orbs upward; all orbs split.')),
        spell('FormWisp', 'Form: Wisp', pth('Soul', 5, 'study'), ('все життя', 'вся жизнь', 'all your life'), I, 1, ('Душа виходить із тіла вогником, яким ви керуєте.', 'Душа выходит из тела огоньком, которым вы управляете.', 'Your soul leaves as a wisp that you control.')),
        spell('LifeGlobe', 'Unnerving Globe', pth('Unnerving', 6, 'study'), life(20), H, 0, ('Величезна куля життя.', 'Огромный шар жизни.', 'A huge orb of life.')),
        spell('SoulInfuse', 'Infuse: Soul', pth('Soul', 6, 'study'), ('все, крім 1', 'всё, кроме 1', 'all but 1'), V, 5, ('Переселитися в зв\'язане тіло без душі (вашого життя має бути більше, ніж у нього).', 'Переселиться в связанное тело без души (вашей жизни должно быть больше, чем у него).', 'Move into a linked soulless body (you need more life than it has).')),
        spell('LifeCage', 'Unnerving Cage', pth('Unnerving', 7, 'study'), life(100), H, 15, ('Дві великі кулі, які породжують менші.', 'Два больших шара, порождающих меньшие.', 'Two large orbs that keep spawning smaller ones.')),
        ('<b>Soul Vision</b>', pth('Soul', 0, 'study'), '—', P, '—', ('Показує душі й зв\'язки між ними.', 'Показывает души и связи между ними.', 'Reveals souls and the links between them.')),
    ))
    b.note(('Кулі б\'ють ворогів на 0.5 × сила × розмір (8, 16, 32 чи 64). Натиск без заряду не створює нових куль, а керує вже випущеними кулями вашої команди. Ціни взято з коду: описи в грі занижують їх.',
            'Шары бьют врагов на 0.5 × сила × размер (8, 16, 32 или 64). Нажатие без заряда не создаёт новых шаров, а управляет уже выпущенными шарами вашей команды. Цены взяты из кода: описания в игре занижают их.',
            'Orbs hit enemies for 0.5 × power × size (8, 16, 32 or 64). A tap without charge makes no new orbs; it steers your team\'s existing ones. Costs are from the code: the in-game descriptions understate them.'))
    b.h(('Вогники з елементалів', 'Огоньки из элементалей', 'Wisps from elementals'))
    b.p(('Розбита голова кам\'яного елементаля {c_elemental_head} завжди випускає вогника {c_wisp}. @nights',
         'Разбитая голова каменного элементаля {c_elemental_head} всегда выпускает огонька {c_wisp}. @nights',
         'Breaking a stone elemental\'s head {c_elemental_head} always releases a wisp {c_wisp}. @nights'))


@page('spirit', ('Spirit — ектоплазма', 'Spirit — эктоплазма', 'Spirit — ectoplasm'), ('Смерть, привиди, коса', 'Смерть, призраки, коса', 'Death, ghosts, the scythe'))
def spirit(b):
    b.figs(('body_soul', ('Привид', 'Призрак', 'Ghost')), ('body_wraith', 'Wraith'), ('i_ectoplasma_jar', 'Ectoplasma'))
    b.h(('Як накопичити', 'Как накопить', 'Filling the store'))
    b.ul(('Смерть перетворює все життя на ектоплазму. Привидом ви вже можете вчити закляття, а потім повернутися в тіло.',
          'Смерть превращает всю жизнь в эктоплазму. Уже призраком можно учить заклинания, а потом вернуться в тело.',
          'Death turns all your life into ectoplasm. You can learn spells as a ghost and then return to a body.'),
         ('{i_ectoplasma_jar} ectoplasma (+10): зберіть ектоплазму в банку й киньте банку в багаття (або переженіть в алхімії, @alchemy).',
          '{i_ectoplasma_jar} ectoplasma (+10): соберите эктоплазму в банку и бросьте банку в костёр (или перегоните в алхимии, @alchemy).',
          '{i_ectoplasma_jar} ectoplasma (+10): bottle ectoplasm and throw the jar into a campfire (or distil it, @alchemy).'),
         ('Краплі ектоплазми самі летять до привидів і тих, у кого вже ≥ 50 або є духовний зір. Їх дають лілії й вівтар Death.',
          'Капли эктоплазмы сами летят к призракам и тем, у кого уже ≥ 50 или есть духовное зрение. Их дают лилии и алтарь Death.',
          'Ectoplasm drops drift to ghosts and to anyone with 50+ or spirit sight. Lilies and Death altars make them.'),
         ('Запас тане лише в привида (1 кожні 3 с) і з примарними кінцівками (1 за кожну, у воді 10). Темрява може покривати частину витрат привида. На нулі привид гине.',
          'Запас тает только у призрака (1 каждые 3 с) и с призрачными конечностями (1 за каждую, в воде 10). Тьма может покрывать часть расхода призрака. На нуле призрак гибнет.',
          'The store drains only for a ghost (1 every 3 s) and for wraith limbs (1 each, 10 in water). Darkness can pay part of a ghost\'s cost. At zero the ghost is gone.'),
         ('У живого з ектоплазмою на місці втрачених кінцівок виростають ефірні.',
          'У живого с эктоплазмой на месте потерянных конечностей вырастают эфирные.',
          'A living body with ectoplasm grows ethereal limbs where limbs are missing.'))
    b.h(('Закляття', 'Заклинания', 'Spells'))
    b.table(HEAD, (
        spell('PossessIcon', 'Ethereal Possession', pth('Manifestation', 0, 'starter'), '—', I, 1, ('Вийти з тіла привидом (ектоплазма, темрява й природа лишаються з вами). Залишена душа тримає тіло для вас. Привидом — вселитися в нічийне тіло за 3 блоки.', 'Выйти из тела призраком (эктоплазма, тьма и природа остаются с вами). Оставленная душа держит тело для вас. Призраком — вселиться в ничьё тело в 3 блоках.', 'Leave your body as a ghost, keeping ectoplasm, darkness and nature; soul left behind keeps the body yours. As a ghost, enter a free body within 3 tiles.')),
        spell('EtherealSowing', 'Ethereal Sowing', pth('Harvest', 0, 'starter'), ecto(10), I, 5, ('Насіння смерті чіпляється до живого й перетворює його життя на ектоплазму.', 'Семя смерти цепляется к живому и превращает его жизнь в эктоплазму.', 'A death seed clings to the living and turns life into ectoplasm.')),
        spell('DeathlyManifestIcon', 'Ethereal Manifest', pth('Manifestation', 1, 'study'), '—', I, 1, ('Ефірні кінцівки стають примарними (твердими); кожна їсть ектоплазму, у воді вдесятеро швидше. Зламана примарна кінцівка відростає; зламаний тулуб вимикає форму.', 'Эфирные конечности становятся призрачными (твёрдыми); каждая ест эктоплазму, в воде вдесятеро быстрее. Сломанная призрачная конечность отрастает; сломанное туловище отключает форму.', 'Ethereal limbs turn solid wraith limbs; each drains ectoplasm, ten times faster in water.')),
        spell('EtherealIllusion', 'Ethereal Illusion', pth('Manifestation', 2, 'study'), ecto(10), I, 0.2, ('Двійник на 10 с; повторний каст міняє вас місцями.', 'Двойник на 10 с; повторный каст меняет вас местами.', 'A double for 10 s; cast again to swap places.')),
        spell('SummonSpirit', 'Summon: Spirit', pth('Harvest', 2, 'study'), ecto(50), V, 15, ('Дух-вартовий біля точки прицілу: дає огляд і висмоктує ектоплазму з чужих.', 'Дух-страж у точки прицела: даёт обзор и высасывает эктоплазму из чужих.', 'A guardian spirit at the aim point: it watches and drains intruders.')),
        spell('DeathlyInfusion', 'Infuse: Ectoplasm', pth('Manifestation', 3, 'study'), ecto(50), V, 5, ('Дає гуманоїду в руці 50 ектоплазми й зачарування Spirit. Його спорядження б\'є привидів, по матеріалізованих — вдвічі сильніше, і лишається в ефірній формі.', 'Даёт гуманоиду в руке 50 эктоплазмы и зачарование Spirit. Его снаряжение бьёт призраков, по материализованным — вдвое сильнее, и остаётся в эфирной форме.', 'Gives a held humanoid 50 spirit and the Spirit enchantment. Its gear hurts ghosts, hits manifested ones for double and stays equipped in ghost form.')),
        spell('si_icon', 'Ethereal Reap', pth('Harvest', 4, 'study'), ecto(100), I, 10, ('Кидок коси: збирає ектоплазму й насіння. Далі безкоштовно кожні 5 с. У формі Manifest — коса в руці (шкода 6).', 'Бросок косы: собирает эктоплазму и семена. Дальше бесплатно каждые 5 с. В форме Manifest — коса в руке (урон 6).', 'Throws a scythe that gathers ectoplasm and seeds; later casts are free every 5 s. While manifested it is a weapon in hand (damage 6).')),
        ('<b>Spirit Vision</b>', pth('Harvest', 0, 'study'), '—', P, '—', ('Показує привидів, примарні кінцівки й блукаючі духи.', 'Показывает призраков, призрачные конечности и блуждающие духи.', 'Reveals ghosts, spectral limbs and wandering spirit.')),
    ))

    b.h(('Меморіальний камінь', 'Мемориальный камень', 'The memorial stone'))
    b.figs(('b_memorial', ('Меморіальний камінь', 'Мемориальный камень', 'Memorial stone')))
    b.ul(('На кожній згенерованій карті стоїть один камінь, у печері біля дна (@world).',
          'На каждой сгенерированной карте стоит один камень, в пещере у дна (@world).',
          'Every generated map has one stone, in a cave near the bottom (@world).'),
         ('У радіусі 8 блоків усі бачать привидів, примарні кінцівки, насіння смерті й духів-вартових, а на суші примарні кінцівки Manifest не їдять ектоплазму.',
          'В радиусе 8 блоков все видят призраков, призрачные конечности, семена смерти и духов-стражей, а на суше призрачные конечности Manifest не едят эктоплазму.',
          'Within 8 tiles everyone sees ghosts, spectral limbs, death seeds and guardian spirits, and on dry land Manifest wraith limbs eat no ectoplasm.'),
         ('Краплі ектоплазми поблизу не зникають, а підтягуються до каменя. Привидів видно ширше, тож тут легко збирати XP шляхів Manifestation і Harvest (+50%, @magic).',
          'Капли эктоплазмы поблизости не исчезают, а подтягиваются к камню. Призраков видно шире, так что здесь легко копить XP путей Manifestation и Harvest (+50%, @magic).',
          'Ectoplasm drops nearby do not fade and are pulled toward the stone. Here the Manifestation and Harvest paths earn XP easily (+50%, @magic).'))


@page('blood', ('Blood — кров', 'Blood — кровь', 'Blood — blood'), ('Лікування, крила, залежність', 'Лечение, крылья, зависимость', 'Healing, wings, addiction'))
def blood_page(b):
    b.figs(('i_blood_jar', 'Blood jar'), ('altar_blood', ('Вівтар Blood', 'Алтарь Blood', 'Blood altar')), ('i_blood_shirt', ('Нагрудник крові', 'Нагрудник крови', 'Blood breastplate')))
    b.h(('Як накопичити', 'Как накопить', 'Filling the store'))
    b.p(('Звичайне тіло тримає не більше 100. Щоб відкрити школу, треба один раз перевищити 100:',
         'Обычное тело держит не больше 100. Чтобы открыть школу, нужно один раз превысить 100:',
         'An ordinary body holds at most 100. To open the school you must go past 100 once:'))
    b.ul(('<b>Вівтар Blood</b>: принесіть у жертву кінцівки {i_flesh_limb} (10 крові) чи трупи; краплі, що вилетіли, вбирає будь-хто поруч.',
          '<b>Алтарь Blood</b>: принесите в жертву конечности {i_flesh_limb} (10 крови) или трупы; вылетевшие капли впитывает любой рядом.',
          '<b>Blood altar</b>: sacrifice limbs {i_flesh_limb} (10 blood) or corpses; anyone nearby soaks up the drops.'),
         ('<b>Банки крові</b> {i_blood_jar} (+10). Випити її при крові понад 90 тіло не дасть, доки не з\'явиться залежність (5 банок).',
          '<b>Банки крови</b> {i_blood_jar} (+10). Выпить её при крови выше 90 тело не даст, пока не появится зависимость (5 банок).',
          '<b>Blood jars</b> {i_blood_jar} (+10). Above 90 blood your body refuses them until you are addicted (5 jars).'))
    b.warn(('Після п\'яти банок ви залежні: звичайна їжа більше не годує, потрібна кров. Коли запас крові в шлунку ≤ 10, тіло голодує.',
            'После пяти банок вы зависимы: обычная еда больше не кормит, нужна кровь. Когда запас крови в желудке ≤ 10, тело голодает.',
            'After five jars you are addicted: ordinary food stops feeding you and only blood does. At 10 or less your body starves.'))
    b.h(('Закляття', 'Заклинания', 'Spells'))
    b.table(HEAD, (
        spell('HemoricYank', 'Hemoric Yank', pth('Bloodletting', 0, 'starter'), '—', I, 5, ('Висмоктує кров із тих, хто кровоточить поруч, і тягне їх до вас.', 'Высасывает кровь из кровоточащих рядом и тянет их к вам.', 'Rips blood out of bleeding creatures nearby and pulls them in.')),
        spell('HemoricHealing', 'Hemoric Healing', pth('Transformation', 0, 'starter'), ('4 за пункт', '4 за пункт', '4 per point'), H, 0, ('Перемикач: лікує найслабші частини за кров. Треба ≥ 50.', 'Переключатель: лечит самые слабые части за кровь. Нужно ≥ 50.', 'Toggle: heals your weakest parts for blood. Needs 50.')),
        spell('HemoricStrength', 'Hemoric Strengthening', pth('Transformation', 4, 'study'), '—', H, 0, ('Перемикач: удари сильніші на 50% × силу крові. Треба ≥ 50.', 'Переключатель: удары сильнее на 50% × силу крови. Нужно ≥ 50.', 'Toggle: blows hit 50% × blood power harder. Needs 50.')),
        spell('HemoricSpikes', 'Pins and Needles', pth('Bloodletting', 5, 'study'), ('5+ за голку', '5+ за иглу', '5+ per needle'), H, 0, ('Тримайте — біля курсора виростають голки; відпустіть — залп у бік прицілу.', 'Держите — у курсора растут иглы; отпустите — залп в сторону прицела.', 'Hold to grow needles at the cursor; release to volley them.')),
        spell('HemoricInfusion', 'Infuse: Blood', pth('Bloodletting', 6, 'study'), blood(50), V, 5, ('Дає гуманоїду в руці 50 крові або проклинає предмет: його не зняти. Прокляття не притягує Seekers.', 'Даёт гуманоиду в руке 50 крови или проклинает предмет: его не снять. Проклятие не притягивает Seekers.', 'Gives a held humanoid 50 blood, or curses an item so it cannot be taken off. The curse does not attract Seekers.')),
        spell('HemoricGrowth', 'Hemoric Growth', pth('Transformation', 7, 'study'), blood(50), T, 0, ('Відрощує втрачену руку чи ногу з рожевої плоті. Треба ≥ 100.', 'Отращивает потерянную руку или ногу из розовой плоти. Нужно ≥ 100.', 'Regrows a missing arm or leg in pink flesh. Needs 100.')),
        spell('HemoricArmour', 'Hemoric Congealing', pth('Transformation', 8, 'study'), blood(100), T, 0, ('Кров застигає нагрудником (захист 1.5) на вільному тулубі.', 'Кровь застывает нагрудником (защита 1.5) на свободном туловище.', 'Blood hardens into a breastplate (defence 1.5) on a bare torso.')),
        spell('HemoricClotting', 'Hemoric Clotting', pth('Transformation', 0, 'study'), '—', P, 0, ('Зупиняє кровотечу й не дає їй початися від ран та ампутацій.', 'Останавливает кровотечение и не даёт ему начаться от ран и ампутаций.', 'Stops current bleeding and prevents new bleeding from wounds and amputations.')),
        ('<b>Blood Vision</b>', pth('Bloodletting', 0, 'study'), '—', P, '—', ('Показує краплі крові й підсвічує істот із кров\'ю.', 'Показывает капли крови и подсвечивает существ с кровью.', 'Reveals blood drops and highlights creatures with blood.')),
        spell('HemoricWings', 'Hemoric Adaption', pth('Transformation', 9, 'study'), blood(500), V, 10, ('Крила назавжди; на спину після цього нічого не одягнути.', 'Крылья навсегда; на спину после этого ничего не надеть.', 'Permanent wings; nothing can be worn on your back afterwards.')),
    ))
    b.h(('Посох крові та кажани', 'Посох крови и летучие мыши', 'Blood staff and bats'))
    b.p(('Blood Staff {i_blood_staff} без вибраного закляття стріляє <b>Hemoric Bolt</b> {c_blood_bolt}: тримайте, і над головою кожні 0.7 с росте ще одне коло (до 9); відпустіть — залп, по 1 × силу за стрілу. Залп коштує 5 крові.',
         'Blood Staff {i_blood_staff} без выбранного заклинания стреляет <b>Hemoric Bolt</b> {c_blood_bolt}: держите, и над головой каждые 0.7 с растёт ещё один круг (до 9); отпустите — залп, по 1 × силу за стрелу. Залп стоит 5 крови.',
         'A Blood Staff {i_blood_staff} with no spell selected fires <b>Hemoric Bolt</b> {c_blood_bolt}: hold and another circle grows overhead every 0.7 s (up to 9); release for a volley, 1 × power per bolt. A volley costs 5 blood.'))
    b.note(('Краплі крові тягнуться й до кажанів {c_bat}: ті їх випивають і лікуються.',
            'Капли крови тянутся и к летучим мышам {c_bat}: те выпивают их и лечатся.',
            'Blood drops are also drawn to bats {c_bat}, which drink them and heal.'))


@page('nature', ('Nature — природа', 'Nature — природа', 'Nature — nature'), ('Есенція, сік, дерев\'яне тіло', 'Эссенция, сок, деревянное тело', 'Essence, sap, a wooden body'))
def nature_page(b):
    b.figs(('altar_nature', ('Вівтар Nature', 'Алтарь Nature', 'Nature altar')), ('body_wood', ('Дерево', 'Дерево', 'Wood')), ('c_ent', 'Ent'), ('c_slime', 'Slime'))
    b.h(('Ємність', 'Ёмкость', 'Capacity'))
    b.p(('<code>50 + 100 × дерев\'яні кінцівки + 5 × сік</code>, максимум 1000. Зайве виливається есенцією.',
         '<code>50 + 100 × деревянные конечности + 5 × сок</code>, максимум 1000. Лишнее выливается эссенцией.',
         '<code>50 + 100 × wooden limbs + 5 × sap</code>, at most 1000. The excess spills out as essence.'))
    b.h(('Перші 10', 'Первые 10', 'The first 10'))
    b.ol(('Зробіть вівтар Nature (нотатка {i_tek_flora} Flora або {i_tek_wood} Wood).', 'Сделайте алтарь Nature (заметка {i_tek_flora} Flora или {i_tek_wood} Wood).', 'Make a Nature altar (with a Flora {i_tek_flora} or Wood {i_tek_wood} note).'),
         ('Посадіть рослини ланцюжком до вівтаря: кожна жива раз на якийсь час пускає есенцію, і вона тече по сусідах у вівтар.',
          'Посадите растения цепочкой к алтарю: каждое живое время от времени пускает эссенцию, и она течёт по соседям в алтарь.',
          'Grow a chain of plants to the altar: each living one releases essence now and then, and it flows along the chain into the altar.'),
         ('Покладіть на вівтар їжу, «Infuse with nature» (до 20), і з\'їжте. Або ляжте самі й попросіть напарника — тоді есенція йде просто у вас.',
          'Положите на алтарь еду, «Infuse with nature» (до 20), и съешьте. Или лягте сами и попросите напарника — тогда эссенция идёт прямо в вас.',
          'Lay food on the altar, "Infuse with nature" (up to 20), and eat it. Or lie down yourself and have a partner do it to you.'))
    b.warn(('Поглинання природи реагує з металом на вас: обладунок зношується, спорядження корозує або зникає, металева кінцівка шкодиться.',
            'Поглощение природы реагирует с металлом на вас: доспех изнашивается, снаряжение корродирует или пропадает, металлическая конечность повреждается.',
            'Absorbing nature reacts with metal on you: armour wears, equipment corrodes or vanishes, metal limbs take damage.'))
    b.h(('Сік', 'Сок', 'Sap'))
    b.p(('Сік (0–100) підіймає ємність і може замінити кров. Дають: {i_flower_bundle} квіти (+5), {i_dye_jar} барвник (+5), Ent, слайми, Summon: Druid. '
         'Без крові, з природою та дерев\'яною кінцівкою зелень зі шлунка сама стає соком.',
         'Сок (0–100) повышает ёмкость и может заменить кровь. Дают: {i_flower_bundle} цветы (+5), {i_dye_jar} краситель (+5), Ent, слаймы, Summon: Druid. '
         'Без крови, с природой и деревянной конечностью зелень из желудка сама становится соком.',
         'Sap (0–100) raises capacity and can replace blood. Sources: flowers {i_flower_bundle} (+5), dye {i_dye_jar} (+5), Ents, slimes, Summon: Druid. '
         'With no blood, some nature and a wooden limb, plant food in your stomach turns into sap by itself.'))
    b.warn(('Сік і кров отруюють одне одного: щосекунди −1 і −1, кожна п\'ята пара ранить тулуб.', 'Сок и кровь отравляют друг друга: каждую секунду −1 и −1, каждая пятая пара ранит туловище.',
            'Sap and blood poison each other: −1 of each every second, and every fifth pair hurts your torso.'))
    b.h(('Закляття', 'Заклинания', 'Spells'))
    b.table(HEAD, (
        spell('TranquilPull', 'Tranquil Pull', pth('Tranquil', 0, 'starter'), '—', I, 0, ('Перемикач: есенція в радіусі 160 px летить до вас.', 'Переключатель: эссенция в радиусе 160 px летит к вам.', 'Toggle: essence within 160 px flies to you.')),
        spell('BarkSkin', 'Bark Skin', pth('Tranquil', 1, 'sustained'), nature_(20), H, 0, ('Кора: запас 50 × сила, поглинає до 0.5 з удару; вогонь палить її вдвічі швидше.', 'Кора: запас 50 × сила, поглощает до 0.5 с удара; огонь жжёт её вдвое быстрее.', 'Bark with 50 × power durability, absorbing up to 0.5 per hit; fire burns it twice as fast.')),
        spell('TranquilGrowth', 'Tranquil Growth', pth('Tranquil', 2, 'study'), ('20 за с', '20 в с', '20 per s'), T, 1, ('Утримуйте: заростання навколо й +1 здоров\'я щосекунди дерев\'яним кінцівкам. За 10 соку вирощує з дерева втрачену частину, завжди лишаючи ≥ 1 соку.', 'Удерживайте: заросли вокруг и +1 здоровья в секунду деревянным конечностям. За 10 сока выращивает из дерева потерянную часть, всегда оставляя ≥ 1 сока.', 'Hold: overgrowth around you and +1 HP a second to wooden limbs. For 10 sap it regrows a lost part in wood, always leaving at least 1 sap.')),
        spell('InfuseNature', 'Infuse: Nature', pth('Summon', 3, 'study'), nature_(50), V, 5, ('Дає гуманоїду в руці зачарування Nature і 50 есенції; зачарована їжа віддає збережене, коли її з\'їдають. Метал корозує.', 'Даёт гуманоиду в руке зачарование Nature и 50 эссенции; заряженная еда отдаёт сохранённое, когда её съедают. Металл корродирует.', 'Gives a held humanoid the Nature enchantment and 50 essence; infused food releases what it stores when eaten. Metal corrodes.')),
        spell('SummonSlime', 'Summon: Slime', pth('Summon', 0, 'starter'), nature_(50), V, 1, ('Кущ стає слаймом; дотик дає людині сік.', 'Куст становится слаймом; касание даёт человеку сок.', 'Turns a bush into a slime; its touch gives humans sap.')),
        spell('SummonEnt', 'Summon: Ent', pth('Summon', 8, 'study'), nature_(100), V, 1, ('Колоди й палиці поруч стають Ентом.', 'Брёвна и палки рядом становятся Энтом.', 'Logs and sticks around you become an Ent.')),
        spell('TranquilHivemind', 'Summon Hivemind', pth('Summon', 10, 'sustained'), '—', I, 0, ('Залиште тіло й вселяйтеся в Ента, слайма чи людину з зачаруванням Nature; ПКМ чи повторне закляття з тіла-господаря повертає додому, навіть під оглушенням.', 'Оставьте тело и вселяйтесь в Энта, слайма или человека с зачарованием Nature; ПКМ или повторное заклинание из тела-хозяина возвращает домой, даже под оглушением.', 'Leave your body and inhabit an Ent, slime or nature-enchanted human; right click, or casting again from the host, returns you even while stunned.')),
        ('<b>Nature Vision</b>', pth('Tranquil', 0, 'study'), '—', P, '—', ('Показує есенцію природи й запаси над вівтарями Nature.', 'Показывает эссенцию природы и запасы над алтарями Nature.', 'Reveals nature essence and the reserves above Nature altars.')),
    ))
    b.p(('Лише істота природи (@beings) має <b>Summon: Druid</b> {=SummonDruid}: за 500 природи найближчий гравець біля курсора отримує +20 соку й +100 природи, втрачаючи 100 крові.',
         'Только существо природы (@beings) имеет <b>Summon: Druid</b> {=SummonDruid}: за 500 природы ближайший к курсору игрок получает +20 сока и +100 природы, теряя 100 крови.',
         'Only the nature being (@beings) has <b>Summon: Druid</b> {=SummonDruid}: for 500 nature the player nearest the cursor gains 20 sap and 100 nature and loses 100 blood.'))


@page('heat', ('Heat — вогонь і тепло', 'Heat — огонь и тепло', 'Heat — fire and warmth'), ('Випалене око, піроманія, сонце', 'Выжженный глаз, пиромания, солнце', 'A seared eye, pyromania, the sun'))
def heat_page(b):
    b.figs(('b_stickfire', ('Багаття', 'Костёр', 'Campfire')), ('i_lantern', ('Ліхтар', 'Фонарь', 'Lantern')), ('b_hearth', ('Топка', 'Топка', 'Hearth')))
    b.h(('Як почати', 'Как начать', 'Getting in'))
    b.ol(('Випаліть око: кожен опік голови має 1% шансу.', 'Выжгите глаз: каждый ожог головы даёт 1% шанса.', 'Sear an eye: each burn to the head has a 1% chance.'),
         ('Стійте біля вогню (64 px): щосекунди 1% відкрити школу: ви отримуєте стартові Searing Intake і Searing Vent.', 'Стойте у огня (64 px): каждую секунду 1% открыть школу: вы получаете стартовые Searing Intake и Searing Vent.', 'Stand near a fire (64 px): 1% a second to open the school and get the starters Searing Intake and Searing Vent.'),
         ('Тягніть тепло з багать і ліхтарів перед собою й піднімайте температуру.', 'Тяните тепло из костров и фонарей перед собой и поднимайте температуру.', 'Draw heat from fires and lanterns in front of you and raise your temperature.'))
    b.warn(('Понад 100 градусів довше 10 с — тепло рветься назовні й палить вас. Searing Vent випускає його безпечно.',
            'Выше 100 градусов дольше 10 с — тепло рвётся наружу и жжёт вас. Searing Vent выпускает его безопасно.',
            'Stay above 100 degrees for over 10 s and the heat bursts out and burns you. Searing Vent releases it safely.'))
    b.note(('Хто знає пасивне Fire Immunity, не горить, доки тепло не тече назовні. Випалені очі тримають вам тепліше (+10 за око).',
            'Кто знает пассивное Fire Immunity, не горит, пока тепло не течёт наружу. Выжженные глаза держат вам теплее (+10 за глаз).',
            'The passive Fire Immunity makes you fireproof unless heat is leaking. Seared eyes keep you warmer (+10 per eye).'))
    b.table(HEAD, (
        spell('SearingIntake', 'Searing Intake', pth('OuterFire', 0, 'starter'), '—', H, 0.3, ('Тримайте: тепло з джерел у дузі 120° перед вами.', 'Держите: тепло из источников в дуге 120° перед вами.', 'Hold to draw heat from sources in a 120° arc ahead.')),
        spell('SearingWave', 'Searing Wave', pth('OuterFire', 0, 'study'), heat_(3), H, 0, ('Струмінь вогню з руки.', 'Струя огня из руки.', 'A spray of fire from your hand.')),
        spell('SearingVent', 'Searing Vent', pth('InnerFire', 0, 'starter'), '—', I, 0.2, ('Перемикач: плавно скидати зайве тепло без шкоди.', 'Переключатель: плавно сбрасывать лишнее тепло без вреда.', 'Toggle: bleed off excess heat harmlessly.')),
        spell('SearingInfusion', 'Infuse: Heat', pth('OuterFire', 1, 'study'), heat_(30), V, 5, ('Тепло в предмет на 5 с: плавить метал, підпалює; можна забрати назад.', 'Тепло в предмет на 5 с: плавит металл, поджигает; можно забрать обратно.', 'Puts heat into an item for 5 s: melts metal, ignites, can be drawn back.')),
        spell('SearingNova', 'Searing Nova', pth('OuterFire', 2, 'study'), ('до 300', 'до 300', 'up to 300'), H, 0, ('Вибух вогню навколо вас.', 'Взрыв огня вокруг вас.', 'A blast of fire around you.')),
        spell('SearingBolt', 'Searing Bolt', pth('OuterFire', 3, 'study'), heat_(30), H, 0, ('Відпустіть після 1-го кола (1 с). Кожне наступне (2.5, 4.5, 7, 10 с) робить кулю більшою (до ×5) і повільнішою. Летить крізь цілі й палить усе поруч. Утримання після 2-го кола часом обпікає вас.', 'Отпустите после 1-го круга (1 с). Каждый следующий (2.5, 4.5, 7, 10 с) делает шар больше (до ×5) и медленнее. Летит сквозь цели и жжёт всё рядом. Удержание после 2-го круга порой обжигает вас.', 'Release after the first circle (1 s). Each further one (2.5, 4.5, 7, 10 s) makes a bigger (up to ×5), slower ball. It passes through targets, burning everything near. Holding past the second circle can burn you.')),
        spell('BlazingTrail', 'Blazing Trail', pth('OuterFire', 4, 'study'), ('6 за с', '6 в с', '6 per s'), I, 0.2, ('Перемикач: вогняний слід. З двома випаленими очима вдвічі дешевше.', 'Переключатель: огненный след. С двумя выжженными глазами вдвое дешевле.', 'Toggle: a trail of fire. Half price with two seared eyes.')),
        spell('SearingDischarge', 'Searing Discharge', pth('OuterFire', 5, 'study'), '—', H, 0, ('Усі вогні поруч вибухають.', 'Все огни рядом взрываются.', 'Every fire nearby explodes.')),
        spell('FormPyro', 'Form: Pyromaniac', pth('InnerFire', 9, 'study'), heat_(150), V, 0.2, ('Тіло горить назавжди й гріється; це вас уб\'є.', 'Тело горит навсегда и греется; это вас убьёт.', 'Your body burns for good and heats up; it will kill you.')),
        spell('SummonSun', 'Summon: Sun', pth('OuterFire', 10, 'study'), heat_(300), H, 120, ('Повний заряд (6 с): з неба падає зірка радіусом 100 × сила, що випалює все й руйнує блоки.', 'Полный заряд (6 с): с неба падает звезда радиусом 100 × сила, выжигающая всё и рушащая блоки.', 'Full charge (6 s): a star of radius 100 × power falls, burning everything and breaking blocks.')),
        spell('FireImmunity', 'Fire Immunity', pth('InnerFire', 0, 'study'), '—', P, 0, ('Захищає від вогню, якщо тепло не витікає з вас і ви не під Form: Pyromaniac.', 'Защищает от огня, если тепло не утекает из вас и вы не под Form: Pyromaniac.', 'Protects you from fire unless you are leaking heat or using Form: Pyromaniac.')),
        spell('HeatRetention', 'Heat Retention', pth('InnerFire', 0, 'study'), '—', P, 0, ('Тіло не остигає само до звичної температури; Vent і перегрів усе одно забирають тепло.', 'Тело не остывает само до обычной температуры; Vent и перегрев всё равно забирают тепло.', 'Stops passive cooling toward your normal temperature; venting and overheating still drain heat.')),
        ('<b>Heat Vision</b>', pth('InnerFire', 0, 'study'), '—', P, '—', ('Показує джерела тепла без випаленого ока.', 'Показывает источники тепла без выжженного глаза.', 'Reveals heat sources without a seared eye.')),
    ))
    b.h(('Тепло тіла й погода', 'Тепло тела и погода', 'Body heat and weather'))
    b.p(('Тіло саме тягнеться до своєї «норми»: 30 + одяг, випалені очі, шрами від опіків, погода й оберіг Heat. Чим далі від норми, тим швидше змінюється температура.',
         'Тело само тянется к своей «норме»: 30 + одежда, выжженные глаза, следы ожогов, погода и оберег Heat. Чем дальше от нормы, тем быстрее меняется температура.',
         'A body drifts towards its own norm: 30 plus clothing, seared eyes, burn damage, weather and a Heat ward. The further off, the faster it moves.'))
    b.warn(('У спеку (@nights) вдень +50 і ще +20 під сонцем: у сорочці це 110, і тіло горить. Сидіть під дахом або вдягніть капелюх: Western Hat {i_western_hat} знімає 20 на сонці, Eastern Hat {i_eastern_hat} — 10.',
            'В жару (@nights) днём +50 и ещё +20 на солнце: в рубашке это 110, и тело горит. Сидите под крышей или наденьте шляпу: Western Hat {i_western_hat} снимает 20 на солнце, Eastern Hat {i_eastern_hat} — 10.',
            'In a heat wave (@nights) days add +50 and another +20 in the sun: with a shirt that is 110 and you burn. Stay under a roof or wear a hat: the Western Hat {i_western_hat} takes 20 off in the sun, the Eastern Hat {i_eastern_hat} 10.'))


@page('light', ('Light — світло', 'Light — свет', 'Light — light'), ('Зцілення, маяки, золота істота', 'Исцеление, маяки, золотое существо', 'Healing, beacons, the golden being'))
def light_page(b):
    b.figs(('altar_light', ('Вівтар Light', 'Алтарь Light', 'Light altar')), ('i_gold_bar', ('Золото', 'Золото', 'Gold')), ('c_golden_being', ('Золота істота', 'Золотое существо', 'Golden being')))
    b.h(('Як накопичити', 'Как накопить', 'Filling the store'))
    b.ol(('Зробіть вівтар Light: золотий злиток {i_gold_bar} або нотатка {i_tek_gold} Gold. Над ним з\'явиться куля.',
          'Сделайте алтарь Light: золотой слиток {i_gold_bar} или заметка {i_tek_gold} Gold. Над ним появится шар.',
          'Make a Light altar with a gold bar {i_gold_bar} or a Gold note {i_tek_gold}. An orb appears above it.'),
         ('Удень під відкритим небом куля набирає 2 світла за секунду без золота й до 10, коли наповнена золотом.',
          'Днём под открытым небом шар набирает 2 света в секунду без золота и до 10, когда наполнен золотом.',
          'By day under open sky the orb gains 2 light a second with no gold, up to 10 when full of gold.'),
         ('Стійте поруч (48 px): отримуєте 1 за секунду (з золотом до 5). Понад 50 — з\'являється здатність до світла.',
          'Стойте рядом (48 px): получаете 1 в секунду (с золотом до 5). Больше 50 — появляется способность к свету.',
          'Stand close (48 px) to take 1 a second (up to 5 with gold). Above 50 you gain the light ability.'))
    b.note(('Доки не набрали 100, світло вивітрюється по 1 за 5 с. Світло саме витрачається, щоб вичищати з тіла темряву, зайву кров і ектоплазму.',
            'Пока не набрали 100, свет выветривается по 1 за 5 с. Свет сам тратится, вычищая из тела тьму, лишнюю кровь и эктоплазму.',
            'Below your first 100 the light seeps away, 1 every 5 s. Light also spends itself cleansing darkness, excess blood and ectoplasm from you.'))
    b.table(HEAD, (
        spell('lo_icon', 'Bright Beacon', pth('Illusion', 0, 'starter'), light_(50), I, 60, ('Світна кулька, що освітлює округу.', 'Светящийся шарик, освещающий округу.', 'A small orb that lights the area.')),
        spell('LightBeam', 'Light Beam', pth('Healing', 0, 'starter'), light_(1), H, 0.3, ('Промінь уздовж прицілу: лікує; у кулю вівтаря — заряджає її.', 'Луч вдоль прицела: лечит; в шар алтаря — заряжает его.', 'A restoring beam; aimed at the altar orb it charges it.')),
        spell('LightHeal', 'Bright Restoration', pth('Healing', 0, 'study'), light_(50), H, 0, ('Зцілення 4 × сила; шкодить тим, у кого багато крові чи темряви.', 'Исцеление 4 × сила; вредит тем, у кого много крови или тьмы.', 'Restores 4 × power; harms those full of blood or darkness.')),
        spell('LightInfuse', 'Infuse: Light', pth('Healing', 1, 'study'), light_(50), V, 5, ('Благословляє ціль у руці: гуманоїд отримує 50 світла, удари благословенного лікують пошкоджені кінцівки гуманоїдів, золото левітує.', 'Благословляет цель в руке: гуманоид получает 50 света, удары благословлённого лечат повреждённые конечности гуманоидов, золото левитирует.', 'Blesses a held target: a humanoid gains 50 light, blessed hits heal damaged limbs on humanoids, gold floats.')),
        spell('LightRecall', 'Heavensward', pth('Teleport', 0, 'starter'), light_(100), I, 1, ('Переліт до найближчого вівтаря Light (золота істота — до кулі).', 'Перелёт к ближайшему алтарю Light (золотое существо — к шару).', 'Recall to the nearest Light altar (the golden being: to its orb).')),
        spell('LightWisp', 'Summon: Seeker', pth('Illusion', 2, 'study'), light_(100), I, 60, ('Вогник світла летить на найближче зло.', 'Огонёк света летит на ближайшее зло.', 'A light wisp that hunts the nearest evil.')),
        spell('LightInvis', 'Plain Sight', pth('Illusion', 3, 'study'), ('5 за с', '5 в с', '5 per s'), T, 10, ('Невидимість, доки є світло.', 'Невидимость, пока есть свет.', 'Invisibility for as long as the light lasts.')),
        spell('LightRedeem', 'Dim Redemption', pth('Healing', 3, 'study'), light_(100), H, 60, ('Ореол шукає привида або примарне тіло й відпускає дух; гравець без життів отримує одне.', 'Ореол ищет призрака или призрачное тело и отпускает дух; игрок без жизней получает одну.', 'A halo seeks a ghost or a spectral body and releases the spirit; a player with no lives gets one.')),
        spell('LightBarrier', 'Barrier', pth('Teleport', 3, 'sustained'), light_(50), H, 0, ('Утримуйте канал: бар\'єр тримається до 10 с після відпускання при повному заряді й базовій силі (сила й заряд множать тривалість). Перший удар дає 2 с невразливості. 50 світла беруть на початку каналу.', 'Удерживайте канал: барьер держится до 10 с после отпускания при полном заряде и базовой силе (сила и заряд умножают длительность). Первый удар даёт 2 с неуязвимости. 50 света берут в начале канала.', 'Channel a barrier that lingers up to 10 s after release at full charge and base power (power and charge scale it). The first hit gives 2 s of immunity. 50 light is paid when the channel begins.')),
        ('<b>Light Vision</b>', pth('Illusion', 0, 'study'), '—', P, '—', ('Підсвічує тих, хто несе світло, і предмети зі світлом.', 'Подсвечивает тех, кто несёт свет, и предметы со светом.', 'Highlights those carrying light and objects enchanted with light.')),
    ))
    b.p(('<b>Summon: Golden Fish</b> {=LightFishy} (шлях Illusion, база 3 XP, 100 світла за раз) вивчає будь-який користувач світла. Дотик цієї рибки перетворює всю плоть людини на золото.',
         '<b>Summon: Golden Fish</b> {=LightFishy} (путь Illusion, база 3 XP, 100 света за раз) изучает любой пользователь света. Касание этой рыбки превращает всю плоть человека в золото.',
         'Any light user can learn <b>Summon: Golden Fish</b> {=LightFishy} (Illusion path, base 3 XP, 100 light a cast). Its touch turns all of a human\'s flesh to gold.'))
    b.h(('Промінь проти нічних створінь', 'Луч против ночных созданий', 'The beam against night creatures'))
    b.p(('Light Beam {=LightBeam} шкодить кажанам {c_bat}, темному стовпу {c_dark_pillar} і злим привидам {c_evil_ghost} — привидів інакше не вбити. Промінь також потроху палить тіньові кінцівки людей, а тіньову голову після двох хвилин без світла оглушує на 7 с. Так само діє промінь золотої істоти.',
         'Light Beam {=LightBeam} ранит летучих мышей {c_bat}, тёмный столб {c_dark_pillar} и злых призраков {c_evil_ghost} — призраков иначе не убить. Луч также понемногу жжёт теневые конечности людей, а теневую голову после двух минут без света оглушает на 7 с. Так же действует луч золотого существа.',
         'Light Beam {=LightBeam} hurts bats {c_bat}, the dark pillar {c_dark_pillar} and evil ghosts {c_evil_ghost}, which nothing else can kill. It also slowly burns shadow limbs and stuns a shadow head for 7 s if it has not seen such light for two minutes. The golden being\'s beam does the same.'))
    b.p(('Gold Staff {i_gold_staff} кастує промінь без вивчення, а вдень під небом (чи без задньої стіни) — безкоштовно.',
         'Gold Staff {i_gold_staff} колдует луч без изучения, а днём под небом (или без задней стены) — бесплатно.',
         'A Gold Staff {i_gold_staff} casts the beam without learning it, and for free by day under open sky (or with no back wall).'))


@page('dark', ('Dark — темрява', 'Dark — тьма', 'Dark — darkness'), ('Жертви, тіні, істота темряви', 'Жертвы, тени, существо тьмы', 'Sacrifice, shadows, the dark being'))
def dark_page(b):
    b.figs(('altar_dark', ('Вівтар Dark', 'Алтарь Dark', 'Dark altar')), ('body_shadow', ('Тінь', 'Тень', 'Shadow')), ('i_dark_pearl', ('Перлина', 'Жемчужина', 'Pearl')), ('c_dark_being', ('Істота темряви', 'Существо тьмы', 'Dark being')))
    b.h(('Як накопичити', 'Как накопить', 'Filling the store'))
    b.ul(('Вівтар Dark ({i_dark_pearl} перлина чи нотатка {i_tek_dark}): принесіть у жертву людину. Ви отримуєте її життя й ектоплазму, а з живої — ще раз життя та її темряву.',
          'Алтарь Dark ({i_dark_pearl} жемчужина или заметка {i_tek_dark}): принесите в жертву человека. Вы получаете его жизнь и эктоплазму, а из живого — ещё раз жизнь и его тьму.',
          'Dark altar (a pearl {i_dark_pearl} or note {i_tek_dark}): sacrifice a humanoid. You get its life and ectoplasm, plus, if it was alive, its life again and its darkness.'),
         ('Темні (заражені) предмети в інвентарі й спорядження з зачаруванням Dark додають щосекунди.', 'Тёмные (заражённые) предметы в инвентаре и снаряжение с зачарованием Dark добавляют каждую секунду.',
          'Tainted items in your pack and Dark-infused equipment add darkness every second.'),
         ('Темний оберіг (@ward) піднімає темряву всім поруч до 50.', 'Тёмный оберег (@ward) поднимает тьму всем рядом до 50.', 'A dark ward (@ward) raises everyone nearby up to 50.'),
         ('Тіньові кінцівки самі виробляють темряву.', 'Теневые конечности сами вырабатывают тьму.', 'Shadow limbs produce darkness on their own.'))
    b.warn(('Коли темрява падає до 0, тіньові кінцівки зникають, а з тіньовим тулубом ви гинете.',
            'Когда тьма падает до 0, теневые конечности исчезают, а с теневым туловищем вы погибаете.',
            'When darkness drops to 0 your shadow limbs vanish, and with a shadow torso you die.'))
    b.warn(('Поки у вас є життя, темрява тане: щосекунди −5 темряви, −1 життя, +1 ектоплазми. Накопичуйте швидко.',
            'Пока у вас есть жизнь, тьма тает: каждую секунду −5 тьмы, −1 жизни, +1 эктоплазмы. Копите быстро.',
            'While you have life, darkness drains away: −5 darkness, −1 life, +1 ectoplasm every second. Gather fast.'))
    b.note(('1000 темряви в живої людини перетворюють її на істоту темряви (@beings), якщо такої чи темного осердя ще немає у світі.',
            '1000 тьмы у живого человека превращают его в существо тьмы (@beings), если такого или тёмного ядра ещё нет в мире.',
            '1000 darkness turns a living human into the dark being (@beings), if neither one nor a dark core exists yet.'))
    b.table(HEAD, (
        spell('DarkPearlIcon', 'Shadow Pearl', pth('Pact', 0, 'starter'), dark_(100), V, 10, ('Створює перлину темряви; з\'їдена, вона дає 80–90 темряви.', 'Создаёт жемчужину тьмы; съеденная, она даёт 80–90 тьмы.', 'Forms a pearl of darkness; eaten, it gives 80 to 90 darkness.')),
        spell('DarkRecall', 'Nothing to Fear', pth('Murder', 4, 'study'), dark_(20), I, 10, ('Телепорт у випадкове темне сухе місце.', 'Телепорт в случайное тёмное сухое место.', 'Teleports you to a random dark, dry spot.')),
        spell('DarkInfuse', 'Infuse: Darkness', pth('Pact', 6, 'study'), dark_(50), V, 5, ('Дає гуманоїду в руці 50 темряви, і ви стаєте його господарем. Лише заражені предмети поширюють темряву на живих поруч.', 'Даёт гуманоиду в руке 50 тьмы, и вы становитесь его хозяином. Только заражённые предметы распространяют тьму на живых рядом.', 'Gives a held humanoid 50 darkness and makes you its master. Only infused items spread darkness to living beings nearby.')),
        spell('DarkRegrowth', 'Dark Growth', pth('Pact', 6, 'study'), dark_(100), T, 0, ('Тіньова копія втраченої руки чи ноги.', 'Теневая копия потерянной руки или ноги.', 'A shadow copy of a missing arm or leg.')),
        spell('DarkBlade', 'Shadow Blade', pth('Murder', 0, 'starter'), dark_(200), V, 60, ('Створює темний меч.', 'Создаёт тёмный меч.', 'Forms a dark sword.')),
        spell('DarkFade', 'Punching Shadows', pth('Murder', 9, 'study'), dark_(50), H, 0, ('5 с × сила: політ і проходження крізь стіни.', '5 с × сила: полёт и проход сквозь стены.', '5 s × power of flight through walls.')),
        ('<b>Dark Vision</b>', pth('Pact', 0, 'study'), '—', P, '—', ('Показує наслідки темряви й очищення світлом у вашому тілі.', 'Показывает последствия тьмы и очищения светом в вашем теле.', 'Reveals the effects of darkness and of cleansing light in your body.')),
    ))

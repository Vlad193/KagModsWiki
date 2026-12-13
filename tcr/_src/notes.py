"""Short item notes. One line per blob: name | ua | ru | en."""

N = {}
RAW = r"""
mat_banditammo|Набої бандитської зброї|Патроны бандитского оружия|Ammo for bandit guns
mat_pistolammo|Набої пістолетів і ПП|Патроны пистолетов и ПП|Pistol and SMG ammo
mat_rifleammo|Гвинтівкові набої|Винтовочные патроны|Rifle ammo
mat_shotgunammo|Набої дробовиків|Патроны дробовиков|Shotgun shells
mat_sniperammo|Потужні набої снайперок|Мощные патроны снайперок|Heavy sniper rounds
mat_gatlingammo|Стрічки кулеметів і турелей|Ленты пулемётов и турелей|Belts for machine guns and turrets
mat_grenade|Гранати для гранатометів і RPG|Гранаты для гранатомётов и RPG|Grenades for launchers and RPG
mat_smallrocket|Ракета базуки та пускових установок|Ракета базуки и пусковых установок|Rocket for bazooka and launchers
mat_sawrocket|Ракета-бензопила для RPC|Ракета-бензопила для RPC|Chainsaw rocket for the RPC
mat_tankshell|Снаряд танків і артилерії|Снаряд танков и артиллерии|Shell for tanks and artillery
mat_howitzershell|Снаряд гаубиці|Снаряд гаубицы|Howitzer shell
mat_sammissile|Зенітна ракета для SAM|Зенитная ракета для SAM|Anti-air missile for SAM
mat_arrows|Стріли арбалета та лука|Стрелы арбалета и лука|Arrows
mat_firearrows|Запальні стріли|Зажигательные стрелы|Fire arrows
mat_waterarrows|Водяні стріли: гасять вогонь|Водяные стрелы: гасят огонь|Water arrows: put out fire
mat_bombarrows|Стріла з бомбою|Стрела с бомбой|Bomb arrow
mat_bombs|Звичайна бомба|Обычная бомба|Regular bomb
mat_lancerod|Стрижні для Charge Lance|Стержни для Charge Lance|Rods for the Charge Lance
mat_fraggrenade|Осколкова граната проти піхоти|Осколочная граната против пехоты|Anti-infantry hand grenade
mat_smokegrenade|Димова завіса|Дымовая завеса|Smoke screen
mat_flashgrenade|Тимчасово засліплює|Временно ослепляет|Temporarily blinds
mat_dynamite|Вибухівка для копання: дає ресурси|Взрывчатка для копания: даёт ресурсы|Mining explosive that yields resources
mat_molotov|Коктейль Молотова|Коктейль Молотова|Molotov cocktail
mat_smallbomb|Мала бомба, вибухає від удару|Малая бомба, взрывается от удара|Small impact bomb
mat_incendiarybomb|Запалювальна бомба|Зажигательная бомба|Incendiary bomb
mat_bunkerbuster|Пробиває укріплення|Пробивает укрепления|Breaks fortifications
mat_stunbomb|Ударна хвиля з відкиданням|Ударная волна с отбрасыванием|Shockwave with knockback
mat_clusterbomb|Касетна: розсипається на малі|Кассетная: распадается на малые|Splits into bomblets
mat_dirtybomb|Розсіює мітриловий пил|Рассеивает мифриловую пыль|Scatters toxic mithril dust
mat_bigbomb|Дуже велика бомба|Очень большая бомба|A very large bomb
mat_mininuke|Мініядерна боєголовка|Мини-ядерная боеголовка|Mini-nuke warhead
mat_explonuke|Боєголовка K.E.K. для тієї ж установки|Боеголовка K.E.K. для той же установки|K.E.K. warhead for the same launcher
mat_bd|Бомба культу Cocok|Бомба культа Cocok|A Cocok cult bomb
mat_mithrilbomb|Мітрилова боєголовка|Мифриловая боеголовка|Mithril warhead
mat_bigmithrilbomb|Найпотужніша боєголовка|Самая мощная боеголовка|The most powerful warhead
mine|Наземна міна|Наземная мина|Land mine
fragmine|Осколкова міна|Осколочная мина|Fragmentation mine
faultymine|Дешева саморобна міна|Дешёвая самодельная мина|Cheap home-made mine
claymore|Липкий заряд із дистанційним підривом|Липкий заряд с дистанционным подрывом|Sticky remote charge
claymoreremote|Пульт для зарядів Gregor|Пульт для зарядов Gregor|Detonator for Gregors
suicidevest|Жилет смертника: підрив на лівий Shift|Жилет смертника: подрыв на левый Shift|Explodes on Left Shift
keg|Бочка з порохом, можна вдягнути|Бочка с порохом, можно надеть|Explosive keg, can be worn
nuke|Ядерна боєголовка на візку|Ядерная боеголовка на тележке|A nuke on a cart
rocket|Велика ракета|Большая ракета|A big rocket
guidedrocket|Керована ракета проти бомберів|Управляемая ракета против бомберов|Guided missile against bombers
firework|Феєрверк|Фейерверк|Firework
patreonfirework|Пишніший феєрверк|Более пышный фейерверк|Fancier firework
revolver|Компактний пістолет|Компактный пистолет|Compact handgun
smg|Простий пістолет-кулемет|Простой пистолет-пулемёт|Basic SMG
ppsh|Швидкий ПП|Быстрый ПП|Fast SMG
rifle|Гвинтівка з ковзним затвором|Винтовка с продольным затвором|Bolt action rifle
leverrifle|Швидша важільна гвинтівка|Более быстрая рычажная винтовка|Faster lever rifle
bnak|Автомат Калашникова|Автомат Калашникова|Kalashnikov rifle
rp46|Важкий кулемет із низьким темпом|Тяжёлый пулемёт с низким темпом|Slow heavy machine gun
tkb521|Кулемет із великим магазином|Пулемёт с большим магазином|Machine gun, big magazine
dp27|Дешевий кулемет|Дешёвый пулемёт|Cheap machine gun
mosin|Снайперська гвинтівка|Снайперская винтовка|Sniper rifle
svd|Напівавтоматична снайперка|Полуавтоматическая снайперка|Semi-auto marksman rifle
nitro700|Потужний двоствольний дробовик|Мощный двуствольный дробовик|Powerful big-game gun
boomstick|Двостволка|Двустволка|Double barrel
shotgun|Помповий дробовик ближнього бою|Помповый дробовик ближнего боя|Close-range pump shotgun
gaussrifle|Гаус-гвинтівка, стріляє зливками сталі|Гаусс-винтовка, стреляет слитками стали|Fires steel ingots
bazooka|Ракетна труба; не стійте ззаду|Ракетная труба; не стойте сзади|Rocket tube; mind the backblast
grenadelauncher|Однозарядний гранатомет|Однозарядный гранатомёт|Single-shot grenade launcher
mininukelauncher|Пускова установка ядерних боєголовок|Пусковая установка ядерных боеголовок|Nuke launcher
flamethrower|Вогнемет на нафті|Огнемёт на нефти|Oil flamethrower
blazethrower|Модифікація Scorcher на паливі|Модификация Scorcher на топливе|Scorcher upgrade that burns fuel
acidthrower|Кислотомет|Кислотомёт|Acid sprayer
truerevolver|Револьвер під потужний набій|Револьвер под мощный патрон|Heavy-calibre revolver
crossbow|Арбалет зі стрілами різних типів|Арбалет с разными стрелами|Crossbow with several arrow types
dartgun|Дротикомет: вколює препарати здалеку|Дротикомёт: колет препараты издалека|Injects drugs from range
puntgun|Величезна рушниця|Огромное ружьё|Huge punt gun
rendezook|Іграшкова копія базуки|Игрушечная копия базуки|Toy bazooka
banditpistol|Саморобний пістолет|Самодельный пистолет|Home-made pistol
banditrifle|Дві труби, що стріляють|Две трубы, которые стреляют|Two pipes that shoot
banditboltrifle|Бандитська гвинтівка|Бандитская винтовка|Bandit rifle
pdw|ПП UPF|ПП UPF|UPF PDW
carbine|Карабін UPF|Карабин UPF|UPF carbine
assaultrifle|Штурмова гвинтівка UPF|Штурмовая винтовка UPF|UPF assault rifle
silencedrifle|Безшумна гвинтівка|Бесшумная винтовка|Suppressed rifle
autoshotgun|Автоматичний дробовик|Автоматический дробовик|Automatic shotgun
sniper|Снайперська гвинтівка UPF|Снайперская винтовка UPF|UPF sniper rifle
fuger|Кишеньковий пістолет|Карманный пистолет|Pocket pistol
beagle|Важкий пістолет|Тяжёлый пистолет|Heavy pistol
cock|Покращений Fuger|Улучшенный Fuger|Buffed Fuger
cockl|Cock 19 з прицілом|Cock 19 с прицелом|Cock 19 with a sight
c96|Маузер під гвинтівковий набій|Маузер под винтовочный патрон|Mauser using rifle ammo
m712|Автоматичний C96|Автоматический C96|Full-auto C96
tar|Сильна штурмова гвинтівка|Сильная штурмовая винтовка|Strong rifle
tarl|TAR-21 з прицілом|TAR-21 с прицелом|TAR-21 with a sight
xm|Автомат XM8|Автомат XM8|XM8 rifle
xmas|Важкий кулемет на базі XM8|Тяжёлый пулемёт на базе XM8|Heavy XM8 machine gun
silencedak|Безшумний АКМ|Бесшумный АКМ|Suppressed AKM
bamr|Двозарядна крупнокаліберна гвинтівка|Двухзарядная крупнокалиберная винтовка|Two-shot anti-materiel rifle
ruhm|Снайперський кулемет на інфернальному камені|Снайперский пулемёт на инфернальном камне|Sniper machine gun built on an Infernal Stone
ivanak47|АК культу Івана|АК культа Ивана|Ivan's AK
infernocannon|Гармата запальних снарядів|Пушка зажигательных снарядов|Incendiary energy cannon
blaster|Бластер|Бластер|Energy blaster
laserrifle|Лазерний автомат|Лазерный автомат|Laser rifle
lasershotgun|Лазерний дробовик|Лазерный дробовик|Laser shotgun
lasersniper|Лазерна снайперка|Лазерная снайперка|Laser sniper
chargerifle|Енергогвинтівка, б'є чергами|Энергокарабин, бьёт очередями|Burst energy rifle
chargelance|Надпотужна ручна гармата|Сверхмощная ручная пушка|Extremely powerful handheld cannon
chargepistol|Енергопістолет|Энергопистолет|Energy pistol
chargeblaster|Енергомініган|Энергоминиган|Energy minigun
forceray|Гармата частинок на мітрилі|Пушка частиц на мифриле|Mithril particle cannon
gasthrower|Розпилювач газів|Распылитель газов|Gas spreader
repairray|Ремонтує кам'яні блоки|Чинит каменные блоки|Repairs stone blocks
molothrower|Метальник коктейлів Молотова|Метатель коктейлей Молотова|Molotov launcher
mlg|Перероблена на MLG снайперка|Снайперка, переделанная в MLG|Sniper turned into the MLG
smgr|Старий Bobby Gun|Старый Bobby Gun|Old Bobby Gun
boomstickr|Стара двостволка|Старая двустволка|Old boomstick
leverrifler|Стара важільна гвинтівка|Старая рычажная винтовка|Old lever rifle
rpgr|Старий чотириствольний RPG|Старый четырёхствольный RPG|Old four-barrel RPG
minigunr|Старий MEGAgun|Старый MEGAgun|Old MEGAgun
raygun|Опромінювач на мітрилі|Облучатель на мифриле|Mithril irradiator gun
rpc|Пускова установка ракет-бензопил|Пусковая установка ракет-бензопил|Chainsaw rocket launcher
macrogun|Кулемет-іграшка на стрічках|Пулемёт-игрушка на лентах|Belt-fed toy gun
zatniktel|Прибулецька зброя-змія|Инопланетное оружие-змея|Alien snake gun
militaryhelmet|Легкий шолом від куль (голова)|Лёгкий шлем от пуль (голова)|Light bullet helmet (head)
carbonhelmet|Важкий шолом: добрий від малих калібрів і вибухів, гірший від великих|Тяжёлый шлем: хорош от малых калибров и взрывов, хуже от крупных|Heavy: good vs low calibre and blasts, worse vs high
stahlhelm|Шолом, що не потребує ремонту|Шлем, не требующий ремонта|Helmet that never needs repair
bulletproofvest|Бронежилет (тулуб)|Бронежилет (торс)|Ballistic vest (torso)
carbonvest|Важкий жилет проти малих калібрів і вибухів|Тяжёлый жилет против малых калибров и взрывов|Heavy vest vs low calibre and blasts
combatboots|Легкі берці: трохи захисту та швидкості|Лёгкие берцы: немного защиты и скорости|Light boots: some armour and mobility
carbonboots|Міцні берці|Прочные берцы|Sturdy boots
repair_head_steel|Ремонт шолома|Ремонт шлема|Repair helmet
repair_head_carbon|Ремонт карбонового шолома|Ремонт карбонового шлема|Repair carbon helmet
repair_body_steel|Ремонт жилета|Ремонт жилета|Repair vest
repair_body_carbon|Ремонт карбонового жилета|Ремонт карбонового жилета|Repair carbon vest
repair_boots_steel|Ремонт берців|Ремонт берцев|Repair boots
repair_boots_carbon|Ремонт карбонових берців|Ремонт карбоновых берцев|Repair carbon boots
backpack|Додатковий інвентар (тулуб)|Дополнительный инвентарь (торс)|Extra inventory (torso)
parachutepack|Парашут: E під час падіння|Парашют: E во время падения|Parachute: press E while falling
jetpack|Ракетний ранець: стрибок на Shift|Ракетный ранец: прыжок на Shift|Rocket pack: Shift to jump
royalarmor|Важка броня зі щитом, клас Royal Guard|Тяжёлая броня со щитом, класс Royal Guard|Heavy armour with shield, Royal Guard class
flippers|Ласти|Ласты|Flippers
scubagear|Акваланг (голова)|Акваланг (голова)|Scuba gear (head)
minershelmet|Шолом із ліхтарем|Шлем с фонарём|Helmet with a light
moneygenboots|Карбують монети під час ходьби, палять вугілля або дерево|Чеканят монеты при ходьбе, жгут уголь или дерево|Make coins as you walk, burn coal or wood
rendeboots|Стара пара взуття|Старая пара обуви|Old pair of shoes
cowboyhat|Капелюх|Шляпа|Hat
tophat|Циліндр|Цилиндр|Top hat
fedora|Федора|Федора|Fedora
priesthat|За описом, тварини не чіпають|По описанию, животные не трогают|Per its text, animals leave you alone
beret|Берет|Берет|Beret
bearskin|Ведмежа шапка гвардійця|Медвежья шапка гвардейца|Royal guard bearskin
jingasa|За описом, робить легким на ногу|По описанию, делает лёгким на ногу|Per its text, makes you light-footed
policemanhat|Кашкет поліцейського|Фуражка полицейского|Police cap
fez|Феска|Феска|Fez
xmashat|Різдвяна шапка|Рождественская шапка|Christmas hat
villaincap|Кашкет офіцера: кури-солдати стають дружніми|Фуражка офицера: куры-солдаты становятся дружелюбными|Officer cap: chicken soldiers turn friendly
crown|Корона|Корона|Crown
drill|Бур для швидкого копання|Бур для быстрого копания|Mining drill
powerdrill|Великий бур із мітриловою головкою|Большой бур с мифриловой головкой|Huge mithril-head drill
wrench|Ремонт техніки та споруд; лідер відмовляється ним від захоплених будівель|Ремонт техники и зданий; лидер отказывается им от захваченных построек|Repairs; leaders use it to abandon captured structures
gasextractor|Насос для газів|Насос для газов|Gas pump
lighter|Підпалює|Поджигает|Sets things on fire
flashlight|Ліхтарик|Фонарик|Flashlight
binoculars|Бінокль|Бинокль|Binoculars
radpill|Частковий імунітет до мітрилу|Частичный иммунитет к мифрилу|Partial mithril immunity
gyromat|Прискорювач заводів, вставляється в машину|Ускоритель заводов, вставляется в машину|Speeds up factory machines
saw|Пилка|Пила|Saw
automat|Магічний автомат, що користується будь-яким предметом|Магический автомат, пользующийся любым предметом|Uses whatever is in its hands
contrabass|Музичний інструмент|Музыкальный инструмент|Musical instrument
gramophone|Грає платівки|Играет пластинки|Plays records
musicdisc|Платівка для грамофона|Пластинка для граммофона|Record for the gramophone
apmagnet|Вимикає автопідбирання|Отключает автоподбор|Disables auto-pickup
codebreaker|Скидає пароль консолі реактора за 15 с|Сбрасывает пароль консоли реактора за 15 с|Resets the reactor password in 15 s
catalyzer|Підсилює опромінення реактора; у лабораторії +50% до межі тиску|Усиливает облучение реактора; в лаборатории +50% к пределу давления|Boosts reactor irradiation; +50% lab pressure limit
refrigerant|Охолоджує реактор; у лабораторіях зупиняє накопичення нагріву від мітрилу|Охлаждает реактор; в лабораториях останавливает накопление нагрева от мифрила|Cools the reactor; stops mithril heat build-up in labs
beamtowertargeter|Пульт наведення сонячного променя|Пульт наведения солнечного луча|Aims the death ray
shackles|Кайдани работорговця|Кандалы работорговца|Slaver kit
saddle|Сідло для тварин|Седло для животных|Saddle for animals
bubblegem|Синій камінь, потрібен для рецептів|Синий камень, нужен для рецептов|Blue gem used in recipes
choker|Амулет удушення|Амулет удушения|Suffocation charm
phone|Замовлення допомоги UPF по радіо|Заказ помощи UPF по радио|Orders UPF support
illegalgunpart|Деталь особливої зброї|Деталь особого оружия|Part for special weapons
infernalstone|Розпечений камінь|Раскалённый камень|A hot stone
methanecollector|Збирає метан у газові баки|Собирает метан в газовые баки|Harvests methane into gas tanks
pumpjack|Качає нафту з родовища|Качает нефть из месторождения|Pumps oil from a deposit
minidruglab|Переносна «лабораторія» бомжа|Переносная «лаборатория» бомжа|Portable hobo chemistry kit
mat|Матеріал|Материал|Material
mat_copperwire|Мідний дріт для електроніки|Медный провод для электроники|Copper wire for electronics
mat_mustard|Отруйний газ: опіки, сліпота, легені|Ядовитый газ: ожоги, слепота, лёгкие|Poison gas: blisters, blindness, lungs
mat_battery|Батареї для електрозброї та турелей|Батареи для электрооружия и турелей|Power for electric weapons and turrets
bp_automation_advanced|Креслення лінії збирання UPF|Чертёж сборочной линии UPF|Blueprint of the UPF assembly line
bp_energetics|Креслення вежі сонячного променя|Чертёж башни солнечного луча|Blueprint of the solar beam tower
bp_chemistry|Креслення хімічної машини|Чертёж химической машины|Blueprint of the chemical machine
bp_weapons|Креслення крамниці зброї UPF|Чертёж оружейной UPF|Blueprint of the UPF weapon shop
rootbeer|+1 серце|+1 сердце|+1 heart
meal|Повне здоров'я|Полное здоровье|Full health
food|Бургер: повне здоров'я|Бургер: полное здоровье|Burger: full health
beer|Пиво|Пиво|Beer
vodka|Горілка|Водка|Vodka
tea|Чай: знімає дію препаратів|Чай: снимает действие препаратов|Tea: removes drug effects
cake|Булочка|Булочка|Bun
icecream|Морозиво|Мороженое|Ice cream
ratburger|Щурбургер|Крысбургер|Rat burger
ratfood|Свіжий щур|Свежая крыса|Fresh rat
foodcan|Консерва, добре продається|Консерва, хорошо продаётся|Canned meat, sells well
grain_seed|Насіння зерна|Семя зерна|Grain seed
ganja_seed|Насіння ганжі|Семя ганжи|Ganja seed
pumpkin_seed|Насіння гарбуза|Семя тыквы|Pumpkin seed
bush_seed|Насіння куща|Семя куста|Bush seed
flower_seed|Насіння квітів|Семя цветов|Flower seed
bushy_seed|Дуб|Дуб|Oak
pine_seed|Сосна|Сосна|Pine
seed|Насіння дерева|Семя дерева|Tree seed
kudzucore|Кудзу швидко розростається й шкодить усьому іншому|Кудзу быстро разрастается и вредит всему остальному|Kudzu spreads fast and damages things
decorativeplant|Декор|Декор|Decoration
jackolantern|Ліхтар-гарбуз|Светильник-тыква|Pumpkin lantern
bucket|Відро для води|Ведро для воды|Water bucket
filled_bucket|Повне відро|Полное ведро|Filled bucket
sponge|Вбирає воду|Впитывает воду|Soaks up water
trampoline|Батут|Батут|Trampoline
crate|Ящик для речей|Ящик для вещей|Storage crate
boulder|Валун, щоб давити|Валун, чтобы давить|Crushing boulder
jellyfishjar|Світильник із медузою|Светильник с медузой|Jellyfish light
lantern|Ліхтар|Фонарь|Lantern
chair|Стілець|Стул|Chair
table|Стіл|Стол|Table
nightstand|Тумбочка|Тумбочка|Nightstand
bed|Ліжко|Кровать|Bed
bookshelf|Книжкова полиця|Книжная полка|Bookshelf
gamingchair|Геймерське крісло|Геймерское кресло|Gaming chair
gamingtable|Геймерський стіл|Геймерский стол|Gaming table
chess|Шахи, у які справді можна грати|Шахматы, в которые можно играть|Playable chess
decorativeflower|Квітка в горщику|Цветок в горшке|Potted flower
sofa|Диван|Диван|Sofa
throne|Трон|Трон|Throne
noisemaker|Гуділка|Гуделка|Noise maker
badgerstatue|Статуя борсука|Статуя барсука|Badger statue
pigeonstatue|Статуя голуба|Статуя голубя|Pigeon statue
discoball|Дискокуля|Дискошар|Disco ball
klaxon|Клоунський клаксон|Клоунский клаксон|Clown horn
card_pack|Пак чарівних карт|Пак волшебных карт|Magic card pack
mysterybox|Ящик із випадковим вмістом|Ящик со случайным содержимым|Random loot box
animalbox|Ящик із випадковою істотою|Ящик со случайным существом|Random creature box
rip|Велика особлива зброя|Большое особое оружие|A large special weapon
oof|Дивні «граблі»|Странные «грабли»|A strange rake
buyshop|Співвласність магазину UPF: 20% продажів і право на замовлення|Совладение магазином UPF: 20% продаж и право заказа|20% of the store sales and ordering rights
lotteryticket|Лотерейний квиток|Лотерейный билет|Lottery ticket
badgerplushie|Плюшевий борсук|Плюшевый барсук|Badger plushie
masonplushie|Плюшевий Мейсон|Плюшевый Мейсон|Mason plushie
fireboom|Нелегальна вибухова штука|Нелегальная взрывная штука|Illegal explosive thing
firejob|Саморобна ракета|Самодельная ракета|Home-made rocket
nightstick|Кийок|Дубинка|Truncheon
piglet|Порося|Поросёнок|Piglet
chicken|Курка|Курица|Chicken
fishy|Рибка|Рыбка|Fish
kitten|Кошеня|Котёнок|Kitten
badger|Борсук|Барсук|Badger
badgerbomb|Вибуховий борсук|Взрывной барсук|Exploding badger
ridingbadger|Їздовий борсук, стрибок правою кнопкою|Ездовой барсук, прыжок правой кнопкой|Mount; right click to jump
trader|Торговець|Торговец|A trader
hobo|Бомж|Бомж|A hobo
princess|Принцеса|Принцесса|A princess
car|Машинка|Машинка|Car
armoredcar|Броньовик із танковою гарматою|Броневик с танковой пушкой|Armoured car with a tank gun
zapper|Електротурель на батареях|Электротурель на батареях|Battery-powered shock turret
taser|Ручний шокер на батареях|Ручной шокер на батареях|Handheld taser, uses batteries
sam|Переносна зенітка|Переносная зенитка|Portable SAM
lws|Лазерна ПРО: збиває снаряди|Лазерная ПРО: сбивает снаряды|Laser that shoots down projectiles
sentry|Мала турель на кулеметних набоях|Малая турель на пулемётных патронах|Small sentry, machine gun ammo
badger-parachute|Борсук на парашуті|Барсук на парашюте|Badger by parachute
scout_raid|Загін розвідників|Отряд разведчиков|Scout squad
soldier_raid|Штурмовий загін|Штурмовой отряд|Assault squad
gun_package|Набір зброї|Набор оружия|Weapon package
ammo_package|Набір боєприпасів|Набор боеприпасов|Ammo package
minefield|Мінне поле|Минное поле|Minefield
frag_package|Пак гранат|Пак гранат|Grenade package
bombardment-barrage-10|Артобстріл, 10 пострілів|Артобстрел, 10 выстрелов|Artillery barrage, 10 shells
bombardment-barrage-25|Артобстріл, 25 пострілів|Артобстрел, 25 выстрелов|Artillery barrage, 25 shells
machinegun-parachute_no_unpack|Кулемет на парашуті|Пулемёт на парашюте|Machine gun by parachute
chickentank-parachute_no_unpack|Танк на парашуті|Танк на парашюте|Tank by parachute
sam-parachute_no_unpack|Зенітка на парашуті|Зенитка на парашюте|SAM by parachute
lws-parachute_no_unpack|Лазерна ПРО на парашуті|Лазерная ПРО на парашюте|Laser defence by parachute
chickentank|Танк UPF|Танк UPF|UPF tank
tiger|Ударний вертоліт|Ударный вертолёт|Attack helicopter
catapult|Катапульта|Катапульта|Catapult
ballista|Баліста|Баллиста|Ballista
steamtank|Танк із гарматою й тараном|Танк с пушкой и тараном|Armoured tank with cannon and ram
dinghy|Шлюпка|Шлюпка|Small boat
longboat|Баркас|Баркас|Long boat
warboat|Бойовий корабель|Боевой корабль|War boat
gatlinggun|Стаціонарний кулемет|Стационарный пулемёт|Mounted machine gun
mortar|Міномет|Миномёт|Mortar
rocketlauncher|Ракетна установка, добра проти авіації|Ракетная установка, хороша против авиации|Rocket launcher, good vs air
howitzer|Гаубиця|Гаубица|Howitzer
bomber|Повітряна куля: перевезення й бомби|Воздушный шар: перевозка и бомбы|Balloon for transport and bombing
armoredbomber|Повільна укріплена куля з двома місцями|Медленный укреплённый шар с двумя местами|Slow fortified balloon, two slots
triplane|Швидкий літак: розвідка й легкі бомби|Быстрый самолёт: разведка и лёгкие бомбы|Fast scout plane with light bombs
minicopter|Малий вертоліт|Малый вертолёт|Light helicopter
chargedrill|Гігантський бур: тунелі та камені омороні|Гигантский бур: туннели и камни|Giant tunnelling drill
cargocontainer|Великий контейнер, перевозиться технікою|Большой контейнер, перевозится техникой|Large movable container
jetfighter|Реактивний винищувач|Реактивный истребитель|Jet fighter
helichopper|Бойовий вертоліт|Боевой вертолёт|Attack helicopter
uav|Дрон із кулеметом і пультом, на батареях|Дрон с пулемётом и пультом, на батареях|Remote gun drone, needs batteries
jourcop|Вертоліт журналіста|Вертолёт журналиста|News helicopter
gunship|Великий корабель із запальним мінометом|Большой корабль с зажигательным миномётом|Ship with an incendiary mortar
zepplin|Великий цепелін із гатлінгом|Большой цеппелин с гатлингом|Large zeppelin with a gatling
submarine|Підводний човен із ракетами|Подводная лодка с ракетами|Submarine with missiles
artisancertificate|Робить будівельником|Делает строителем|Turns you into a Builder
engineertools|Клас Engineer|Класс Engineer|Engineer class
susengineertools|Нейтральний інженер-шпигун|Нейтральный инженер-шпион|Neutral spy engineer
hazmatitem|Костюм хімзахисту, клас Hazmat|Костюм химзащиты, класс Hazmat|Hazmat class
suitofarmor|Форма солдата|Форма солдата|Soldier class
ninjascroll|Клас Ninja|Класс Ninja|Ninja class
robosuititem|Клас Robosuit, боїться струму|Класс Robosuit, боится тока|Robosuit class, weak to electricity
exosuititem|Клас Exosuit|Класс Exosuit|Exosuit class
transform-scoutchicken|Стати куркою-розвідником (лише нейтралам)|Стать курицей-разведчиком (только нейтралам)|Become a scout chicken (neutrals only)
transform-soldierchicken|Стати куркою-солдатом (лише нейтралам)|Стать курицей-солдатом (только нейтралам)|Become a soldier chicken (neutrals only)
transform-commanderchicken|Стати куркою-офіцером (лише нейтралам)|Стать курицей-офицером (только нейтралам)|Become an officer chicken (neutrals only)
transform-heavychicken|Стати важкою куркою (лише нейтралам)|Стать тяжёлой курицей (только нейтралам)|Become a heavy chicken (neutrals only)
molecularfabricator|Переносний молекулярний фабрикатор|Переносной молекулярный фабрикатор|Portable fabricator
ancientmanipulator|Стародавній маніпулятор|Древний манипулятор|Ancient manipulator
fieldgenerator|Силовий щит проти чужих живих істот|Силовой щит против чужих живых существ|Force field against unlisted flesh
coilgun|Стаціонарна швидка гармата на мітрилі|Стационарная скорострельная пушка на мифриле|Mounted rapid gun, mithril ammo
teleporter|Пара телепортів, радіус залежить від мітрилу всередині|Пара телепортов, радиус зависит от мифрила внутри|Teleporter pair; range scales with mithril
scyther|Бойовий робот із Charge Lance|Боевой робот с Charge Lance|Combat mech with a Charge Lance
scythergib|Зламана деталь Scyther|Сломанная деталь Scyther|Broken Scyther part
hoverbike|Дуже швидкий ховербайк|Очень быстрый ховербайк|Very fast hoverbike
follower|Стати послідовником цього бога|Стать последователем этого бога|Become a follower of this god
offering_saw|Жертва: пилка|Жертва: пила|Offering: a saw
offering_boowb|Жертва: поява Boowb|Жертва: появление Boowb|Offering: summon a Boowb
offering_hobo|Воскресити труп бомжем|Воскресить труп бомжом|Raise a corpse as a hobo
offering_ak47|Благословити АК|Благословить АК|Bless your AK
badgercar|Машина з борсуків|Машина из барсуков|Badger car
offering_molotov|Отримати коктейль Молотова|Получить коктейль Молотова|Get a Molotov
offering_bomb|Зварити L.O.L. і велику бомбу|Сварить L.O.L. и большую бомбу|Weld a L.O.L. to a big bomb
offering_molothrower|Переробити Scorcher на Molothrower|Переделать Scorcher в Molothrower|Turn a Scorcher into a Molothrower
offering_stonks|Обміняти Stonks на силу дракона|Обменять Stonks на силу дракона|Trade Stonks for dragon power
offering_meteor|Викликати метеор|Вызвать метеор|Summon a meteor
offering_protopopov|Отримати насіння Protopopov|Получить семя Protopopov|Create a Protopopov seed
offering_mlg|Перетворити снайперку на MLG|Превратить снайперку в MLG|Turn a sniper into an MLG
offering_doritos|Купити Doritos|Купить Doritos|Buy Doritos
offering_death|Убити випадкову людину|Убить случайного человека|Kill a random person
offering_might|Обміняти молот Juggernaut на пристрій Mithrios|Обменять молот Juggernaut на устройство Mithrios|Trade the Juggernaut hammer for the Mithrios Device
offering_hoob|Жертва Hoob|Жертва Hoob|Hoob offering
infernalstone|Розпечений камінь|Раскалённый камень|A hot stone
drone|Дивний дрон|Странный дрон|A mysterious drone
onepoint|+1 очко геноциду (валюта цього вівтаря)|+1 очко геноцида (валюта этого алтаря)|+1 point, this altar's currency
threepoints|+3 очки (валюта цього вівтаря)|+3 очка (валюта этого алтаря)|+3 points, this altar's currency
altar_tflippy|Вівтар Творця|Алтарь Творца|Altar of the Creator
altar_mithrios|Вівтар смерті|Алтарь смерти|Altar of death
altar_ivan|Вівтар Івана|Алтарь Ивана|Ivan's altar
altar_gregor|Вівтар руйнування|Алтарь разрушения|Altar of destruction
altar_mason|Вівтар мулярства|Алтарь каменщиков|Altar of masonry
altar_cocok|Вівтар Cocok|Алтарь Cocok|Cocok altar
altar_swaglag|Вівтар Swag|Алтарь Swag|Swag altar
altar_dragonfriend|Вівтар жадоби|Алтарь жадности|Altar of greed
altar_troll|Вівтар тролінгу|Алтарь троллинга|Altar of trolling
altar_leutnant|Вівтар лейтенанта|Алтарь лейтенанта|The Leutnant's altar
"""
for line in RAW.strip().split('\n'):
    k, ua, ru, en = line.split('|')
    N[k] = (ua, ru, en)

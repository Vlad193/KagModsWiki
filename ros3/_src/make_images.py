#!/usr/bin/env python3
"""Cut the wiki pictures out of the ROS_v12 sprites.

    python -I make_images.py "<KAG>/Mods/ROS_v12"

Writes into img/ next to this file. Needs Pillow. <KAG>/Base is searched for
what the mod does not ship.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from sprites import Mod, canvas, trim, save, square   # noqa: E402
from PIL import Image                                  # noqa: E402

MOD = sys.argv[1]
mod = Mod(MOD, base=os.path.join(MOD, '..', '..', 'Base'))
OUT = os.path.join(HERE, 'img')
missing = []


def put(name, im, scale=2):
    if im is None or im.getbbox() is None:
        missing.append(name)
        return
    im = trim(im)
    if name.startswith('i_') and max(im.size) <= 10:
        scale = max(scale, 3)           # jars, lantern, seed: too small at the usual size
    save(im, os.path.join(OUT, name + '.png'), scale)


def cut(name, sheet, w=None, h=None, n=0, scale=2):
    try:
        put(name, mod.frame(sheet, w, h, n), scale)
    except KeyError:
        missing.append(name + ' (' + sheet + ')')


# ------------------------------------------------------------------ spells
SPELL_ICONS = os.path.join(MOD, 'Concepts', 'Abilities', 'Icons')
for folder in (SPELL_ICONS, os.path.join(MOD, 'Concepts', 'Spells', 'Icons'),
               os.path.join(MOD, 'Concepts', 'Spells')):
    for f in sorted(os.listdir(folder)):
        if not f.endswith('.png') or 'Gradi' in f or f[:-4][-1].isdigit():
            continue
        im = Image.open(os.path.join(folder, f)).convert('RGBA')
        if im.size in ((24, 24), (48, 24)):
            save(im.crop((0, 0, 24, 24)), os.path.join(OUT, f), 1)
for extra in ('DarkSwordIcon.png', 'ShadowBladeIcon.png', 'DarkStaff.png'):
    save(mod.frame(extra, 24, 24, 0), os.path.join(OUT, extra), 1)

# ------------------------------------------------------------------ equipment, as the slot menu shows it
EQUIP = {
    'Hammer_Icon': ['stone_hammer', 'metal_hammer', 'gold_hammer', 'mallet'],
    'Pick_Icon': ['metal_pick', 'gold_pick'],
    'Axe_Icon': ['hachet', 'metal_axe', 'gold_axe'],
    'Knife_Icon': ['stone_knife', 'metal_knife', 'dirty_knife'],
    'Sword_Icon': ['metal_sword', 'gold_sword', 'dark_sword'],
    'GreatSword_Icon': ['metal_blade', 'gold_blade', 'shadow_blade', 'halberd'],
    'Pole_Icon': ['stick_weapon', 'spade', 'spear', 'pike', 'metal_spade'],
    'Shield_Icon': ['metal_shield'],
    'Bow_Icon': ['bow'],
    'Grapple_Icon': ['grapple'],
    'Metal_Armour_Icon': ['metal_armour'],
    'Gold_Armour_Icon': ['gold_armour'],
    'Blood_Shirt_Icon': ['blood_shirt'],
    'Shirt_Icon': ['cloth_shirt', 'chicken_shirt', 'human_shirt', 'bison_shirt', 'rag_shirt'],
}
for sheet, names in EQUIP.items():
    for n, name in enumerate(names):
        cut('i_' + name, sheet + '.png', 24, 24, n)
for n, name in enumerate(['cloth_hat', 'chicken_hat', 'western_hat', 'bison_hat', 'eastern_hat',
                          'metal_hat', 'pirate_hat', None, 'santa_hat']):
    if name:
        cut('i_' + name, 'Hat_Icon.png', 24, 24, n)

STAFFS = ['staff', 'gold_staff', 'soul_staff', 'nature_staff', 'dark_staff', 'blood_staff', 'fire_staff',
          'spirit_staff', 'death_staff', 'war_staff', 'life_staff', 'peace_staff', 'holy_staff',
          'evil_staff', 'omni_staff']
for n, name in enumerate(STAFFS):
    cut('i_' + name, 'Staff.png', 32, 32, n)

# ------------------------------------------------------------------ items by blob name
ITEMS = '''herb salad egg_salad bread toast garlic_bread cooked_steak steak_salad burger boiled_egg fried_egg
breakfast cooked_denshy cooked_joomsh stirfry grain denshy joomsh flower_bundle egg steak berry fish_stick
jar blood_jar dye_jar oil_jar ectoplasm_jar ectoplasma_jar life_oil_jar wisp_jar
metal_bar metal_bar_large gold_bar duram_bar lecit_bar metal_ore gold_ore metal_drop gold_drop
metal_drop_dirty glass_drop dark_pearl mat_sand mat_dirt mat_fizz mat_bullet mat_wood mat_stone
weak_gem gem strong_gem unstable_gem core dark_core heart coin fibre cloth bison_leather chicken_leather
human_leather log stick seed lantern drill sponge log_cage flesh_limb rotten_limb loose_ectoplasm
tek tek_air tek_blood tek_dark tek_death tek_flora tek_gold tek_life tek_stone tek_water tek_fire_skrap
tek_cloth tek_food tek_metal tek_volatiles tek_wood tek_armour tek_economy tek_grand_masonry tek_smithing
tek_surgery spellbook_missile spellbook_ascend keg mat_bombs mat_arrows'''.split()
DIRECT = {'metal_bar', 'metal_bar_large', 'gold_bar', 'duram_bar', 'lecit_bar', 'metal_drop_dirty',
          'cloth', 'log', 'stick', 'metal_ore', 'gold_ore', 'metal_drop', 'gold_drop', 'glass_drop', 'fibre',
          'flesh_limb', 'rotten_limb', 'loose_ectoplasm'}
for name in ITEMS:
    if name not in DIRECT:
        put('i_' + name, mod.icon(name), 2)

# ------------------------------------------------------------------ buildings
BUILD = [('b_stone_base', 'StoneBase.png', 24, 24, 0), ('b_wood_base', 'WoodBase.png', 24, 24, 0),
         ('b_table', 'Table.png', 24, 24, 0), ('b_bed', 'Bed.png', 24, 24, 0),
         ('b_chest', 'WoodenChest.png', 24, 24, 0), ('b_kitchen', 'Kitchen.png', 24, 24, 0),
         ('b_shelf', 'Shelf.png', 24, 24, 0), ('b_heat_stack', 'HeatStack.png', 24, 24, 0),
         ('b_hearth', 'Hearth.png', 24, 24, 2), ('b_smelter', 'Smelter.png', 24, 24, 2),
         ('b_chimney', 'Chimney.png', 24, 24, 0), ('b_anvil', 'Anvil.png', 24, 24, 0),
         ('b_chair', 'Chair.png', 16, 24, 1), ('b_loom', 'Loom.png', 16, 24, 0),
         ('b_leather_rack', 'LeatherRack.png', 16, 24, 0), 
         ('b_memorial', 'MemorialStone.png', 28, 38, 0),
         ('b_memorial_lit', 'MemorialStone.png', 28, 38, 5), ('b_ruins', 'Ruins.png', 56, 64, 0),
         ('b_stickfire', 'StickFire.png', 16, 17, 6), ('b_cage', 'LogCage.png', 13, 17, 0)]
for name, sheet, w, h, n in BUILD:
    cut(name, sheet, w, h, n)
for name, sheet in (('b_astrolabe', 'Astrolabe.png'), ('b_research', 'ResearchDesk.png')):
    im = mod.frame(sheet, 16, 24, 0)
    im.alpha_composite(mod.frame(sheet, 16, 24, 1))
    put(name, im)
# items whose .cfg does not name an inventory picture: the sprite itself
for name, sheet in (('metal_bar', 'MetalBar'), ('metal_bar_large', 'MetalBarLarge'), ('gold_bar', 'GoldBar'),
                    ('duram_bar', 'DuramBar'), ('lecit_bar', 'LecitBar'),
                    ('metal_drop_dirty', 'MetalDropDirty')):
    cut('i_' + name, sheet + '.png', scale=3)
cut('i_cloth', 'Cloth.png', 8, 8, 0, 3)
cut('i_stick', 'Stick.png', 9, 14, 0, 3)
for name, sheet, scale in (('metal_ore', 'MetalOre', 2), ('gold_ore', 'GoldOre', 2), ('metal_drop', 'MetalDrop', 3),
                           ('gold_drop', 'GoldDrop', 3), ('glass_drop', 'GlassDrop', 3), ('fibre', 'Fibre', 3),
                           ('flesh_limb', 'FleshLimb', 3), ('rotten_limb', 'RottenLimb', 3),
                           ('loose_ectoplasm', 'RealmLooseEctoplasm', 4)):
    cut('i_' + name, sheet + '.png', 10, 10, 0, 3) if name.endswith('_ore') else cut('i_' + name, sheet + '.png', scale=scale)
cut('i_log', 'Log.png', 16, 8, 0, 3)
ALTARS = ['plain', 'flow', 'nature', 'light', 'blood', 'life', 'death', 'dark']
for n, name in enumerate(ALTARS):
    cut('altar_' + name, 'Altar.png', 24, 24, n)
# wards: 9 runes across, 5 materials down
for factor, name in enumerate(['none', 'flow', 'heat', 'nature', 'blood', 'soul', 'spirit', 'light', 'dark']):
    cut('ward_' + name, 'Ward.png', 8, 17, factor, 3)
for mat in range(5):
    cut('ward_mat%d' % mat, 'Ward.png', 8, 17, mat * 9, 3)

# blocks: tile numbers from Blocks/CMap.as and the Base tile map
TILES = {'stone_block': 48, 'back_stone_block': 64, 'wood_block': 196, 'back_wood_block': 205,
         'gold_brick': 448, 'gold_pile': 464, 'metal_block': 608, 'metal_back': 640, 'metal_panel': 648,
         'glass_back': 656, 'red_glass_back': 672, 'green_glass_back': 688, 'blue_glass_back': 704,
         'yellow_glass_back': 720, 'ground_block': 16}
world = Image.open(os.path.join(MOD, 'Blocks', 'world.png')).convert('RGBA')
for name, n in TILES.items():
    put('t_' + name, world.crop(((n % 16) * 8, (n // 16) * 8, (n % 16) * 8 + 8, (n // 16) * 8 + 8)), 4)

# ------------------------------------------------------------------ bodies
BODY = {'human': 'Human', 'pinkflesh': 'PinkFlesh', 'cannibal': 'Cannibal', 'zombie': 'Zombie', 'ghoul': 'Ghoul',
        'wood': 'Wood', 'golem': 'Golem', 'metal': 'Metal', 'gold': 'Gold', 'shadow': 'Shadow', 'wraith': 'Wraith',
        'soul': 'RealmSoul', 'fairy': 'Fairy', 'goblin': 'Goblin', 'gnome': 'Gnome'}
MARKS = {(255, 0, 255): 'head', (255, 0, 0): 'ma', (0, 255, 0): 'sa', (0, 0, 255): 'fl', (0, 255, 255): 'bl'}


def body(kind, torso_file=None, legs=(0, 7)):
    """The humanoid as HumanoidAnim.as puts it together: layers hang on the marker pixels of the torso."""
    torso = mod.frame(torso_file or kind + '_Male.png', 32, 32, 0)
    marks, px = {}, torso.load()
    for x in range(32):
        for y in range(32):
            r, g, b, a = px[x, y]
            if a and (r, g, b) in MARKS:
                marks[MARKS[r, g, b]] = (x, y)
                px[x, y] = (0, 0, 0, 0)
    human = mod.frame('Human_Male.png', 32, 32, 0).load()
    default = {MARKS[human[x, y][:3]]: (x, y) for x in range(32) for y in range(32)
               if human[x, y][3] and human[x, y][:3] in MARKS}
    for k, v in default.items():
        marks.setdefault(k, v)
    pad = 16

    def at(mark, dx, dy):
        return (pad + marks[mark][0] + dx, pad + marks[mark][1] + dy)
    layers = []

    def add(im, pos):
        layers.append((im, pos[0], pos[1]))
    add(mod.frame(kind + '_Arms.png', 32, 32, 1), at('sa', -18, -15))
    add(mod.frame(kind + '_Legs.png', 32, 32, legs[1]), at('bl', -19, -20))
    add(torso, (pad, pad))
    add(mod.frame(kind + '_Legs.png', 32, 32, legs[0]), at('fl', -15, -20))
    if kind == 'RealmSoul':
        add(mod.frame('RealmGhostHeads.png', 16, 16, 8), at('head', -8, -10))
    else:
        head = mod.frame(kind + '_Head.png', 16, 16, 0)
        add(head, at('head', -8, -10))
        if kind in ('Human', 'PinkFlesh', 'Cannibal', 'Fairy', 'Goblin', 'Gnome'):
            add(mod.frame('Eyes_Back.png', 16, 16, 8), at('head', -8, -10))
            add(mod.frame('Eyes_Fore.png', 16, 16, 8), at('head', -8, -10))
    add(mod.frame(kind + '_Arms.png', 32, 32, 0), at('ma', -13, -15))
    return canvas(64, 64, layers)


for name, kind in BODY.items():
    put('body_' + name, body(kind), 4)

# ------------------------------------------------------------------ creatures
cut('c_wisp', 'Wisp.png', 16, 16, 0, 3)
cut('c_chicken', 'Chicken.png', 16, 16, 0, 3)
cut('c_slime', 'Slime.png', 16, 16, 0, 3)
cut('c_bison', 'Bison.png', 48, 32, 0, 3)
cut('c_fishy', 'Fishy.png', 16, 16, 0, 3)
cut('c_shark', 'Shark.png', 64, 32, 0, 2)
cut('c_ent', 'Ent.png', 32, 32, 0, 3)
cut('c_dark_being', 'db.png', 64, 64, 0, 2)
cut('c_golden_being', 'gb.png', 96, 96, 0, 1)
cut('c_poltergeist', 'Poltergeist.png', 12, 15, 0, 3)
cut('c_ghost_shard', 'GhostShard.png', 8, 8, 0, 4)
try:
    nb = mod.frame('NatureBeing.png', 98, 89, 0)
    nb.alpha_composite(mod.frame('NatureBeing.png', 98, 89, 1))
    put('c_nature_being', nb, 2)
except KeyError:
    missing.append('c_nature_being')

# the stone elemental: StoneElemental.as pose(), stones are separate blobs placed around the core
def stone_elemental():
    rock = mod.frame('LifeBoulder.png', 16, 16, 0)
    core, head = mod.frame('ElementalCore.png', 16, 16, 0), mod.frame('ElementalHead.png', 16, 16, 0)
    joints = [(-13, 22), (-14, 44), (13, 22), (14, 44), (-20, -4), (-33, 4), (-43, 16), (20, -4), (33, 4), (43, 16)]
    parts = [(rock, x, y) for x, y in joints] + [(core, 0, 0), (head, 2, -16)]
    return canvas(120, 90, [(im, 60 + x - 8, 26 + y - 8) for im, x, y in parts])


put('c_elemental', stone_elemental(), 2)
cut('c_bat', 'RealmBat.png', 24, 16, 0, 3)
cut('c_life_boulder', 'LifeBoulder.png', 16, 16, 0, 3)
cut('c_elemental_head', 'ElementalHead.png', 16, 16, 0, 3)
cut('c_dark_pillar', 'DarkPillar.png', 64, 256, 0, 1)
cut('c_evil_ghost', 'Ghost.png', 11, 14, 0, 3)
cut('c_blood_bolt', 'RealmBloodBolt.png', 16, 8, 0, 3)

# ------------------------------------------------------------------ alchemy, warhammers, the crown
for n, name in enumerate(['metal_warhammer', 'gold_warhammer', 'duram_warhammer', 'wooden_warhammer']):
    cut('i_' + name, 'WarHammer_Icon.png', 24, 24, n)
cut('i_wood_spade', 'Pole_Icon.png', 24, 24, 5)
cut('i_torch', 'TorchIcon.png', 24, 24, 0)
cut('i_bucket', 'Bucket.png', 16, 16, 0, 3)
cut('i_lecit_drop', 'LecitDrop.png', 10, 10, 0, 3)
cut('i_duram_drop', 'DuramDrop.png', 10, 10, 0, 3)
cut('i_tek_alchemy', 'TekAlchemy.png', 16, 16, 0)
cut('b_alchemy', 'AlchemyStation.png', 24, 24, 0)
cut('b_washbasin', 'WashBasin.png', 16, 24, 0)
cut('b_fishbowl', 'Fishbowl.png', 16, 24, 0)
cut('b_alchemy_cage', 'CageModule.png', 16, 24, 0)
cut('b_seedmaker', 'Seedmaker.png', 16, 24, 0)
cut('c_landfish', 'Landfish.png', 16, 16, 0, 3)
castle = mod.frame('AirCastle.png', 82, 125, 0)
castle.alpha_composite(mod.frame('AirCastle.png', 82, 125, 1))
put('c_air_castle', castle, 2)

# ------------------------------------------------------------------ home page and page icons
heads = [Image.open(os.path.join(OUT, 'body_%s.png' % n)) for n in
         ('human', 'zombie', 'wood', 'golem', 'metal', 'gold', 'shadow', 'wraith', 'soul')]
gap = 14
row = Image.new('RGBA', (sum(i.width + gap for i in heads), max(i.height for i in heads)), (0, 0, 0, 0))
x = 0
for im in heads:
    row.alpha_composite(im, (x, row.height - im.height))
    x += im.width + gap
row.save(os.path.join(OUT, 'home_bodies.png'))
PAGE_ICONS = {'soul': 'LifeLink', 'spirit': 'PossessIcon', 'blood': 'HemoricHealing', 'nature': 'TranquilGrowth',
              'heat': 'SearingIntake', 'light': 'LightHeal', 'dark': 'DarkRecall'}
for page, icon in PAGE_ICONS.items():
    Image.open(os.path.join(OUT, icon + '.png')).save(os.path.join(OUT, 'p_%s.png' % page))

# header and tree icons of the other pages: a 24x24 cell of native pixels, saved twice as large
def page_icon(page, im):
    im = trim(im)
    if max(im.size) <= 11:
        im = im.resize((im.width * 2, im.height * 2), Image.NEAREST)
    if max(im.size) > 24:
        missing.append('p_%s is %dx%d' % (page, *im.size))
        return
    save(canvas(24, 24, [(im, (24 - im.width) // 2, (24 - im.height) // 2)]), os.path.join(OUT, 'p_%s.png' % page), 2)


def tile(n):
    return world.crop(((n % 16) * 8, (n // 16) * 8, (n % 16) * 8 + 8, (n // 16) * 8 + 8))


runes = [mod.frame('Runes.png', 8, 8, n) for n in (1, 2, 4, 6)]
for page, im in {
        'about': body('Human'), 'start': mod.frame('Hammer_Icon.png', 24, 24, 3),
        'controls': mod.frame('WoodenChest.png', 24, 24, 0), 'bodies': body('Wood'),
        'damage': mod.frame('Heart.png', 16, 16, 0), 'surgery': mod.frame('Knife_Icon.png', 24, 24, 1),
        'food': mod.frame('RealmMeals.png', 16, 16, 6),
        'magic': mod.frame('MagicMissileIcon.png', 24, 24, 0),
        'spells': canvas(18, 18, [(r, (k % 2) * 10, (k // 2) * 10) for k, r in enumerate(runes)]),
        'books': mod.icon('spellbook_missile'), 'weapons': mod.frame('Sword_Icon.png', 24, 24, 0),
        'armour': mod.frame('Metal_Armour_Icon.png', 24, 24, 0), 'staffs': mod.frame('Staff_Icon.png', 15, 24, 0),
        'ward': mod.frame('Ward.png', 8, 17, 5, ), 'enchants': mod.icon('gem'),
        'build': mod.frame('Kitchen.png', 24, 24, 0), 'recipes': mod.frame('Table.png', 24, 24, 0),
        'metal': mod.frame('Smelter.png', 24, 24, 2), 'anvil': mod.frame('Anvil.png', 24, 24, 0),
        'blocks': canvas(16, 16, [(tile(48), 0, 0), (tile(196), 8, 0), (tile(608), 0, 8), (tile(448), 8, 8)]),
        'altar': mod.frame('Altar.png', 24, 24, 0), 'research': Image.open(os.path.join(OUT, 'b_research.png')).resize(
            (Image.open(os.path.join(OUT, 'b_research.png')).width // 2,
             Image.open(os.path.join(OUT, 'b_research.png')).height // 2), Image.NEAREST),
        'sources': mod.frame('GoldOre.png', 10, 10, 0), 'jars': mod.frame('wisp_jar.png', 7, 8, 0),
        'world': mod.frame('RealmSunMinimap.png', 16, 16, 0), 'plants': mod.icon('denshy'),
        'alchemy': mod.frame('AlchemyStation.png', 24, 24, 0), 'crown': mod.frame('WarHammer_Icon.png', 24, 24, 1),
        'nights': mod.frame('ElementalHead.png', 16, 16, 0),
        'animals': mod.frame('Chicken.png', 16, 16, 0), 'ghosts': body('RealmSoul'),
        'beings': mod.frame('GoldenBeingIcon.png', 16, 16, 0), 'unknown': mod.frame('Poltergeist.png', 12, 15, 0),
}.items():
    page_icon(page, im)

print('written to', OUT)
print('missing:', ', '.join(missing) or 'nothing')

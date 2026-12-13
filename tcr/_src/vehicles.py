"""Sprite layers of the vehicles, copied from their scripts, so that a vehicle is drawn whole.

A layer is (sheet, frame width, frame height, frame, SetOffset x, SetOffset y, SetRelativeZ).
The main sprite is layer z = 0: its frame is the first one of the default animation in the .cfg,
and its place is sprite_offset_x/y.
"""


def wheels(sheet, size, points, z=0.1):
    return [(sheet, size, size, 0, x, y, z) for x, y in points]


def balloon(sheet):
    return [(sheet, 32, 16, 3, 0, -5, -5), (sheet, 48, 64, 0, 0, -26, 1), (sheet, 8, 16, 41, 0, -26, 1.5)]


BOAT = 'LongBoat.png'
# name: (main frame, main offset, layers)
VEHICLES = {
    'bomber': (1, (0, 8), balloon('Balloon.png')),
    'armoredbomber': (1, (0, 8), balloon('ArmoredBomber.png')),
    'minicopter': (0, (0, 0), [('Minicopter_Gun.png', 13, 6, 0, -42, 7, -50)]),
    'helichopper': (0, (0, 0), [('Helichopper_Gun.png', 16, 16, 0, -33, 9, -50), ('Helichopper_Launcher.png', 16, 16, 0, -6, 4, 50)]),
    'uav': (0, (0, 0), [('MachineGun_Top.png', 32, 8, 0, -4, 4, -50)]),
    'jourcop': (0, (16, -3), [('UHT_Blade.png', 67, 8, 1, 10.5, -21, -70), ('Jourcop_Interior.png', 34, 32, 0, 0, 1, -71),
                              ('Jourcop_Seat.png', 32, 32, 0, 0, 1, -69), ('UHT_TailRotor.png', 16, 16, 0, 46.5, -7, -70),
                              ('Jourcop_Glass.png', 32, 32, 0, 0, 0, 300)]),
    'tiger': (0, (0, -4.5), [('UHT_Gun.png', 16, 16, 0, -42, 10, -50), ('UHT_Blade.png', 67, 8, 1, -10, -20.5, -50),
                             ('UHT_TailRotor.png', 16, 16, 0, 33, -8.5, 0.1), ('UHT_Launcher.png', 16, 16, 0, -11, 4.5, 50)]),
    'zepplin': (0, (0, 8), [('ZepplinGatling.png', 24, 16, 0, -26, 50, -60), ('Zepplin.png', 181, 90, 1, 0, 8, 1000)]),
    'steamtank': (0, (0, 4), [('SteamTank_Cannon.png', 32, 8, 0, -2, -4, -1)] + wheels('WoodenWheels.png', 16, [(-12, 12), (-1, 12), (10, 12)])),
    'chickentank': (0, (0, 0), [('ChickenTank_Cannon.png', 65, 8, 0, -24, 0, -1)]
                    + wheels('CTankWheel.png', 9, [(-20, 15), (-9, 15), (-1, 15), (6, 15), (13, 15), (20, 15)])),
    'armoredcar': (0, (0, 8), [('ArmoredCar_Cannon.png', 40, 8, 0, -3, 2, -1)] + wheels('Tire.png', 16, [(-14.5, 17.5), (13.5, 17.5)])),
    'car': (0, (0, 4), wheels('Tire.png', 16, [(-10, 10), (10, 10)])),
    'badgercar': (0, (0, 4), wheels('Tire.png', 16, [(-10, 10), (10, 10)])),
    'chargedrill': (0, (0, 4), [('ChargeDrillDrills.png', 35, 23, 0, -51.5, 6, -39)]),
    'hoverbike': (0, (0, 0), [('Hoverbike.png', 24, 16, 1, 0, 0, -20)]),
    'catapult': (0, (0, -4), [('Catapult.png', 48, 32, 3, 0, -4, -0.01), ('Catapult.png', 16, 32, 6, -12, -10, -10.5)]
                 + wheels('WoodenWheels.png', 16, [(-10, 11)]) + [('WoodenWheels.png', 16, 16, 0, 8, 10, 0.1)]),
    'ballista': (0, (0, 0), [('Ballista.png', 32, 32, 15, 20, -2, -0.8), ('Ballista.png', 40, 40, 0, 0, 0, 0.8)]
                 + wheels('WoodenWheels.png', 16, [(10, 18), (-1, 18), (-11, 18)], 10)),
    'longboat': (0, (0, 0), [(BOAT, 48, 64, 4, 11, -9, -10), (BOAT, 16, 16, 5, -32, -13, 1)]),
    'warboat': (2, (0, 0), [('WarBoat.png', 40, 56, 5, 28, -24, -5), ('WarBoat.png', 96, 56, 0, 0, 0, 55)]),
    'submarine': (0, (0, 0), [('Screw.png', 4, 19, 0, 43, 0, 49), ('Submarine.png', 90, 32, 12, 0, 0, 99)]),
    'atcockst': (0, (0, 0), [('gunner1.png', 36, 7, 0, 42, -52, -5), ('gunner2.png', 64, 10, 0, 44, -10, -5)]),
}

# buildings and other objects that are drawn from several layers too
MASON = 'Mason_Copter_'
VEHICLES.update({
    'construction_yard': (0, (0, 0), [('ConstructionYard.png', 64, 56, 1, 0, 0, -100)]),
    'pumpjack': (1, (0, 0), [('PumpJack.png', 80, 48, 0, -12, -18, -1), ('PumpJack_Rod.png', 4, 64, 0, -36, 0, -5)]),
    'assembler': (0, (0, 0), [('Cogs.png', 16, 16, 3, x, y, -60) for x, y in ((-10, -4), (17, -10), (6, -4))]),
    'chemlab': (0, (0, 0), [('Cogs.png', 16, 16, 2, -15, -10, -60), ('Cogs.png', 16, 16, 2, 15, -10, -60)]),
    'grinder': (0, (0, 0), [('Saw.png', 16, 16, 3, 5, -1, -1), ('Saw.png', 16, 16, 3, -5, -2, -1)]),
    'merchant': (0, (0, 0), [('TraderFemale.png', 16, 16, 0, 0, 8, 20)]),
    'merchantchicken': (0, (0, 0), [('Merchant_Ambassador.png', 16, 24, 0, 0, 4, 20)]),
    'witchshack': (0, (0, 0), [('Witch.png', 16, 24, 0, 0, 4, 20)]),
    'masoncopter': (0, (0, -4.5), [(MASON + 'Gun.png', 16, 16, 0, -40, 10, -50), (MASON + 'Blade.png', 67, 8, 1, -8.5, -20, 50),
                                   (MASON + 'TailRotor.png', 16, 16, 0, 36, -10, 50), (MASON + 'Launcher.png', 16, 16, 0, -11, 5, 50),
                                   (MASON + 'Wing.png', 13, 5, 1, -9, 0, 50.5)]),
})

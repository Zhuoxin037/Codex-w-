"""Compact service interiors that fit the current room grid and interactions."""

from dataclasses import dataclass

from architecture import Build


@dataclass(frozen=True)
class Interior:
    west: int
    east: int
    north: int
    south: int
    height: int
    floor: str
    wall: str
    frame: str
    ceiling: str
    light: str = 'lantern'


ROOMS = {
    'safe': Interior(-6,6,-6,6,5,'spruce_planks','mud_bricks','stripped_spruce_log','spruce_planks'),
    'forge': Interior(-7,7,-6,5,6,'andesite','tuff_bricks','polished_deepslate','deepslate_tiles'),
    'astrology': Interior(-6,6,-10,5,7,'polished_tuff','polished_blackstone_bricks','waxed_oxidized_cut_copper','polished_blackstone','soul_lantern'),
    'gamble': Interior(-5,5,-7,5,5,'dark_oak_planks','red_terracotta','stripped_dark_oak_log','dark_oak_planks'),
    'rental': Interior(-6,6,-5,6,5,'spruce_planks','packed_mud','stripped_spruce_log','spruce_planks'),
    'merchant': Interior(-7,7,-9,5,6,'smooth_sandstone','packed_mud','stripped_dark_oak_log','spruce_planks'),
    'blackmarket': Interior(-8,6,-9,5,6,'polished_blackstone','deepslate_bricks','polished_blackstone_bricks','deepslate_tiles','soul_lantern'),
    'item_room': Interior(-6,6,-6,5,6,'tuff_bricks','polished_tuff','chiseled_tuff_bricks','dark_prismarine'),
}


def beam(block, axis):
    return f'{block}[axis={axis}]' if block.endswith('_log') else block


def shell(room):
    b = Build(relative=True)
    w,e,n,s,h = room.west,room.east,room.north,room.south,room.height
    b.box((-13,-1,-13),(13,0,13),room.floor)
    b.box((-13,1,-13),(13,8,13),'air')
    # The outer rim and trigger positions stay on the existing grid.
    b.shell(-13,13,1,5,-13,13,room.wall)
    b.box((w,h,n),(e,h,s),room.ceiling)
    b.shell(w,e,1,h-1,n,s,room.wall)
    for x in (w,e):
        for z in (n,s):
            b.box((x,1,z),(x,h-1,z), room.frame)
    for z in (n,s):
        b.box((w,h-1,z),(e,h-1,z),beam(room.frame,'x'))
    for x in (w,e):
        b.box((x,h-1,n),(x,h-1,s),beam(room.frame,'z'))

    for start,end in ((-13,n),(s,13)):
        b.box((-2,4,start),(2,4,end),room.ceiling)
        b.box((-2,1,start),(-2,3,end),room.wall)
        b.box((2,1,start),(2,3,end),room.wall)
        b.box((-1,1,start),(1,3,end),'air')
    for z in (n,s):
        for x in (-2,2):
            b.box((x,1,z),(x,3,z),room.frame)
        b.box((-1,4,z),(1,4,z),beam(room.frame,'x'))
    for start,end in ((-13,w),(e,13)):
        b.box((start,4,-2),(end,4,2),room.ceiling)
        b.box((start,1,-2),(end,3,-2),room.wall)
        b.box((start,1,2),(end,3,2),room.wall)
        b.box((start,1,-1),(end,3,1),'air')
    for x in (w,e):
        for z in (-2,2):
            b.box((x,1,z),(x,3,z),room.frame)
        b.box((x,4,-1),(x,4,1),beam(room.frame,'z'))

    for x,z in ((w+2,n+2),(e-2,n+2),(w+2,s-2),(e-2,s-2)):
        b.set(x,h-1,z,'chain[axis=y]')
        b.set(x,h-2,z,room.light+'[hanging=true]')
        if h > 5:
            b.set(x,3,z,'light[level=13]')
    return b.lines


def safe(b):
    b.box((-5,0,-5),(-2,0,-2),'dark_oak_planks')
    b.box((-5,1,-5),(-2,3,-5),'stone_bricks')
    b.box((-4,1,-4),(-3,1,-4),'chiseled_stone_bricks')
    b.box((-4,2,-4),(-3,2,-4),'campfire[lit=true]')
    b.set(-5,2,-4,'stone_bricks')
    b.set(-2,2,-4,'stone_bricks')
    b.box((-5,3,-4),(-2,3,-4),'stone_brick_stairs[facing=south,half=top]')
    b.box((-4,4,-5),(-3,4,-5),'mossy_stone_bricks')
    b.box((-4,0,-3),(-2,0,-2),'packed_mud')
    b.box((-5,1,-3),(-5,1,-2),'spruce_stairs[facing=east]')
    b.set(-3,1,-2,'barrel[facing=up]')
    b.set(-3,2,-2,'candle[lit=true]')
    b.box((2,0,-5),(5,0,-2),'spruce_planks')
    b.set(4,1,-5,'red_bed[facing=north,part=head]')
    b.set(4,1,-4,'red_bed[facing=north,part=foot]')
    b.set(3,1,-5,'barrel[facing=up]')
    b.set(3,2,-5,'lantern')
    b.box((5,1,-5),(5,2,-3),'bookshelf')
    b.box((5,3,-5),(5,3,-3),'spruce_slab[type=bottom]')
    b.box((-5,0,2),(-2,0,5),'stripped_spruce_log[axis=x]')
    b.box((-5,1,4),(-5,1,5),'spruce_stairs[facing=east]')
    b.set(-4,1,5,'barrel[facing=east]')
    b.set(-4,2,5,'potted_fern')
    b.box((2,0,3),(5,0,5),'dark_oak_planks')
    b.set(5,1,4,'cauldron')
    b.set(4,1,5,'barrel[facing=north]')


def forge(b):
    b.box((2,0,-5),(6,0,-2),'polished_deepslate')
    b.box((2,1,-5),(6,4,-5),'deepslate_bricks')
    for x in (2,6):
        b.box((x,1,-4),(x,3,-4),'chiseled_tuff_bricks')
    b.box((3,1,-4),(5,1,-4),'polished_blackstone')
    b.box((3,2,-4),(5,2,-4),'campfire[lit=true]')
    b.box((3,3,-4),(5,3,-4),'deepslate_brick_stairs[facing=south,half=top]')
    b.box((3,4,-4),(5,4,-4),'polished_deepslate')
    b.box((4,5,-5),(4,5,-4),'deepslate_tiles')
    b.set(3,1,-2,'anvil[facing=east]')
    b.set(5,1,-2,'smithing_table')
    b.set(6,1,-2,'water_cauldron[level=2]')
    b.box((-6,1,-5),(-2,1,-5),'stripped_spruce_log[axis=x]')
    b.set(-5,2,-5,'grindstone[facing=south,face=floor]')
    b.set(-3,2,-5,'lantern')
    b.box((-6,4,-5),(-2,4,-5),'spruce_slab[type=top]')
    for x in (-6,-4,-2):
        b.set(x,1,4,'barrel[facing=north]')
        b.set(x,2,4,'polished_deepslate_slab[type=bottom]')
    for x in (3,5):
        b.set(x,1,4,'blast_furnace[facing=north]')
    b.box((2,2,4),(6,2,4),'polished_deepslate_slab[type=bottom]')


def astrology(b):
    b.disk(0,0,-6,5,3,'waxed_oxidized_cut_copper')
    b.disk(0,0,-6,4,2,'polished_blackstone')
    b.set(0,1,-8,'chiseled_tuff')
    for x in (-4,4):
        b.box((x,1,-8),(x,5,-8),'polished_tuff')
        b.set(x,5,-8,'waxed_oxidized_cut_copper')
        b.set(x,6,-8,'waxed_cut_copper_slab[type=bottom]')
    b.box((-3,5,-8),(-2,5,-8),'waxed_oxidized_cut_copper_stairs[half=top,facing=east]')
    b.box((2,5,-8),(3,5,-8),'waxed_oxidized_cut_copper_stairs[half=top,facing=west]')
    b.box((-1,6,-8),(1,6,-8),'waxed_cut_copper_slab[type=top]')
    b.set(0,6,-9,'pearlescent_froglight')
    b.box((-5,1,-7),(-5,3,-3),'chiseled_bookshelf[facing=east]')
    b.box((-5,4,-7),(-5,4,-3),'polished_tuff_slab[type=bottom]')
    for x,z in ((4,-6),(5,-5),(4,4)):
        b.set(x,0,z,'amethyst_block')
        b.set(x,1,z,'amethyst_cluster[facing=up]')


def gamble(b):
    b.box((2,0,-6),(4,0,-2),'waxed_exposed_cut_copper')
    b.box((2,1,-5),(4,1,-5),'polished_blackstone_bricks')
    b.box((2,2,-6),(4,3,-6),'stripped_dark_oak_log[axis=x]')
    for x in (2,3,4):
        b.set(x,2,-5,'ochre_froglight')
        b.set(x,3,-5,'waxed_exposed_cut_copper_stairs[half=top,facing=south]')
    b.set(4,2,-4,'lever[face=floor,facing=east]')
    b.set(4,1,-4,'polished_blackstone_bricks')
    b.box((2,1,-3),(4,1,-2),'red_carpet')
    b.box((-4,0,-5),(-2,0,-2),'black_terracotta')
    b.box((-4,1,-5),(-2,1,-5),'dark_oak_stairs[facing=south]')
    b.set(-3,1,-3,'barrel[facing=up]')
    b.set(-3,2,-3,'red_candle[lit=true]')
    b.set(-4,1,4,'barrel[facing=up]')
    b.set(-4,2,4,'lantern')
    b.box((2,1,4),(4,1,4),'dark_oak_stairs[facing=north]')


def rental(b):
    b.box((2,0,2),(5,0,5),'stripped_spruce_log[axis=x]')
    b.box((2,1,5),(5,1,5),'barrel[facing=north]')
    b.box((2,2,5),(5,2,5),'spruce_slab[type=bottom]')
    b.box((2,4,5),(5,4,5),'dark_oak_log[axis=x]')
    b.set(5,1,3,'smithing_table')
    b.set(3,1,3,'cartography_table')
    b.set(3,2,3,'lantern')
    b.box((-5,1,-4),(-5,2,-2),'chiseled_bookshelf[facing=east]')
    b.box((-5,3,-4),(-5,3,-2),'spruce_slab[type=bottom]')
    b.set(-4,1,-3,'barrel[facing=up]')
    b.set(5,1,-4,'loom[facing=west]')
    b.set(5,1,-3,'fletching_table')
    b.box((-5,0,2),(-2,0,5),'brown_terracotta')
    b.box((-5,1,4),(-3,1,4),'spruce_stairs[facing=north]')


def market(b, dark=False):
    if dark:
        backing, counter, cloth, floor = 'polished_blackstone_bricks','deepslate_tiles','purple_terracotta','polished_blackstone_bricks'
        lamp = 'soul_lantern'
    else:
        backing, counter, cloth, floor = 'stripped_spruce_log','dark_oak_planks','brown_wool','spruce_planks'
        lamp = 'lantern'
    for left,right in ((-6,-2),(2,5)):
        b.box((left,0,-8),(right,0,-4),floor)
        b.box((left,1,-8),(right,1,-8),counter)
        b.box((left,4,-8),(right,4,-8),cloth)
        for x in (left,right):
            if x not in (-6,-4,-2,2,4):
                b.box((x,2,-8),(x,4,-8),backing)
            b.set(x,3,-8,lamp+'[hanging=true]')
        b.box((left,4,-9),(right,4,-9),backing)
    b.box((3,1,4),(5,1,4),'barrel[facing=north]')
    b.box((3,2,4),(5,2,4),'spruce_slab[type=bottom]')
    b.set(-4,1,4,'decorated_pot')
    b.set(-5,1,3,'potted_fern')


def item_room(b):
    b.box((-5,0,-5),(5,0,-2),'polished_tuff')
    for x in (-4,4):
        b.box((x-1,0,-4),(x+1,0,-2),'dark_prismarine')
        b.box((x-1,1,-5),(x-1,4,-5),'chiseled_tuff_bricks')
        b.box((x+1,1,-5),(x+1,4,-5),'chiseled_tuff_bricks')
        b.box((x-1,4,-5),(x+1,4,-5),'waxed_oxidized_cut_copper')
        b.set(x,3,-5,'lantern[hanging=true]')
    b.box((-5,1,3),(-5,3,4),'chiseled_bookshelf[facing=east]')
    b.set(5,1,4,'decorated_pot')


def stage(pack):
    plans = {'safe':safe,'forge':forge,'astrology':astrology,'gamble':gamble,
             'rental':rental,'merchant':market,'blackmarket':lambda b:market(b,True),'item_room':item_room}
    prefix = 'fallendream:rogue/'
    for kind, room in ROOMS.items():
        pack.mc(prefix+'shell/service/'+kind,*shell(room))
        body = Build(relative=True)
        plans[kind](body)
        pack.mc(prefix+'detail/service/'+kind,*body.lines)

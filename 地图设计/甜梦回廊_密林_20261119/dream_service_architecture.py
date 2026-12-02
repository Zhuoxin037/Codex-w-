"""Construct the six shared service rooms with their existing interaction anchors."""
from architecture import Build


def enclosure(floor, base, wall, roof, height):
    b = Build(relative=True)
    b.box((-13, 1, -13), (13, height-1, 13), "air")
    b.box((-13, -1, -13), (13, 0, 13), floor)
    b.shell(-13, 13, 1, 2, -13, 13, base)
    b.shell(-13, 13, 3, height-1, -13, 13, wall)
    b.box((-13, height, -13), (13, height, 13), roof)
    return b


def floor_panel(b, x1, z1, x2, z2, edge, center):
    b.box((x1, 0, z1), (x2, 0, z2), edge)
    b.box((x1+1, 0, z1+1), (x2-1, 0, z2-1), center)


def hanging(b, x, z, y, ceiling, material="lantern"):
    if y+1 <= ceiling-1:
        b.box((x, y+1, z), (x, ceiling-1, z), "chain[axis=y]")
    b.set(x, y, z, material+"[hanging=true]")


def stone_arch(b, x, z, half, stone, stairs, *, foot=1, top=7):
    for direction, side in (("east",-1), ("west",1)):
        post = x+side*half
        b.box((post, foot, z), (post, top-2, z), stone)
        b.set(post, top-1, z, stone)
        b.set(post-side, top-2, z, f"{stairs}[facing={direction},half=top]")
        b.set(post-side, top-1, z, stone)
        b.set(post-2*side, top-1, z, f"{stairs}[facing={direction},half=top]")
    b.box((x-half+2, top, z), (x+half-2, top, z), stone)
    for side in (-1,1):
        b.set(x+side*(half-1), top, z, stone)


def plank_bench(b, x1, x2, z, facing, wood):
    b.box((x1, 1, z), (x2, 1, z), f"{wood}_stairs[facing={facing}]")
    b.set(x1-1, 1, z, f"{wood}_trapdoor[facing=west,open=true]")
    b.set(x2+1, 1, z, f"{wood}_trapdoor[facing=east,open=true]")


def safe():
    shell = enclosure("spruce_planks", "mud_bricks", "smooth_sandstone", "spruce_planks", 9)
    b = Build(relative=True)
    for x in (-8,-4,4,8):
        b.box((x, 8, -12), (x, 8, 12), "stripped_spruce_log[axis=z]")
    for z in (-8, 3, 9):
        for x in (-8,8):
            b.set(x, 1, z, "chiseled_stone_bricks")
            b.box((x, 2, z), (x, 6, z), "stripped_spruce_log")
        b.box((-8, 7, z), (8, 7, z), "stripped_spruce_log[axis=x]")
        for x in (-5,5):
            hanging(b,x,z,5,7)
    # The fire and the seats share one hearth, with a corridor behind it.
    floor_panel(b,-5,-9,5,-2,"stripped_dark_oak_log[axis=x]","polished_tuff")
    b.box((-3, 1, -9), (3, 4, -8), "stone_bricks")
    b.box((-2, 2, -8), (2, 3, -8), "air")
    b.box((-1, 2, -8), (1, 2, -8), "campfire[lit=true,facing=south]")
    b.box((-2, 1, -7), (2, 1, -7), "stone_brick_slab[type=bottom]")
    b.box((-2, 5, -9), (2, 5, -8), "mud_bricks")
    b.box((-1, 6, -9), (1, 9, -8), "mud_bricks")
    b.box((-3, 4, -7), (3, 4, -7), "dark_oak_slab[type=bottom]")
    for x in (-3,3):
        b.set(x, 4, -7, "dark_oak_slab[type=top]")
        b.set(x, 5, -7, "lantern")
    b.box((-2, 0, -5), (2, 0, -4), "brown_wool")
    plank_bench(b,-2,2,-3,"south","spruce")
    for side in (-1,1):
        xa,xb = sorted((side*7,side*11))
        b.box((xa, 0, -8), (xb, 0, -3), "stripped_spruce_wood")
        b.box((xa, 5, -8), (xb, 5, -3), "spruce_slab[type=top]")
        for x in (side*7,side*11):
            b.box((x, 1, -8), (x, 5, -8), "stripped_spruce_log")
        near,far = sorted((side*9,side*10))
        b.box((near, 1, -7), (far, 1, -7), "light_gray_wool")
        b.box((near, 1, -6), (far, 1, -5), "gray_wool")
        b.box((near, 2, -7), (far, 2, -7), "white_carpet")
        b.box((near-1, 1, -7), (near-1, 1, -5), "spruce_trapdoor[facing=west,open=true]")
        b.box((far+1, 1, -7), (far+1, 1, -5), "spruce_trapdoor[facing=east,open=true]")
        b.box((near, 2, -8), (far, 2, -8), "spruce_trapdoor[facing=north,open=true]")
        b.set(side*7, 1, -7, "barrel[facing=up]")
        b.set(side*7, 2, -7, "lantern")
        b.box((xa, 1, 7), (xb, 2, 7), "chiseled_bookshelf[facing=north]")
        b.box((xa, 3, 7), (xb, 3, 7), "spruce_slab[type=bottom]")
    b.box((-12, 3, -12), (-12, 5, -5), "stripped_spruce_wood")
    b.box((12, 3, -12), (12, 5, -5), "stripped_spruce_wood")
    return shell,b


def gamble():
    shell = enclosure("polished_deepslate", "deepslate_bricks", "red_terracotta", "dark_oak_planks", 10)
    b = Build(relative=True)
    floor_panel(b,1,-9,10,-3,"polished_blackstone","dark_oak_planks")
    floor_panel(b,2,-5,9,0,"brown_wool","red_wool")
    for z in (-10, -5, 1, 7):
        b.box((-12, 8, z), (12, 8, z), "stripped_dark_oak_log[axis=x]")
        for x in (-10,10):
            b.box((x, 1, z), (x, 7, z), "stripped_dark_oak_log")
            hanging(b,x-1 if x>0 else x+1,z,5,8)
    # Both slot and its backdrop occupy a single stage. The wings hide the wall joins.
    b.box((1, 1, -10), (9, 7, -10), "polished_blackstone_bricks")
    b.box((2, 2, -9), (8, 6, -9), "red_wool")
    b.box((3, 2, -9), (7, 6, -9), "polished_blackstone_bricks")
    b.box((4, 5, -9), (6, 5, -9), "waxed_exposed_cut_copper")
    b.set(5,5,-9,"waxed_exposed_chiseled_copper")
    b.box((2, 7, -9), (9, 7, -6), "dark_oak_planks")
    b.box((2, 6, -6), (9, 6, -6), "waxed_exposed_cut_copper_slab[type=top]")
    for x in (2,8):
        b.box((x, 1, -8), (x, 5, -8), "red_wool")
        hanging(b,x,-6,4,7)
    for x in (3,7):
        b.set(x, 1, -4, "dark_oak_stairs[facing=south]")
        b.set(x, 1, -2, "dark_oak_stairs[facing=south]")
    b.box((-9, 1, -8), (-5, 1, -8), "barrel[facing=south]")
    b.box((-9, 2, -8), (-5, 2, -8), "dark_oak_planks")
    b.box((-9, 3, -9), (-5, 3, -9), "chiseled_bookshelf[facing=south]")
    b.box((-9, 4, -9), (-5, 4, -9), "dark_oak_slab[type=bottom]")
    b.set(-8, 3, -8, "lantern")
    b.set(-6, 3, -8, "cake")
    plank_bench(b,-8,-6,7,"north","dark_oak")
    b.box((-9, 0, 6), (-5, 0, 8), "dark_oak_planks")
    b.set(5, 3, -5, "light[level=13]")
    return shell,b


def rental():
    shell = enclosure("polished_andesite", "stone_bricks", "smooth_stone", "dark_oak_planks", 10)
    b = Build(relative=True)
    floor_panel(b,-9,-9,9,0,"stone_bricks","spruce_planks")
    floor_panel(b,-4,-7,4,7,"polished_granite","stone_bricks")
    b.box((-2, 0, -6), (2, 0, 6), "green_wool")
    for z in (-8, -1, 7):
        stone_arch(b,0,z,7,"stone_bricks","stone_brick_stairs",top=8)
        b.box((-6, 9, z), (6, 9, z), "stripped_dark_oak_log[axis=x]")
        for x in (-3,3):
            hanging(b,x,z,5,8)
    for side in (-1,1):
        x = side*9
        inward = "east" if side < 0 else "west"
        b.box((x, 1, -9), (x, 1, -4), f"barrel[facing={inward}]")
        b.box((x, 2, -9), (x, 2, -4), "dark_oak_planks")
        b.box((x+side, 2, -9), (x+side, 5, -4), "stripped_dark_oak_wood")
        b.box((x+side, 6, -9), (x+side, 6, -4), "dark_oak_slab[type=bottom]")
        b.set(x,3,-9,"lantern")
        for z in (4,8):
            b.set(x,1,z,"stone_brick_wall")
            hanging(b,x+side,z,4,8)
    # Fitting bench and the tool chest flank the broad central aisle.
    b.set(-5,1,-4,"smithing_table")
    b.set(-5,2,-4,"lantern")
    b.set(5,1,-4,"grindstone[face=floor,facing=west]")
    b.set(6,1,-4,"chest[facing=south]")
    for x1,x2 in ((-5,-2),(2,5)):
        b.box((x1, 1, -10), (x2, 1, -10), "barrel[facing=south]")
        b.box((x1, 2, -10), (x2, 2, -10), "spruce_planks")
    b.box((-3, 3, -11), (3, 5, -11), "stripped_dark_oak_wood")
    b.box((-4, 6, -11), (4, 6, -10), "dark_oak_slab[type=bottom]")
    hanging(b,0,-10,4,6)
    plank_bench(b,-5,-3,5,"east","dark_oak")
    plank_bench(b,3,5,5,"west","dark_oak")
    # Equipment racks use the game's item models and share room cleanup.
    gear = ((-8.94,3.27,-7.5,"iron_sword",90),
            (-8.94,3.27,-5.5,"bow",90),
            (9.94,3.27,-7.5,"iron_chestplate",-90),
            (9.94,3.27,-5.5,"iron_axe",-90),
            (-2.5,3.27,-9.94,"iron_helmet",0),
            (2.5,3.27,-9.94,"crossbow",0))
    b.lines.append("kill @e[type=minecraft:item_display,tag=fd.rental_rack,distance=..18]")
    for x,y,z,item,yaw in gear:
        b.lines.append(
            f'summon minecraft:item_display {b.pos(x,y,z)} '
            f'{{Tags:["fd.rental_rack","sd.floor_junction"],Rotation:[{yaw}f,0f],'
            f'item:{{id:"minecraft:{item}",count:1}},item_display:"fixed",view_range:0.65f,'
            'transformation:{scale:[0.7f,0.7f,0.7f],translation:[0f,0f,0f],'
            'left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}')
    return shell,b


def merchant():
    shell = enclosure("tuff_bricks", "polished_tuff", "light_gray_terracotta", "dark_oak_planks", 10)
    b = Build(relative=True)
    floor_panel(b,-9,-10,9,-5,"polished_deepslate","dark_oak_planks")
    floor_panel(b,-3,-4,3,9,"polished_tuff","green_terracotta")
    b.box((-13, 0, -1), (-4, 0, 1), "polished_andesite")
    b.box((4, 0, -1), (13, 0, 1), "polished_andesite")

    # The actual product plinths are set into two banks of drawer fronts.
    # Leave the three-wide aisle to the north door clear between the banks.
    for side in (-1,1):
        outer,inner = side*9, side*2
        low,high = sorted((outer,inner))
        b.box((low,1,-7),(high,1,-7),"barrel[facing=south]")
        b.set(outer,1,-7,"stripped_dark_oak_log")
        b.box((outer,2,-8),(outer,5,-8),"stripped_dark_oak_log")
        b.set(outer,1,-8,"chiseled_tuff")
        b.set(inner,1,-9,"chiseled_tuff")
        b.box((inner,2,-9),(inner,5,-9),"stripped_dark_oak_log")
        b.box((low,6,-10),(high,6,-7),"dark_oak_planks")
        b.box((low,5,-7),(high,5,-7),"dark_prismarine_slab[type=top]")
        b.box((low+1,5,-6),(high-1,5,-6),"waxed_weathered_cut_copper_slab[type=top]")
        for x in (side*4,side*7):
            b.set(x,5,-7,"dark_prismarine")
            hanging(b,x,-7,3,5)
        b.box((low+1,1,-11),(high-1,1,-11),"barrel[facing=south]")
        b.box((low+1,2,-11),(high-1,2,-11),"dark_oak_slab[type=bottom]")
        b.box((low+1,1,-12),(high-1,5,-12),"stripped_spruce_wood")
        b.box((low+1,4,-11),(high-1,4,-11),"chiseled_bookshelf[facing=south]")
        b.box((low+1,5,-11),(high-1,5,-11),"spruce_slab[type=bottom]")
        for x in (side*4,side*7):
            b.set(x,3,-11,"spruce_slab[type=top]")
            b.set(x,3,-10,"spruce_trapdoor[facing=north,open=true]")
    for x in (-4,-2,2):
        b.set(x,1,-7,"chiseled_stone_bricks")

    # Continuous beams and recessed copper screens tie the shop to the room.
    for z in (-8,-2,4,10):
        for x in (-10,10):
            b.set(x,1,z,"chiseled_tuff_bricks")
            b.box((x,2,z),(x,6,z),"stripped_dark_oak_log")
            facing = "east" if x<0 else "west"
            b.set(x+(1 if x<0 else -1),6,z,f"dark_oak_stairs[facing={facing},half=top]")
        b.box((-10,7,z),(10,7,z),"stripped_dark_oak_log[axis=x]")
        if z!=-8:
            for x in (-6,6):
                hanging(b,x,z,5,7)
    for x in (-8,-3,3,8):
        b.box((x,8,-12),(x,8,12),"stripped_dark_oak_log[axis=z]")
    for x in (-5,0,5):
        b.box((x-1,9,-7),(x+1,9,-3),"green_stained_glass")
        b.box((x-1,10,-7),(x+1,10,-3),"ochre_froglight")
    for sign in (-1,1):
        x=sign*11
        inward="east" if sign<0 else "west"
        b.box((x,1,5),(x,1,8),f"barrel[facing={inward}]")
        b.box((x,2,6),(x,2,7),"barrel[facing=up]")
        b.set(x,2,8,"lantern")
        b.box((x,5,5),(x,5,8),"dark_oak_slab[type=top]")
        b.box((x+sign,1,5),(x+sign,5,8),"spruce_planks")
        b.set(sign*7,4,4,"light[level=12]")
    b.set(0,4,-6,"light[level=13]")
    plank_bench(b,-7,-5,7,"north","dark_oak")
    plank_bench(b,5,7,7,"north","dark_oak")
    return shell,b


def blackmarket():
    shell = enclosure("polished_deepslate", "polished_blackstone_bricks", "deepslate_bricks", "dark_oak_planks", 10)
    b = Build(relative=True)
    floor_panel(b,-9,-9,8,-3,"polished_blackstone","polished_deepslate")
    floor_panel(b,-4,0,4,10,"waxed_weathered_cut_copper","deepslate_tiles")
    # The recessed vault is divided around the path to the north exit.
    for cx in (-5,4):
        stone_arch(b,cx,-9,4,"polished_blackstone_bricks","polished_blackstone_brick_stairs",top=8)
        b.box((cx-3, 1, -12), (cx+3, 6, -12), "polished_blackstone_bricks")
        b.box((cx-2, 3, -12), (cx+2, 5, -12), "purple_terracotta")
        b.box((cx-2, 3, -11), (cx+2, 5, -11), "tinted_glass")
        b.set(cx,4,-12,"pearlescent_froglight")
        b.box((cx-2, 2, -11), (cx+2, 2, -11), "waxed_weathered_cut_copper_slab[type=top]")
        b.box((cx-2, 6, -11), (cx+2, 6, -11), "waxed_weathered_cut_copper_slab[type=bottom]")
        hanging(b,cx,-9,5,8)
    for x in (-6,-4,-2,2,4):
        b.set(x,1,-7,"polished_blackstone")
    for x in (-9,9):
        b.box((x, 7, -12), (x, 7, 12), "stripped_dark_oak_log[axis=z]")
        for z in (-5,4,10):
            b.set(x,1,z,"chiseled_polished_blackstone")
            b.box((x, 2, z), (x, 6, z), "polished_blackstone_bricks")
            b.box((x-1, 6, z), (x+1, 6, z), "dark_oak_log[axis=x]")
            hanging(b,x + (1 if x<0 else -1),z,4,6)
    for z in (-5,4,10):
        b.box((-8, 8, z), (8, 8, z), "stripped_dark_oak_log[axis=x]")
        for x in (-4,0,4):
            hanging(b,x,z,5,8)
    for x in (-10,10):
        b.box((x, 1, 6), (x, 2, 8), "barrel[facing=up]")
        b.box((x, 3, 6), (x, 3, 8), "dark_oak_slab[type=bottom]")
    b.set(-6,2,-4,"lantern")
    b.set(6,2,-4,"lantern")
    b.set(-6,1,-4,"polished_blackstone_brick_wall")
    b.set(6,1,-4,"polished_blackstone_brick_wall")
    return shell,b


def item_room():
    shell = enclosure("polished_tuff", "tuff_bricks", "calcite", "smooth_quartz", 10)
    b = Build(relative=True)
    floor_panel(b,-8,-6,8,3,"waxed_oxidized_cut_copper","smooth_quartz")
    b.box((-1, 0, -11), (1, 0, 11), "polished_andesite")
    for x in (-4,3):
        floor_panel(b,x-2,-4,x+2,0,"prismarine_bricks","polished_tuff")
        b.set(x,0,-3,"chiseled_tuff")
    for z in (-8, -4, 4, 9):
        for x in (-9,9):
            b.set(x,1,z,"chiseled_tuff_bricks")
            b.box((x, 2, z), (x, 6, z), "quartz_pillar[axis=y]")
            b.set(x,7,z,"waxed_oxidized_cut_copper")
        b.box((-9, 8, z), (9, 8, z), "smooth_quartz")
    for cx in (-4,4):
        stone_arch(b,cx,-5,3,"smooth_quartz","smooth_quartz_stairs",top=7)
        b.box((cx-2, 8, -7), (cx+2, 8, -3), "waxed_oxidized_cut_copper")
        b.box((cx-1, 8, -6), (cx+1, 8, -4), "ochre_froglight")
        b.box((cx-1, 7, -6), (cx+1, 7, -4), "white_stained_glass")
        b.box((cx-1, 1, -8), (cx+1, 1, -8), "polished_tuff")
        b.box((cx-1, 2, -8), (cx+1, 5, -8), "waxed_oxidized_cut_copper")
        b.box((cx-1, 3, -7), (cx+1, 4, -7), "chiseled_tuff_bricks")
        for x in (cx-2,cx+2):
            hanging(b,x,-3,4,8)
    for x in (-7,7):
        b.box((x, 9, -12), (x, 9, 12), "waxed_oxidized_cut_copper")
        b.box((x, 0, 5), (x, 0, 8), "chiseled_tuff")
        b.set(x,1,7,"polished_tuff_wall")
        b.set(x,2,7,"lantern")
    return shell,b


ROOMS = {
    "safe": safe, "gamble": gamble, "rental": rental,
    "merchant": merchant, "blackmarket": blackmarket, "item_room": item_room,
}

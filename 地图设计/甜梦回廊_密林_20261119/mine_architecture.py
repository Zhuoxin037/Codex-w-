"""Build the second-floor mine and its four event locations."""
from architecture import Build, radius
from dream_service_architecture import hanging
from natural_mine import carve


TIMBER = "stripped_dark_oak_log"
DIM = "sweetdream:floor_2_trial"
GATES = {"north":(0,-1),"east":(1,0),"south":(0,1),"west":(-1,0)}


def brace(b, x, z, y):
    b.set(x,1,z,"chiseled_tuff_bricks")
    b.box((x,2,z),(x,y,z),TIMBER)


def trestle(b, z, span, y, shade="stripped_dark_oak_log"):
    for side,direction in ((-1,"east"),(1,"west")):
        x=side*span
        brace(b,x,z,y-1)
        b.set(x-side,y-1,z,f"dark_oak_stairs[facing={direction},half=top]")
        b.set(x-side,y,z,shade+"[axis=x]")
    b.box((-span,y,z),(span,y,z),shade+"[axis=x]")


def rail(b, x, z0, z1, base="spruce_planks"):
    b.box((x-1,0,z0),(x+1,0,z1),"gravel")
    b.box((x,0,z0),(x,0,z1),base)
    b.box((x,1,z0),(x,1,z1),"rail[shape=north_south]")


def entry():
    s=carve(13,12,"entry")
    b=Build(relative=True)
    for z in (-7,5):
        trestle(b,z,7,7)
        hanging(b,4,z,4,7)
    b.box((7,7,-7),(7,7,5),TIMBER+"[axis=z]")
    hanging(b,-4,5,4,7)
    rail(b,6,-9,-2)
    b.box((4,0,-8),(5,0,-2),"spruce_planks")
    b.set(6,1,-10,"dark_oak_fence")
    b.set(6,1,-1,"dark_oak_fence")
    for x,material in ((-10,"barrel[facing=south]"),(-9,"raw_copper_block"),(-8,"barrel[facing=up]")):
        b.set(x,1,-7,material)
    b.box((-11,0,-9),(-8,0,-5),"spruce_planks")
    b.box((-10,2,-8),(-8,2,-8),"spruce_slab[type=bottom]")
    b.box((-10,1,-8),(-8,1,-8),"stripped_spruce_wood")
    b.set(-11,1,-8,"lantern")
    b.set(0,3,-7,"light[level=13]")
    return s,b


def combat(variant):
    s=carve(13,13+variant,f"combat_{variant}")
    b=Build(relative=True)
    if variant==0:
        for z in (-7,4):
            trestle(b,z,9,6)
            hanging(b,-5,z,4,6)
        b.box((-7,6,-7),(-7,6,4),TIMBER+"[axis=z]")
        rail(b,-7,-9,-3)
        # A shallow settling basin beside the old timber supports.
        for xa,xb,z in ((-9,-8,1),(-10,-7,2),(-10,-7,3),(-10,-7,4),(-9,-7,5),(-8,-7,6)):
            b.box((xa,-1,z),(xb,-1,z),"clay")
            b.box((xa,0,z),(xb,0,z),"water[level=0]")
        b.set(-10,1,5,"mossy_cobblestone")
        b.set(-10,2,5,"lantern")
        b.set(-9,0,6,"mossy_cobblestone")
        b.set(-8,1,1,"mossy_cobblestone_slab[type=bottom]")
    elif variant==1:
        b.set(8,1,-6,"cobbled_deepslate")
        b.set(8,2,-6,"lantern")
        b.set(-6,1,4,"tuff_brick_wall")
        b.set(-6,2,4,"lantern")
        b.box((9,1,-8),(10,1,-7),"dripstone_block")
        b.set(10,2,-8,"pointed_dripstone[vertical_direction=up,thickness=tip]")
        b.box((9,1,-6),(10,1,-5),"cobbled_deepslate")
        b.set(10,2,-6,"cobbled_deepslate_slab[type=bottom]")
        b.set(8,1,-5,"cobbled_deepslate_slab[type=bottom]")
        b.set(9,1,-4,"tuff_slab[type=bottom]")
        b.set(9,1,-7,"raw_copper_block")
        b.set(10,2,-7,"raw_copper_block")
        b.set(8,4,-7,"light[level=14]")
    else:
        trestle(b,-6,9,7)
        b.box((2,6,-6),(7,6,-6),"waxed_oxidized_cut_copper")
        hanging(b,5,-6,4,6)
        rail(b,7,-8,-2,"dark_oak_planks")
        rail(b,7,2,6,"dark_oak_planks")
        b.set(8,1,-7,"barrel[facing=south]")
        b.set(8,2,-7,"lantern")
        # Chute from the loading bench down to the track, supported at its high end.
        b.box((10,1,-6),(10,4,-6),"polished_basalt[axis=y]")
        b.box((8,2,-6),(9,2,-6),"deepslate_bricks")
        b.set(9,3,-6,"deepslate_bricks")
        for x,y in ((9,4),(8,3),(7,2)):
            b.set(x,y,-6,"waxed_weathered_cut_copper_stairs[facing=east]")
            b.set(x,y,-5,"iron_trapdoor[facing=south,open=true]")
        b.set(9,5,-6,"raw_iron_block")
    b.set(0,5,0,"light[level=15]")
    return s,b


def elite(variant):
    s=carve(14,15,"elite")
    b=Build(relative=True)
    trestle(b,-7,10,9)
    b.box((-10,8,-9),(-7,8,1),"dark_oak_planks")
    b.box((-10,9,-9),(-10,9,1),TIMBER+"[axis=z]")
    b.box((-7,9,-6),(-7,9,1),"iron_bars[north=true,south=true]")
    b.box((-8,8,-7),(-3,8,-7),"deepslate_bricks")
    for x in (-6,-4):
        b.box((x,5,-7),(x,7,-7),"chain[axis=y]")
        b.set(x,4,-7,"waxed_weathered_cut_copper")
    hanging(b,5,-7,5,9)
    for x,z,height in ((10,-5,4),(11,-4,6),(10,-3,3),(12,-5,7),(12,-3,5)):
        b.box((x,1,z),(x,height,z),"basalt[axis=y]")
    b.set(10,3,-5,"deepslate_redstone_ore[lit=true]")
    b.set(8,1,5,"tuff_brick_wall")
    b.set(8,2,5,"lantern")
    if variant==2:
        b.set(-7,2,6,"light[level=14]")
    for x,z in ((-7,-7),(7,-7),(-7,7),(7,7),(0,0)):
        b.set(x,5,z,"light[level=14]")
    return s,b


def boss():
    s=carve(17,19,"boss")
    b=Build(relative=True)
    # The surviving hoist is against the northwest wall. Broken rails are
    # flush with the ground on the combat plane.
    for z in (-11,-10,-9,-8,-6,-4,-3,-1):
        b.set(-4 if z<-6 else -3,0,z,"stripped_spruce_log[axis=x]")
    b.box((-14,8,-10),(-13,8,3),"dark_oak_planks")
    b.box((-13,9,-8),(-13,9,1),"iron_bars[north=true,south=true]")
    for z in (-10,-3,3):
        brace(b,-14,z,8)
    for x in (-10,-3):
        brace(b,x,-14,12)
    b.box((-10,12,-14),(-3,12,-14),TIMBER+"[axis=x]")
    for x in (-8,-5):
        b.box((x,8,-14),(x,11,-14),"chain[axis=y]")
    b.box((-8,7,-14),(-5,7,-14),"deepslate_bricks")
    b.box((-7,8,-14),(-6,9,-14),"waxed_weathered_cut_copper")
    b.set(-6,6,-14,"lantern[hanging=true]")
    for x in (-9,0,9):
        for z in (-9,0,9):
            b.set(x,5,z,"light[level=15]")
    return s,b


def mineyard():
    s=carve(13,13,"mineyard")
    b=Build(relative=True)
    rail(b,5,-10,10,"dark_oak_planks")
    rail(b,8,-8,-3,"dark_oak_planks")
    b.box((2,0,-8),(4,0,8),"spruce_planks")
    b.box((3,0,-7),(3,0,7),"stripped_spruce_log[axis=z]")
    b.set(5,1,-11,"dark_oak_fence")
    b.set(5,1,11,"dark_oak_fence")
    for z in (-8,4):
        trestle(b,z,10,7)
        hanging(b,4,z,4,7)
        hanging(b,-4,z,4,7)
    b.box((10,7,-8),(10,7,4),TIMBER+"[axis=z]")
    b.box((-3,6,-8),(8,6,-8),"deepslate_bricks")
    for x in (5,8):
        b.set(x,5,-8,"waxed_weathered_cut_copper")
        b.box((x,3,-8),(x,4,-8),"chain[axis=y]")
    b.set(8,2,-8,"raw_iron_block")
    b.set(8,2,-7,"spruce_trapdoor[facing=north,open=true]")
    b.set(9,2,-8,"spruce_trapdoor[facing=west,open=true]")
    for z in (-8,-6,-4):
        b.set(-9,1,z,"barrel[facing=east]")
    b.box((-10,1,-9),(-10,2,-4),"stripped_dark_oak_wood")
    b.box((-9,2,-8),(-9,2,-4),"spruce_slab[type=bottom]")
    b.set(-10,3,-8,"raw_iron_block")
    b.set(-10,3,-6,"raw_copper_block")
    b.set(-10,3,-4,"lantern")
    for x,z in ((6,-3),(-6,-3),(6,6),(-6,6)):
        b.set(x,4,z,"light[level=14]")
    return s,b


def event(kind):
    s=carve(13,13,kind)
    b=Build(relative=True)
    if kind!="gems":
        trestle(b,-6,10,7)
        hanging(b,-4,-6,4,7)
    if kind=="rockfall":
        # Fallen rock meets a timber shelter with a clear step inside.
        b.box((-10,0,-10),(-5,0,-4),"spruce_planks")
        for x in (-10,-5):
            brace(b,x,-8,4)
            brace(b,x,-4,4)
        b.box((-10,5,-9),(-5,5,-4),"stripped_dark_oak_log[axis=x]")
        b.box((-10,4,-9),(-5,4,-9),"cobbled_deepslate")
        b.box((-10,1,-10),(-5,3,-10),"tuff")
        b.set(-9,1,-7,"barrel[facing=south]")
        b.set(-9,2,-7,"lantern")
        for x,z,height in ((8,-7,3),(7,-7,2),(6,-8,2),(7,-9,4),(9,-6,2)):
            b.box((x,1,z),(x,height,z),"cobbled_deepslate")
    elif kind=="forked_forge":
        b.box((-9,1,-8),(-3,3,-8),"tuff_bricks")
        b.box((-8,1,-7),(-4,1,-7),"barrel[facing=south]")
        b.box((-8,2,-7),(-4,2,-7),"dark_oak_planks")
        b.set(-6,3,-7,"lantern")
        b.set(-8,3,-7,"grindstone[face=floor,facing=south]")
        b.set(-4,3,-7,"blast_furnace[facing=south,lit=true]")
        b.box((-9,4,-8),(-3,4,-6),"spruce_slab[type=bottom]")
        for x in (-9,-3):
            brace(b,x,-6,4)
        b.box((-8,4,-6),(-4,4,-6),"waxed_exposed_cut_copper_slab[type=top]")
        b.set(-7,1,-5,"chipped_anvil[facing=east]")
        b.set(-5,1,-5,"smithing_table")
    elif kind=="gems":
        for x,y,z,material in (
            (-9,1,-7,"tuff"),(-9,2,-7,"amethyst_block"),(-8,1,-7,"budding_amethyst"),
            (-8,2,-7,"amethyst_cluster[facing=up]"),(-8,2,-8,"amethyst_block"),
            (-7,1,-8,"amethyst_block"),(-7,2,-8,"amethyst_cluster[facing=up]"),
            (-7,1,-9,"tuff"),(-6,1,-9,"amethyst_block"),(-6,2,-9,"amethyst_cluster[facing=up]"),
            (-9,3,-7,"small_amethyst_bud[facing=up]"),(-9,2,-9,"pearlescent_froglight"),
            (-9,1,-9,"tuff"),(-9,3,-9,"tinted_glass"),(-10,1,-8,"smooth_basalt"),
        ):
            b.set(x,y,z,material)
        b.box((-11,0,-11),(-5,0,-6),"smooth_basalt")
        rail(b,-6,-6,-3)
    elif kind=="demolition":
        b.box((-9,0,-9),(-4,0,-3),"dark_oak_planks")
        for x in (-9,-4):
            brace(b,x,-8,4)
        b.box((-9,5,-8),(-4,5,-5),TIMBER+"[axis=x]")
        b.box((-8,1,-8),(-5,1,-8),"barrel[facing=south]")
        b.box((-8,2,-8),(-5,2,-8),"spruce_planks")
        b.set(-8,3,-8,"red_candle[lit=true]")
        b.set(-5,3,-8,"lantern")
        b.set(-6,1,-5,"stonecutter")
        b.set(-4,1,-5,"chest[facing=south]")
        b.set(-10,1,-8,"raw_iron_block")
    else:
        # Neutral fork for the existing event pool in the second-floor trial.
        b.box((-10,0,-9),(-5,0,-4),"spruce_planks")
        b.box((-10,1,-8),(-6,1,-8),"barrel[facing=south]")
        b.set(-10,2,-8,"lantern")
        for x in (-10,-6):
            brace(b,x,-9,5)
        b.box((-10,5,-9),(-6,5,-8),TIMBER+"[axis=x]")
    b.set(-6,4,-5,"light[level=13]")
    b.set(4,4,-5,"light[level=13]")
    return s,b


SCENES = {
    "entry": entry,
    "combat": combat,
    "elite": elite,
    "boss": boss,
    "event": lambda: event("default"),
    "mineyard": mineyard,
    **{name:(lambda key=name:event(key)) for name in ("rockfall","forked_forge","gems","demolition")},
}


def room(kind, variant=0):
    return SCENES[kind](variant) if kind in ("combat","elite") else SCENES[kind]()


def portal_coordinates(direction, origin):
    sx,sz=GATES[direction]
    ox,oy,oz=origin

    def point(across,y,depth):
        return (ox+(depth*sx if sx else across),oy+y,oz+(depth*sz if sz else across))

    return point


def gate_skin(direction,origin=(0,0,0)):
    point=portal_coordinates(direction,origin)
    b=Build(relative=True)
    for column,material in ((-2,"cobbled_deepslate"),(2,"tuff")):
        b.box(point(column,0,-2),point(column,2,0),material)
    b.box(point(-2,3,-2),point(2,3,0),"cobbled_deepslate")
    b.set(*point(-2,3,-2),"andesite")
    b.set(*point(1,3,-2),f"tuff_stairs[facing={direction},half=top]")
    b.set(*point(2,2,-2),"cobbled_deepslate")
    b.set(*point(-3,1,-2),"deepslate")
    return b


def collapsed_gate(direction, origin=(0,0,0)):
    """Rockfall silhouette at the normal portal anchor."""
    sx,_=GATES[direction]
    point=portal_coordinates(direction,origin)
    b=Build(relative=True)
    b.box(point(-1,0,0),point(1,2,0),"cobbled_deepslate")
    b.box(point(-1,0,-1),point(1,0,-1),"tuff")
    b.set(*point(-1,1,-1),"deepslate")
    b.set(*point(0,1,-1),"tuff_stairs[facing="+direction+"]")
    b.set(*point(1,2,0),"andesite")
    b.set(*point(0,2,0),"dripstone_block")
    b.set(*point(-1,0,-2),"cobbled_deepslate_slab[type=bottom]")
    b.set(*point(0,0,-2),"andesite_slab[type=bottom]")
    b.set(*point(1,0,-2),"stripped_dark_oak_log[axis="+("z" if sx else "x")+"]")
    return b


def stage(p):
    """Redirect existing room builders only inside the second-floor dimension."""
    for kind in ("entry","combat","elite","boss","event"):
        for variant in range(3):
            shell,detail=room(kind,variant)
            key=f"{kind}_{variant}"
            for phase,part in (("shell",shell),("detail",detail)):
                function=f"fallendream:rogue/{phase}/{key}"
                custom=f"fallenmine:{phase}/{key}"
                p.mc(custom,*part.lines)
                p.mc(function,f"execute if dimension {DIM} run return run function {custom}",*p.read(function))
    for kind in ("mineyard","rockfall","forked_forge","gems","demolition"):
        s,b=room(kind)
        p.mc("fallenmine:site/"+kind,*s.lines,*b.lines)
    for side in GATES:
        fn="sweetdream_floor:routes/portal/build/"+side
        skin="fallenmine:door/skin/"+side
        base=p.read(fn)
        insert=next((i for i,line in enumerate(base) if line.startswith("$")),len(base))
        p.mc(skin,*gate_skin(side).lines)
        p.mc(fn,*base[:insert],f"execute if dimension {DIM} run function {skin}",*base[insert:])
        p.mc("fallenmine:door/collapsed/"+side,*collapsed_gate(side).lines)

"""Register the item room in the floor graph, scenery and two map views."""
from architecture import Build, room_parts
from dream_items import F, M, N, RUN


KIND = "item_room"
ROGUE = "fallendream:rogue/"
GRAPH = "zx:rogue"
STANDS = ((-3.5, -2.5), (3.5, -2.5))
COLOR = "#62c3b1"


def stage_room(p, size):
    p.around(ROGUE + "gen/assign", f"function {F}generation/optional",
             "scoreboard players set #rd_k_item_room zx.meta 0",
             f'function {ROGUE}gen/assign_one {{kind:"{KIND}"}}')
    for variant in range(3):
        shell, _ = room_parts(KIND, variant)
        p.mc(ROGUE + f"shell/{KIND}_{variant}", *shell, *exhibit(variant))
    p.around(F + "room/announce", 'inspected{kind:"astrology"}',
             f'execute if data storage {RUN} inspected{{kind:"{KIND}"}} run return run function {N}room/exhibit_enter with storage {RUN} inspected')
    p.item("room/exhibit_enter",
           f'$execute unless data storage {GRAPH} floor.cells[{{cell:$(cell),fi_stock:1b}}] positioned $(x) 81 $(z) align xz run function {N}room/exhibit_stock {{cell:$(cell)}}',
           f'title @s actionbar {{text:"道具房",color:"{COLOR}"}}',
           "return 1")
    x1, z1 = STANDS[0]
    x2, z2 = STANDS[1]
    p.item("room/exhibit_stock",
           f'$data modify storage {GRAPH} floor.cells[$(cell)].fi_stock set value 1b',
           f"execute positioned ~{x1:g} ~ ~{z1:g} run function {N}pedestal/random",
           mark(x1, z1),
           f"scoreboard players operation #first_pick {M} = #roll {M}",
           f"execute store result score #roll {M} run random value 1..{size - 1} fallenitem:pedestal",
           f"execute if score #roll {M} >= #first_pick {M} run scoreboard players add #roll {M} 1",
           f"execute positioned ~{x2:g} ~ ~{z2:g} run function {N}pedestal/pick",
           mark(x2, z2))
    p.mc(f"fallenroute:floor/name/{KIND}", f'title @s actionbar {{text:"道具房",color:"{COLOR}"}}')
    p.mc(ROGUE + f"canvas/icon_{KIND}", *map_icon())


def mark(x, z):
    return f"execute positioned ~{x:g} ~ ~{z:g} run tag @e[type=minecraft:interaction,tag=fi.button,distance=..0.05,limit=1] add fi.fixed"


def exhibit(variant):
    b = Build(relative=True)
    tile = ("polished_tuff", "tuff_bricks", "polished_andesite")[variant]
    trim = ("exposed_cut_copper", "weathered_cut_copper", "oxidized_cut_copper")[variant]
    b.box((-7, 0, -6), (7, 0, 5), "tuff_bricks")
    b.box((-6, 0, -5), (6, 0, 4), tile)
    b.box((-5, 0, -4), (5, 0, 3), "polished_deepslate")
    b.box((-1, 0, -4), (1, 0, 3), "dark_prismarine")
    for z in (-2, 2):
        b.box((-5, 0, z), (-2, 0, z), trim)
        b.box((2, 0, z), (5, 0, z), trim)
    for px, pz in STANDS:
        b.set(int(px // 1), 0, int(pz // 1), "chiseled_tuff")
    for x in (-6, 6):
        for z in (-5, 4):
            b.set(x, 1, z, "tuff_brick_wall")
            b.set(x, 2, z, "lantern")
        for z in (-8, 7):
            b.set(x, 1, z, "stripped_dark_oak_wood")
            b.set(x, 2, z, "potted_fern")
        b.box((x - 1, 1, -9), (x + 1, 1, -9), "spruce_slab[type=top]")
        b.set(x, 2, -9, "decorated_pot")
        b.set(x - 1, 1, -10, "barrel[facing=south]")
        b.set(x + 1, 1, -10, "barrel[facing=south]")
    return b.lines


def map_icon():
    # A clasped bag drawn in the same 18-block frame as the held-map icons.
    b = Build(relative=True)
    b.box((-8, 0, -8), (9, 0, 9), "cyan_terracotta")
    for a, c, block in (
        ((-2, -6), (3, -5), "dark_oak_planks"),
        ((-4, -4), (5, -1), "brown_terracotta"),
        ((-5, 0), (6, 5), "dark_oak_planks"),
        ((-4, 0), (5, 4), "stripped_spruce_wood"),
        ((-3, -3), (4, 0), "spruce_planks"),
        ((-1, -1), (2, 1), "raw_gold_block"),
        ((0, 0), (1, 1), "dark_prismarine"),
    ):
        b.box((a[0], 0, a[1]), (c[0], 0, c[1]), block)
    return b.lines

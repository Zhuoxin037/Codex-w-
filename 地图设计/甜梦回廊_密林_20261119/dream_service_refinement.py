"""Localized furnishing corrections for both new rooms and rooms in an active run."""

from argparse import ArgumentParser
from pathlib import Path

from architecture import Build
from dream_feedback_draw import piece
from dream_items import ItemOverlay, j
from dream_service_integrity import F, G, GRAPH, N, RUN
from migrate_world_resources import WORLD


PACK = "zzzzzzzzzzzzzzzzzzzzzzzzz_fallendream_service_refinement"
ROOMS = ("safe", "forge", "blackmarket")
REVISION = 1

# Positions are at floor level. Leave a traversable row between seat and table.
FURNITURE = {
    "safe": (
        (-8, -4, "bench_back_long_0"),
        (-7, -6, "table_low_0"),
        (-9, -6, "chair_spruce_3"),
        (7, 5, "table_spruce_1"),
        (5, 5, "chair_spruce_3"),
        (5, 7, "chair_spruce_3"),
        (-6, 7, "table_spruce_0"),
        (-6, 9, "bench_back_long_0"),
        (-4, 5, "chair_spruce_2"),
    ),
    "blackmarket": ((-11, 10, "cabinet_1"), (11, 10, "cabinet_3")),
}

# The installed furniture pack has several single-cell models whose mesh is
# shifted to an adjacent cell after the item display's built-in half turn.
# Correct their translation at these placements, keeping the hitbox and seat.
TRANSLATION = {
    "table_low_0": (0.5, 0.5, 0.5),
    "chair_spruce_3": (-0.4938, 0.5, 0.5),
    "chair_spruce_2": (-0.5, 0.5, -0.4938),
    "cabinet_1": (0.4875, 0.5, -0.5),
    "cabinet_3": (-0.4875, 0.5, 0.5),
}


def remove(plan, lo, hi, material):
    plan.box(lo, hi, f"air replace minecraft:{material}")


def detail(x, y, z, w, h, d, block, properties=None):
    row = piece(x, y, z, w, h, d, block).replace(
        '"dl.set"', '"furn.room_fit","fsrv.dressing"')
    if properties:
        name = f'Name:"minecraft:{block}"'
        row = row.replace(name, f"{name},Properties:{j(properties)}")
    return row


def prop(x, y, z, block, properties):
    return (
        f'summon minecraft:block_display ~{x:g} ~{y:g} ~{z:g} '
        f'{{Tags:["furn.room_fit","fsrv.dressing"],block_state:'
        f'{{Name:"minecraft:{block}",Properties:{j(properties)}}}}}'
    )


def flat_item(x, y, z, item, size):
    return (
        f'summon minecraft:item_display ~{x:g} ~{y:g} ~{z:g} '
        f'{{Tags:["furn.room_fit","fsrv.dressing"],item:{{id:"minecraft:{item}",count:1}},'
        f'transformation:{{left_rotation:[-0.7071068f,0f,0f,0.7071068f],'
        f'scale:[{size}f,{size}f,{size}f]}}}}'
    )


def safe():
    b = Build(relative=True)
    # Hearth: clear the hard-edged block benches and make their old red carpet
    # a single inset rug, including the positions underneath the seats.
    remove(b, (-10, 1, -7), (-10, 1, -4), "spruce_stairs")
    remove(b, (-8, 1, -4), (-5, 1, -4), "spruce_stairs")
    remove(b, (-6, 1, -2), (-4, 1, -2), "spruce_stairs")
    remove(b, (-9, 1, -7), (-5, 1, -3), "red_carpet")
    remove(b, (-8, 1, -6), (-7, 1, -6), "dark_oak_slab")
    remove(b, (-7, 2, -6), (-7, 2, -6), "brown_candle")
    b.box((-10, 0, -7), (-5, 0, -4), "gray_wool")
    b.box((-9, 0, -7), (-6, 0, -4), "red_wool")
    for x in (-8, -6):
        b.set(x, 2, -8, "campfire[lit=false,facing=south]")

    # Reading nook: two narrow shelving bays and a clear aisle in front.
    remove(b, (5, 1, 5), (9, 1, 8), "spruce_stairs")
    remove(b, (8, 1, 5), (8, 1, 5), "barrel")
    remove(b, (8, 2, 5), (8, 2, 5), "lantern")
    remove(b, (9, 1, 6), (9, 1, 6), "potted_azalea_bush")
    remove(b, (9, 1, 3), (11, 3, 9), "bookshelf")
    remove(b, (9, 4, 3), (11, 4, 9), "spruce_slab")
    remove(b, (10, 1, 5), (10, 1, 5), "barrel")
    remove(b, (10, 3, 7), (10, 3, 7), "potted_fern")
    b.box((11, 1, 3), (11, 1, 9), "spruce_planks")
    for start in (3, 7):
        b.box((11, 2, start), (11, 3, start + 2), "bookshelf")
        b.box((11, 4, start), (11, 4, start + 2), "spruce_slab[type=bottom]")
    b.set(11, 2, 6, "lantern")

    # The old central slab was in the approach to the south door and map.
    remove(b, (-1, 1, 6), (1, 1, 6), "dark_oak_slab")
    remove(b, (-2, 1, 6), (2, 1, 6), "spruce_stairs")
    remove(b, (0, 2, 6), (0, 2, 6), "brown_candle")
    remove(b, (-2, 1, 3), (-2, 1, 5), "spruce_fence")
    remove(b, (-2, 2, 3), (-2, 2, 3), "spruce_trapdoor")
    for material in ("gray_carpet", "brown_carpet"):
        remove(b, (-6, 1, 3), (6, 1, 9), material)
    b.box((-7, 0, 5), (-4, 0, 9), "gray_wool")
    b.box((-6, 0, 6), (-5, 0, 8), "brown_wool")
    b.box((4, 0, 4), (8, 0, 8), "gray_wool")
    b.box((5, 0, 5), (7, 0, 7), "brown_wool")

    # Low, quarter-block firewood on a rack, with the grain facing into the room.
    remove(b, (-11, 1, 3), (-9, 2, 5), "spruce_log")
    remove(b, (-10, 3, 4), (-10, 3, 4), "spruce_log")
    b.box((-11, 1, 3), (-11, 1, 5), "spruce_slab[type=bottom]")
    for z in (3, 5):
        b.set(-12, 1, z, "spruce_stairs[facing=west,half=top]")
    logs = [
        detail(-11.05, 1.5 + row * .29, z, 1.11 - (i % 2) * .11,
               .29, .27, "spruce_log", {"axis": "x"})
        for row, columns in enumerate(((3.19, 3.53, 3.87, 4.21, 4.55, 4.89, 5.23),
                                        (3.36, 3.70, 4.04, 4.38, 4.72, 5.06),
                                        (3.61, 3.95, 4.29, 4.63)))
        for i, z in enumerate(columns)
    ]
    return b.lines + logs


def forge():
    b = Build(relative=True)
    # The working smith, anvil and center of the fireplace stay in their existing bay.
    for x in (5, 7):
        b.set(x, 2, -8, "magma_block")
    b.set(6, 2, -8, "campfire[lit=true,facing=south]")
    b.box((5, 2, -7), (7, 2, -7), "polished_blackstone_brick_slab[type=bottom]")

    # Sharpening sideboard. A full-depth top supports the tools; the pot
    # now sits on a discrete shelf held up by two brackets.
    b.box((-8, 1, -9), (-5, 1, -9), "stripped_spruce_log[axis=x]")
    b.box((-8, 1, -8), (-5, 1, -8), "polished_deepslate")
    for x in (-8, -5):
        b.set(x, 1, -8, "barrel[facing=south]")
    b.set(-8, 2, -8, "grindstone[face=floor,facing=south]")
    b.set(-5, 2, -8, "lantern")
    b.box((-8, 2, -9), (-5, 2, -9), "spruce_slab[type=top]")
    b.set(-7, 3, -9, "potted_dead_bush")

    # Defined quenching bay. Retire the sunken pool and the unsupported
    # grindstone and barrel above it. The cauldrons sit beside the worktop.
    b.box((-11, 0, 3), (-9, 0, 6), "polished_andesite")
    remove(b, (-10, 1, 2), (-10, 1, 7), "andesite_wall")
    remove(b, (-11, 2, 4), (-11, 2, 4), "barrel")
    remove(b, (-11, 2, 6), (-11, 2, 6), "grindstone")
    remove(b, (-12, 3, 4), (-12, 5, 9), "iron_bars")
    remove(b, (-12, 6, 4), (-12, 6, 9), "stripped_spruce_log")
    b.box((-11, 0, 3), (-10, 0, 6), "polished_deepslate")
    b.set(-11, 1, 4, "water_cauldron[level=3]")
    b.set(-11, 1, 5, "water_cauldron[level=2]")
    b.set(-11, 1, 6, "barrel[facing=east]")
    b.set(-11, 2, 6, "lantern")
    b.box((-12, 3, 4), (-12, 3, 7), "spruce_slab[type=bottom]")
    for z in (4, 7):
        b.set(-12, 2, z, "spruce_stairs[facing=west,half=top]")
    remove(b, (-12, 4, 5), (-12, 4, 5), "lantern")

    # Turn the bare ore cubes and loose tools at the back into stock samples
    # seated on the tops of the actual storage shelves.
    for x, material in ((-9, "raw_iron_block"), (-7, "copper_block"),
                        (-5, "coal_block"), (-3, "raw_iron_block")):
        remove(b, (x, 3, 12), (x, 3, 12), material)
    b.box((3, 2, 12), (9, 2, 12), "polished_deepslate_slab[type=top]")
    stock = [detail(x + .55, 2.5, 12.25, .32, .26, .43, material)
             for x, material in ((-9, "raw_iron_block"), (-7, "copper_block"),
                                 (-5, "coal_block"), (-3, "raw_copper_block"))]
    return b.lines + stock + [prop(-12, 3.5, 5, "lantern", {"hanging": "false"})]


def blackmarket():
    b = Build(relative=True)
    for side in (-1, 1):
        outer, inner = 11 * side, 10 * side
        left, right = sorted((9 * side, outer))
        remove(b, (left, 2, 4), (right, 5, 10), "iron_bars")
        remove(b, (left, 5, 4), (right, 5, 6), "polished_blackstone_slab")
        remove(b, (left, 1, 4), (right, 1, 6), "polished_blackstone")
        remove(b, (inner, 1, 6), (inner, 1, 10), "polished_blackstone_bricks")
        remove(b, (inner, 2, 5), (inner, 2, 5), "soul_lantern")
        remove(b, (9 * side, 2, 8), (9 * side, 2, 8), "amethyst_block")
        remove(b, (9 * side, 1, 9), (9 * side, 1, 9), "decorated_pot")
        remove(b, (min(inner, outer), 1, 8), (max(inner, outer), 1, 10), "barrel")
        remove(b, (min(inner, outer), 2, 8), (max(inner, outer), 2, 10), "polished_blackstone_slab")

        # One glass-fronted cabinet against each wall, beside the smaller
        # wooden sideboard. The colored glass never covers the live stock.
        b.box((min(inner, outer), 1, 4), (max(inner, outer), 1, 8), "polished_blackstone_bricks")
        b.box((outer, 2, 4), (outer, 2, 8), "polished_deepslate")
        for z in (4, 8):
            b.set(inner, 2, z, "chiseled_polished_blackstone")
        b.box((inner, 2, 5), (inner, 2, 7), "glass_pane[north=true,south=true]")
        b.box((min(inner, outer), 3, 4), (max(inner, outer), 3, 8), "polished_blackstone_brick_slab[type=bottom]")
        b.set(outer, 2, 5, "soul_lantern")
        b.set(outer, 2, 6, "amethyst_cluster[facing=up]" if side < 0 else "decorated_pot")
        # The contents sit on the stone base and can be seen behind the panes.
        b.set(outer, 2, 7, "decorated_pot" if side < 0 else "candle[candles=3,lit=true]")
    remove(b, (4, 2, 11), (7, 2, 11), "gold_block")
    remove(b, (4, 3, 11), (7, 3, 11), "brown_candle")
    remove(b, (4, 3, 11), (7, 3, 11), "black_candle")
    b.box((4, 2, 11), (7, 2, 11), "polished_blackstone_slab[type=bottom]")
    b.set(4, 2, 11, "barrel[facing=north]")
    b.set(7, 2, 11, "barrel[facing=north]")
    return b.lines


def furniture(p):
    # Redress only the safe room's furniture; the black market's counters and
    # live offers keep their own markers, collision, and click surfaces.
    for model in sorted({model for group in FURNITURE.values() for _, _, model in group}):
        path = f"furniture:place/{model}"
        checks = [row.split()[2:5] for row in p.read(path)
                  if row.endswith(("function furniture:place/check_cell", "function furniture:place/check_upper"))]
        if not checks:
            raise ValueError(f"Unrecognized furniture footprint: {model}")
        align_model = []
        if model in TRANSLATION:
            xyz = ",".join(f"{value:g}f" for value in TRANSLATION[model])
            align_model.append(
                "execute as @e[type=minecraft:item_display,tag=furn_model,distance=..6] "
                "if score @s furn_id = #furn furn_id run data modify entity @s "
                f"transformation.translation set value [{xyz}]"
            )
        p.mc(N + "refine/place/" + model,
             *(f"fill {' '.join(pos)} {' '.join(pos)} minecraft:air replace #minecraft:replaceable"
               for pos in checks),
             f"execute unless function {path} run return 0",
             "execute as @e[tag=furn_group,distance=..6] "
             "if score @s furn_id = #furn furn_id run tag @s add furn.room_fit",
             *align_model)

    p.mc(N + "refine/safe/remove_old",
         "execute as @e[type=minecraft:interaction,tag=furn.room_fit,distance=..18] at @s "
         "if block ~ ~ ~ minecraft:barrier run setblock ~ ~ ~ minecraft:air",
         "execute as @e[type=minecraft:marker,tag=fsrv.fixture_base,distance=..18] at @s "
         "if block ~ ~ ~ minecraft:barrier run setblock ~ ~ ~ minecraft:air",
         "execute if entity @e[tag=furn.room_fit,distance=..18] run kill @e[tag=furn.room_fit,distance=..18]")

    for kind, build in (("safe", safe), ("forge", forge), ("blackmarket", blackmarket)):
        p.mc(N + "refine/" + kind,
             *([f"execute positioned ~ ~1 ~ run function {N}refine/safe/remove_old"] if kind == "safe" else []),
             *build(),
             *(f"execute positioned ~{x} ~1 ~{z} run function {N}refine/place/{model}"
               for x, z, model in FURNITURE.get(kind, ())),
             *([
                 prop(-7.22, 1.53125, -6.22, "candle", {"candles": "2", "lit": "true"}),
                 prop(7.06, 1.9625, 6.07, "lantern", {"hanging": "false"}),
                 flat_item(7.48, 1.9775, 5.46, "book", .49),
                 prop(-5.83, 1.9625, 7.08, "brown_candle", {"candles": "3", "lit": "true"}),
                 detail(-4.24, 1.9625, 7.34, .48, .045, .38, "polished_andesite"),
                 flat_item(-3.99, 2.0175, 7.51, "bread", .40),
             ] if kind == "safe" else []))


def stage(source, output, packs=None):
    p = ItemOverlay(output, source)
    p.packs = [path for path in (p.packs if packs is None else packs) if path.name != PACK]
    p.asset("pack.mcmeta", j({"pack": {"pack_format": 71, "description": "坠梦 · 功能房家具整修"}}))
    furniture(p)
    # Rebuilding always resets the stamp. Arriving at a room already furnished
    # in a saved run patches the same small areas without replaying room entry.
    furnish = F + "scene/furnish"
    p.mc(furnish,
         *(row for row in p.read(furnish) if not row.endswith("run function fallenservice:furniture/safe")),
         f"$data remove storage {GRAPH} floor.cells[$(cell)].service_refit",
         f"$function {N}refine/room with storage {GRAPH} floor.cells[$(cell)]")
    arrive = F + "room/arrive"
    rows = p.read(arrive)
    checkpoint = next(i for i, row in enumerate(rows) if "#phase sd.floor matches 1" in row)
    p.mc(arrive, *rows[:checkpoint + 1],
         f"function {N}refine/room with storage {RUN} inspected",
         *rows[checkpoint + 1:])
    p.mc(N + "refine/room",
         f'$execute unless data storage {GRAPH} floor.cells[{{cell:$(cell),furnished:1b}}] run return 0',
         f'$execute if data storage {GRAPH} floor.cells[{{cell:$(cell),service_refit:{REVISION}}}] run return 0',
         *(f'$execute if data storage {GRAPH} floor.cells[{{cell:$(cell),kind:"{kind}"}}] '
           f'positioned $(x) 80 $(z) align xyz if loaded ~-12 ~ ~-13 if loaded ~12 ~ ~-13 '
           f'if loaded ~-12 ~ ~13 if loaded ~12 ~ ~13 '
           f'run function {N}refine/apply {{cell:$(cell),kind:"{kind}"}}' for kind in ROOMS))
    p.mc(N + "refine/apply",
         f"$function {N}refine/$(kind)",
         f"$data modify storage {GRAPH} floor.cells[$(cell)].service_refit set value {REVISION}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=WORLD / "datapacks")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    stage(args.source, args.output)

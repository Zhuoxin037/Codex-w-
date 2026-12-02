"""Repair the isolated doors and use native materials for the exhibit fittings."""
from argparse import ArgumentParser
from pathlib import Path
import re

from architecture import Build, PITCH
from dream_items import ItemOverlay, j
from migrate_world_resources import WORLD

PACK = "zzzzzzzzzzzzzzzz_fallendream_room_finish"
G = "fallendream:rogue/"
F = "sweetdream_floor:"
P = F + "routes/portal/"
GRAPH = "zx:rogue"
SIDES = (("north",0,-1),("east",1,0),("south",0,1),("west",-1,0))


def anchored_piece(material, origin, span, tag="fi.stand"):
    # All layers have the same entity origin. The visual offset belongs
    # to the transform, so item exchange/reset can remove a whole base.
    floats = lambda values: "[" + ",".join(f"{v:g}f" for v in values) + "]"
    return (f'summon minecraft:block_display ~ ~ ~ {{Tags:["{tag}"],block_state:{{Name:"minecraft:{material}"}},'
            f'width:2f,height:2f,transformation:{{translation:{floats(origin)},scale:{floats(span)},'
            'left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}')


PLINTH = (
    anchored_piece("tuff_bricks",(-.65,0,-.65),(1.30,.125,1.30)),
    anchored_piece("chiseled_tuff_bricks",(-.49,.125,-.49),(.98,.60,.98)),
    anchored_piece("waxed_oxidized_cut_copper",(-.55,.725,-.55),(1.10,.065,1.10)),
    anchored_piece("polished_tuff",(-.65,.79,-.65),(1.30,.10,1.30)),
    anchored_piece("moss_carpet",(-.50,.89,-.50),(1.,.72,1.)),
)


def exhibits(p):
    path = "fallenfeedback:items/plinth"
    p.mc(path, "kill @e[type=minecraft:block_display,tag=fi.stand,distance=..1.28]", *PLINTH)
    path = "fallenfeedback:items/close_stand"
    p.mc(path, *(row.replace("distance=..1.1]", "distance=..1.28]")
                 for row in p.read(path)))
    # The shelf meets the cabinets below it and the flower pots above.
    path = G + "detail/service/item_room"
    p.mc(path, *(row.replace("dark_oak_slab[type=bottom]", "dark_oak_slab[type=double]")
                 if " ~2 ~-9 " in row else row for row in p.read(path)))


def build_portals(p):
    for direction, sx, sz in SIDES:
        def point(across, y, along):
            return (across if sz else along*sx, y, along*sz if sz else across)

        path = P + "build/" + direction
        rows = p.read(path)
        assert len(rows[:6]) == 6 and all(row.startswith("fill ") for row in rows[:6])
        build = Build(relative=True)
        build.box(point(-2,-1,-2), point(2,-1,1), "polished_blackstone")
        build.box(point(-1,0,-2), point(1,2,0), "air")
        for column in (-2, 2):
            build.box(point(column,0,-2), point(column,3,0), "polished_deepslate")
            build.box(point(column,0,1), point(column,3,1), "blackstone")
        build.box(point(-2,3,-2), point(2,3,0), "polished_deepslate")
        build.box(point(-2,3,1), point(2,3,1), "blackstone")
        build.box(point(-1,0,1), point(1,2,1), "black_concrete")
        p.mc(path, *build.lines, *rows[6:])

        # Keep the player assigned to the source room all the way into
        # the recessed threshold, including movement below a lowered head.
        path = P + "enter/" + direction
        old = p.read(path)
        start = " ".join(f"~{n or ''}" for n in point(-1,0,-1 if sx+sz>0 else 0))
        dx, dz = (1,2) if sx else (2,1)
        p.mc(path, *old[:2],
             f"$execute positioned {start} if entity @s[dx={dx},dy=2,dz={dz}] run function {P}hop/{direction} {{target:$(target)}}")

    path = G + "map/locate"
    rows = p.read(path)
    for index, row in enumerate(rows):
        if "present:1b,isolated:1b,radius:" not in row:
            continue
        cell, radius = map(int,re.search(r"cell:(\d+),present:1b,isolated:1b,radius:(\d+)",row).groups())
        first = row[:row.index(" positioned ")]
        x,z = PITCH*(cell%5)-radius, PITCH*(cell//5)-radius
        rows[index] = (f"{first} positioned {x} 78 {z} if entity @s[dx={2*radius},dy=19,dz={2*radius}] "
                       f"run scoreboard players set @s zx.rg_room {cell}")
    p.mc(path,*rows)

    for path, result in (("fallenroute:floor/can_land","1"),
                         (F+"room/teleport_cell",F+"room/land {cell:$(cell)}")):
        rows = p.read(path)
        new = []
        for x,z in ((6,0),(0,6),(-6,0),(0,-6),(2,2),(-2,2),(2,-2),(-2,-2)):
            check = rows[0].replace("~4.5 ~ ~0.5",f"~{x+.5:g} ~ ~{z+.5:g}")
            assert check != rows[0] and check.endswith(result)
            new.append(check)
        p.mc(path,*rows[:-1],*new,rows[-1])


def stage(source, output):
    p = ItemOverlay(output / PACK, source)
    p.packs = sorted((d for d in source.iterdir() if d.is_dir() and d.name != PACK), reverse=True)
    p.asset("pack.mcmeta", j({"pack":{"pack_format":71,"description":"坠梦 · 门廊与道具座"}}))
    exhibits(p)
    build_portals(p)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    stage(WORLD / "datapacks", args.output)

"""Build the gameplay and presentation fixes over the live floor pack stack."""
from argparse import ArgumentParser
from pathlib import Path

from dream_items import ItemOverlay, j
from floor_route_map import DIMS
from architecture import Build
from forest_map_icons import paint
from route_trial_art import ITEM_ROOM
from migrate_world_resources import WORLD


PACK = "zzzzzzzzzz_fallendream_feedback"
F = "sweetdream_floor:"
G = "fallendream:rogue/"
R = "fallenroute:floor/"
N = "fallenfix:"
RUN = F + "run"
GRAPH = "zx:rogue"


class Feedback(ItemOverlay):
    def __init__(self, output, source):
        super().__init__(output, source)
        self.packs = sorted((p for p in source.iterdir() if p.is_dir() and p.name != PACK), reverse=True)

    def fix(self, path, *rows):
        self.mc(N + path, *rows)


def map_display(p):
    # Travel reachability and a room's recorded history are separate.
    for variant in ("normal", "compact", "narrow"):
        for cell in range(25):
            name = R + f"board/{variant}_{cell}"
            rows = []
            for row in p.read(name):
                visited = f"if data storage {GRAPH} floor.cells[{{cell:{cell},visited:1b}}]"
                if f"panel/seen" in row:
                    row = row.replace(f"if score #r{cell} rgp.sys matches 1", visited)
                elif "panel/room" in row or "panel/fresh" in row:
                    row = row.replace(f"if score #r{cell} rgp.sys matches 0 ",
                                      visited.replace("if data", "unless data") + " ")
                elif "panel/icon_$(kind)" in row:
                    rows.append(row.replace("revealed:1b", 'kind:"boss"').replace("icon_$(kind)", "icon_boss")[1:])
                    row = row.replace(" run execute positioned", f' unless data storage {GRAPH} floor.cells[{{cell:{cell},kind:"boss"}}] run execute positioned', 1)
                rows.append(row)
            p.mc(name, *rows)
    hover = R + "hover_draw"
    rows = p.read(hover)
    p.mc(hover, *rows, *(row.replace("revealed:1b", 'kind:"boss"').replace(" run function ", f" unless data storage {GRAPH} floor.cells[{{cell:{i},revealed:1b}}] run function ", 1)
                        for i in range(25) for row in rows if f"#hover rgp.sys matches {i} if data storage" in row))
    p.around(G + "gen/build_links", "scene/light_all",
             f"execute if data storage {RUN} shrub.edge run function {N}map/shrub with storage {RUN} shrub", after=True)
    p.fix("map/shrub",
          f'$execute in {DIMS[0]} positioned $(x) 319 $(z) run function {N}map/shrub_$(axis)')
    for name, points in (("east", "~14 ~ ~-2 ~23 ~ ~1"), ("south", "~-2 ~ ~14 ~1 ~ ~23")):
        p.fix("map/shrub_" + name,
              f"execute unless data storage {RUN} shrub{{open:1b}} run fill {points} minecraft:green_terracotta",
              f"execute if data storage {RUN} shrub{{open:1b}} run fill {points} minecraft:moss_block")
    p.around(F + "junction/unlock", "rogue/canvas/$(axis)",
             f"function {N}map/shrub with storage {RUN} shrub", after=True)
    p.mc(G + "canvas/visited",
         "fill ~-12 ~ ~-12 ~13 ~ ~13 minecraft:warped_planks",
         "fill ~-10 ~ ~-10 ~11 ~ ~11 minecraft:green_terracotta")
    b=Build(relative=True)
    b.box((-8,0,-8),(9,0,9),"cyan_terracotta")
    paint(b,ITEM_ROOM[2],("cyan_terracotta","dark_prismarine","warped_planks","lime_terracotta","raw_gold_block","spruce_planks"),-4,-4)
    p.mc(G+"canvas/icon_item_room", *b.lines)
    # The room transfer command runs as the player and has the resolved destination.
    p.mc(F + "room/land", *p.read(F + "room/land"),
         f'$execute if data storage {GRAPH} floor.cells[{{cell:$(cell),present:1b}}] unless data storage {GRAPH} floor.cells[{{cell:$(cell),visited:1b}}] run function {G}map/visit with storage {GRAPH} floor.cells[$(cell)]')


def drops_and_numbers(p):
    p.mc(F + "gear/scan",
         f"execute as @e[type=minecraft:item,tag=ff.floor_gear,distance=0..] unless score @s ff.run = #serial sd.floor run kill @s",
         f"execute if score #phase sd.floor matches 1..5 as @e[type=minecraft:item,tag=!ff.floor_gear,distance=0..] at @s if function {F}gear/is_equipment run function {N}gear/identify")
    p.fix("gear/identify",
          "tag @s add ff.gear_new",
          f"execute on origin if entity @s[tag=sd.floor_run,tag=zx.rg_active] run function {N}gear/mark",
          "tag @s remove ff.gear_new")
    p.fix("gear/mark",
          "tag @e[type=minecraft:item,tag=ff.gear_new,distance=..4,limit=1] add ff.floor_gear",
          "scoreboard players operation @e[type=minecraft:item,tag=ff.gear_new,distance=..4,limit=1] ff.run = #serial sd.floor",
          "data merge entity @e[type=minecraft:item,tag=ff.gear_new,distance=..4,limit=1] {Age:-32768s,Invulnerable:1b}")
    p.fix("tick",
          f"execute unless entity @a[tag=sd.floor_run] run function {N}gear/purge")
    p.fix("gear/purge", *(f"execute in {dim} run kill @e[type=minecraft:item,tag=ff.floor_gear,distance=0..]" for dim in DIMS))

    p.mc("fallendream:lib/damage_text/tick",
         "execute unless score @s zx.dt_end > #now manacore.meta run return run function fallendream:lib/damage_text/end",
         "scoreboard players operation #dt_left zx.meta = @s zx.dt_end",
         "scoreboard players operation #dt_left zx.meta -= #now manacore.meta",
         "execute if score #dt_left zx.meta matches ..10 store result entity @s text_opacity byte 20 run scoreboard players get #dt_left zx.meta")
    p.mc("fallendream:lib/damage_text/format", *(row.replace(
        "anchored eyes positioned ^ ^ ^ positioned ~ ~0.25 ~", "positioned ~ ~1.65 ~")
        for row in p.read("fallendream:lib/damage_text/format")))
    p.asset("data/sweetdream_floor/damage_type/forest_impact.json",
            j({"message_id":"fallendream.forest_impact","scaling":"never","exhaustion":0.1,"effects":"hurt"}))


def build(output, source):
    from dream_feedback_draw import draw_table
    from dream_feedback_display import displays
    from dream_feedback_rooms import rooms
    p = Feedback(output, source)
    p.asset("pack.mcmeta", j({"pack":{"pack_format":71,"description":"坠梦 · 房间与交互修订"}}))
    for event in ("load", "tick"):
        p.asset(f"data/minecraft/tags/function/{event}.json", j({"values":[N + event]}))
    p.fix("load", "scoreboard objectives add ff.run dummy", "scoreboard objectives add ff.option dummy",
          "scoreboard objectives add ff.hudtime dummy")
    map_display(p)
    drops_and_numbers(p)
    draw_table(p)
    displays(p)
    rooms(p)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=WORLD / "datapacks")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--assets", type=Path)
    args = parser.parse_args()
    build(args.output, args.source)
    if args.assets:
        from dream_feedback_art import write_assets
        write_assets(args.assets)

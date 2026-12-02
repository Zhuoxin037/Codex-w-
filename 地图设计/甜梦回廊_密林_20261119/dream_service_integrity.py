"""Keep room geometry, furniture and shop exhibits attached to their room."""

from argparse import ArgumentParser
from pathlib import Path

from dream_items import ItemOverlay, j
from dream_room_access import access
from dream_service_furniture import SEATS, custom_fixtures
from migrate_world_resources import WORLD


PACK = "zzzzzzzzzzzzzzzzzzzzzz_fallendream_service_integrity"
N = "fallenservice:"
F = "sweetdream_floor:"
G = "fallendream:rogue/"
RUN = F + "run"
GRAPH = "zx:rogue"
SHOP = "@e[tag=sd.shop_display,distance=..18]"
FURN = "@e[tag=furn.room_fit,distance=..18]"

FITTINGS = ("merchant", "blackmarket", "forge", "gamble", "rental", "safe", "item_room")


def rooms(p):
    for variant in range(9, 12):
        p.mc(G + f"shell/event_{variant}", f"function {G}shell/event_{variant-9}")

    path = "fallenroute:floor/can_land"
    p.mc(path,
         f'$execute if data storage {GRAPH} floor.cells[{{cell:$(cell),kind:"event",present:1b}}] positioned $(x) 80 $(z) run function {N}event/repair {{cell:$(cell)}}',
         *p.read(path))
    # A save made before this fix may have built the doors and left the
    # entire room empty. Keep the exact event and reconstruct its shell.
    p.mc(N + "event/repair",
         "execute unless block ~ ~ ~ minecraft:air run return 0",
         *(f"$execute if data storage {GRAPH} floor.cells[{{cell:$(cell),variant:{variant}}}] "
           f"if loaded ~-14 ~ ~-14 if loaded ~14 ~ ~-14 if loaded ~-14 ~ ~14 if loaded ~14 ~ ~14 "
           f"run return run function {G}gen/build_cell with storage {GRAPH} floor.cells[$(cell)]"
           for variant in range(9, 12)))

    path = G + "gen/build_cell"
    p.mc(path, f"$execute positioned $(x) 81 $(z) run function {N}room/clear", *p.read(path))
    path = F + "scene/furnish"
    p.mc(path,
         f"$execute positioned $(x) 81 $(z) run function {N}room/clear",
         *p.read(path),
         *(f'$execute if data storage {GRAPH} floor.cells[{{cell:$(cell),kind:"{kind}"}}] positioned $(x) 81 $(z) align xyz run function {N}furniture/{kind}'
           for kind in FITTINGS))
    p.around(F+"room/arrive", F+"room/announce",
             f'execute unless data storage {RUN} inspected{{kind:"merchant"}} unless data storage {RUN} inspected{{kind:"blackmarket"}} run function {N}shop/remove_at with storage {RUN} inspected')
    p.mc(N + "shop/remove_at", f"$execute positioned $(x) 81 $(z) if entity {SHOP} run kill {SHOP}")
    p.mc(N + "room/clear",
         f"execute if entity {SHOP} run kill {SHOP}",
         f"execute as {FURN[:-1]},type=minecraft:interaction] at @s if block ~ ~ ~ minecraft:barrier run setblock ~ ~ ~ minecraft:air",
         f"execute as {FURN[:-1]},type=minecraft:marker,tag=fsrv.fixture_base] at @s if block ~ ~ ~ minecraft:barrier run setblock ~ ~ ~ minecraft:air",
         f"execute if entity {FURN} run kill {FURN}")


def furniture(p):
    def placement(model):
        path = f"furniture:place/{model}"
        # Native functions declare the cells they need before placement. Use
        # those exact footprints to remove old clutter in these side bays.
        checks = [row.split()[2:5] for row in p.read(path)
                  if row.endswith(("function furniture:place/check_cell", "function furniture:place/check_upper"))]
        if not checks:
            raise ValueError(f"Furniture model has no placement footprint: {model}")
        return [f"setblock {' '.join(pos)} minecraft:air" for pos in checks]

    for kind in FITTINGS:
        p.mc(N + "furniture/" + kind,
             *custom_fixtures(kind),
             *(f"execute positioned ~{x} ~ ~{z} run function {N}furniture/place/{model}" for x,z,model in SEATS.get(kind, ())))
    for model in sorted({model for layout in SEATS.values() for _,_,model in layout}):
        p.mc(N + "furniture/place/" + model,
             *placement(model),
             f"execute if function furniture:place/{model} as @e[tag=furn_group,distance=..6] if score @s furn_id = #furn furn_id run tag @s add furn.room_fit")

    # Stock refresh uses the cabinet's position. Preserve the cabinet's
    # collision block when the old display routine tries to place its base.
    for shop, slots in (("market", 3), ("black", 5)):
        for slot in range(slots):
            path = F + f"shop/{shop}_{slot}"
            p.mc(path, *("execute unless block ~ ~ ~ minecraft:barrier run " + row
                         if row.startswith("setblock ~ ~ ~ ") else row for row in p.read(path)))


def combat_and_training(p):
    from dream_enemy_guard import original_damage

    for move in ("echo", "wave"):
        path = f"fallendream:boss/knight/{move}/hit_one"
        rows = [original_damage(row) for row in p.read(path)]
        for branch, slot in (("if", 8), ("unless", 9)):
            index, old = next((i, row) for i,row in enumerate(rows)
                              if row.startswith(f"execute {branch} data storage {RUN} {{emergency_boss:1b}}")
                              and "run damage @s " in row)
            amount = old.split("run damage @s ",1)[1].split()[0]
            script = f"fallentarot:fool/script/fallendream/boss/knight/{move}/hit_one_{slot}"
            rows[index] = (f"execute {branch} data storage {RUN} {{emergency_boss:1b}} "
                           f"if function fallentarot:fool/hit_active run function {script} {{base:{amount}}}\n{old}")
            deal = script + "_deal"
            p.mc(deal, *(row.replace("run execute unless function fallentarot:fool/hit_active ", "")
                         for row in p.read(deal)))
        p.mc(path, *(row for row in rows if "/hit_one_7 " not in row))

    for i in range(2):
        for operation in ("remember", "heal"):
            path = F + f"lobby/metrics/dummy{i}/{operation}"
            p.mc(path, *(row.replace("function sweetdream:", "function fallendream:") for row in p.read(path)))


def build(output, source):
    from dream_draw_order import draw_order
    from dream_enemy_guard import direct_routes, guard_api

    p = ItemOverlay(output, source)
    p.packs = [pack for pack in p.packs if pack.name != PACK]
    p.asset("pack.mcmeta", j({"pack": {"pack_format":71, "description":"坠梦 · 房间通行与陈设"}}))
    rooms(p)
    furniture(p)
    combat_and_training(p)
    access(p)
    draw_order(p)
    guard_api(p)
    direct_routes(p)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=WORLD/"datapacks")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    build(args.output, args.source)

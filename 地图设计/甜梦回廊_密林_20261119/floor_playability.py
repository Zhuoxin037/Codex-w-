"""Repair live room access, Death pickups, the draw station and friendly cats."""
from argparse import ArgumentParser
from pathlib import Path

from dream_items import ItemOverlay, j
from migrate_world_resources import WORLD


PACK = "zzzzzzzzzzzzzzzzzzzz_fallendream_playability"
F = "sweetdream_floor:"
G = "fallendream:rogue/"
PORTAL = F + "routes/portal/"
RUN = F + "run"
R = "fallenrepair:"
T = "fallentarot:"
A = T + "arc/"
M = "ft.math"
CAT = "fallenitem:effect/cat/"


def passages(p):
    for axis, ends in (("x", ("~-1 ~ ~","~1 ~2 ~")), ("z", ("~ ~ ~-1","~ ~2 ~1"))):
        box = " ".join(ends)
        p.mc(PORTAL+"opening/"+axis,
             'kill @e[type=minecraft:block_display,tag=sd.isolated_gate,distance=..1.8]',
             f'kill @e[type=minecraft:marker,tag=sd.rim_delay_{axis},distance=..1.8]',
             *(f'fill {box} minecraft:air replace minecraft:{material}'
               for material in ("barrier", "stripped_spruce_log", "stripped_dark_oak_log")))
    # These entities were an opening animation for the isolated doors.
    # The current closed doors are blocks, so old panels can be discarded
    # even when their original threshold is unloaded or already rebuilt.
    doors = F+"room/doors/tick"
    stale = '@e[type=minecraft:block_display,tag=sd.isolated_gate,distance=0..]'
    p.mc(doors, *p.read(doors), f"execute if entity {stale} run kill {stale}")

    approaches = (
        "fill ~-11 ~1 ~-1 ~-5 ~3 ~1 minecraft:air",
        "fill ~5 ~1 ~-1 ~11 ~3 ~1 minecraft:air",
        "fill ~-1 ~1 ~-11 ~1 ~3 ~-5 minecraft:air",
        "fill ~-1 ~1 ~5 ~1 ~3 ~11 minecraft:air",
    )
    p.mc(R+"shop/aisles", *approaches)
    p.mc(R+"shop/at",
         f"$execute positioned $(x) 80 $(z) align xyz run function {R}shop/aisles")
    for kind in ("merchant","blackmarket"):
        path = G+"detail/service/"+kind
        p.mc(path, *p.read(path), f"function {R}shop/aisles")
    arrive=F+"room/arrive"
    p.around(arrive, F+"room/announce", *(
        f'execute if data storage {RUN} inspected{{kind:"{kind}"}} run function {R}shop/at with storage {RUN} inspected'
        for kind in ("merchant", "blackmarket")))


def draw_station(p):
    path = "drawlab:combat/room/build"
    live = p.read(path)
    assert any('Tags:["dl.set"]' in row for row in live)
    p.mc(path,
         'summon minecraft:item_display ~ ~ ~ {Tags:["dl.set"],'
         'item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"drawlab:tuff_draw"}},'
         'item_display:"fixed",width:2.1f,height:1.4f}',
         *(row for row in live if 'Tags:["dl.set"]' not in row))


def cat(p):
    path = CAT+"second"
    p.mc(path, *(row for row in p.read(path) if "run teleport" not in row))
    p.mc(R+"load", "team add fr_dream_cat", "team modify fr_dream_cat collisionRule never")
    p.mc(CAT+"bind", *p.read(CAT+"bind"),
         f"function {R}cat/protect")
    p.mc(R+"cat/protect",
         "team join fr_dream_cat @s",
         "data merge entity @s {Invulnerable:1b}",
         "tag @s add fr.protected_cat")
    p.around(CAT+"ensure", "unless entity @e[tag=fi.my_cat",
             f"execute as @e[type=minecraft:cat,tag=fi.my_cat,tag=!fr.protected_cat,distance=0..] run function {R}cat/protect")
    for operation in ("fire","tick_target","hit","migrate_target"):
        path = f"fallendream:projectile/ball/{operation}"
        p.mc(path, *(row.replace("@e[type=!#fallendream:no_damage,", "@e[type=!#fallendream:no_damage,tag=!fi.cat,")
                     .replace("$execute as @e[nbt={UUID:", "$execute as @e[tag=!fi.cat,nbt={UUID:")
                     if not row.startswith("#") else row for row in p.read(path)))
    path="fallendream:projectile/ball/target_alive"
    p.mc(path, "execute if entity @s[tag=fi.cat] run return 0", *p.read(path))
    path="fallendream:internal/damage/one"
    p.mc(path, "execute if entity @s[tag=fi.cat] run return 0", *p.read(path))


def death(p):
    # Retain the live pack's single enemy watcher. It samples the existing
    # actor and also gives us the dead entity's UUID for a killing hit.
    field = T+"arc_field"
    p.around(A+"watch/begin", "execute summon",
         "function animated_java:global/gu/get_entity_uuid_string",
         f"data modify storage {field} watch.uuid set from storage animated_java:gu out",
         f"execute store result storage {field} watch.side int 1 run scoreboard players get @s ft.side")
    init=A+"watch/init"
    p.mc(init,*p.read(init),
         f"data modify entity @s data.uuid set from storage {field} watch.uuid",
         f"execute store result score @s ft.side run data get storage {field} watch.side")
    p.around(A+"watch/update", "death/notice",
             "tag @s remove ft.watch",
             "scoreboard players operation #watch_side ft.side = @s ft.side",
             f"execute if score #card {M} matches 15 if score #reverse {M} matches 1 "
             f"if data entity @s data.uuid run function {R}death/fatal with entity @s data")
    p.mc(R+"death/fatal",
         f"$execute as $(uuid) at @s on attacker if entity @s[tag=ft.in_fight,scores={{ft.token=1}}] "
         f"unless score @s ft.side = #watch_side ft.side run function {R}death/burst")
    p.mc(R+"death/burst", "scoreboard players set @s ft.token 0",
         f"function {A}field/hostile_burst {{radius:2.4,hp:7}}")
    path=A+"token/tick"
    collect=next(row for row in p.read(path) if "token/collect" in row)
    p.mc(path, *(row for row in p.read(path) if row!=collect),
         f"execute if score @s ft.flag matches 1 run return run function {R}death/pickup",
         collect)
    path=A+"token/collect"
    rows=p.read(path)
    native_collector=next(row.split(" set ",1)[1].rsplit(" ft.token ",1)[0]
                          for row in rows if "unless score" in row)
    player=native_collector.replace("@e[", "@a[", 1).replace("..1.25", "..1.75")
    enemy=native_collector.replace("@e[", "@e[type=!minecraft:player,",1)
    p.mc(R+"death/pickup", "execute if score @s ft.age matches 145.. run return 0",
         f"execute if entity {player} run return run function {R}death/picked {{actor:\"{player}\"}}",
         f"execute if score @s ft.age matches 139.. run return 0",
         f"execute if entity {enemy} run function {R}death/picked {{actor:\"{enemy}\"}}")
    p.mc(R+"death/picked",
         "tag @s remove ft.pickup",
         "$execute as $(actor) if entity @s[type=minecraft:player] run title @s actionbar "
         '{text:"已拾取镰痕",color:"light_purple"}',
         "$scoreboard players set $(actor) ft.token 1",
         "playsound minecraft:entity.experience_orb.pickup master @a[distance=..20] ~ ~ ~ .7 .74",
         "kill @s")
    p.mc(path,
         *(line for line in rows if line!="kill @s"),
         "tag @s remove ft.pickup",
         "kill @s")


def build(output, source):
    p=ItemOverlay(output, source)
    p.packs=sorted((path for path in source.iterdir() if path.is_dir() and path.name!=PACK), reverse=True)
    p.asset("pack.mcmeta", j({"pack":{"pack_format":71,"description":"坠梦 · 通行与战斗修正"}}))
    p.asset("data/minecraft/tags/function/load.json", j({"values":[R+"load"]}))
    passages(p)
    draw_station(p)
    cat(p)
    death(p)


if __name__ == "__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=WORLD/"datapacks")
    parser.add_argument("--output", type=Path, required=True)
    options=parser.parse_args()
    build(options.output, options.source)

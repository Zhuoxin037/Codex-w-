"""Exhausted runs retain access to the floor boss and its normal combat flow."""
from argparse import ArgumentParser
from pathlib import Path
import re

from dream_items import ItemOverlay, j
from floor_route_map import CELLS, EDGES
from migrate_world_resources import WORLD


PACK = "zzzzzzzzzzzz_fallendream_navigation"
N = "fallennav:"
F = "sweetdream_floor:"
R = "fallenroute:floor/"
RUN = F + "run"
GRAPH = "zx:rogue"
STATE = N + "route"
PARTY = "@a[tag=sd.floor_run,tag=zx.rg_active,tag=!sd.rejoin_pending,distance=0..,scores={sd.floor_death=0}]"
BUTTON = {"text":"[传送到层主]","color":"gold","click_event":{"action":"run_command","command":"/trigger sd.floor_cmd set 24"}}
EXHAUSTED = {"text":"探索次数已归零。  ","color":"yellow"}


def route(p):
    p.asset("data/minecraft/tags/function/load.json",j({"values":[N+"load"]}))
    p.mc(N+"load","scoreboard objectives add fnv.math dummy")
    p.mc(N+"budget", "scoreboard players set #balance fnv.math 0", "scoreboard players set #party fnv.math 0",
         f"execute as {PARTY} run scoreboard players add #party fnv.math 1",
         f"execute as {PARTY} if score @s sd.explore matches 1.. run scoreboard players operation #balance fnv.math += @s sd.explore",
         "execute if score #party fnv.math matches 1.. if score #balance fnv.math < #party fnv.math run return 1", "return 0")
    p.mc(N+"failed",
         f"execute unless function {N}budget run return run title @s actionbar {{text:\"探索不足。\",color:\"yellow\"}}",
         'title @s actionbar {text:"探索次数已归零。",color:"yellow"}',
         f"execute if entity @s[tag=!fnv.boss_hint] run function {N}hint")
    p.mc(N+"hint", f"execute unless function {R}available run return 0",
         "tag @s add fnv.boss_hint", f"function {N}boss/access",
         f'execute if score #free fnv.math matches 1 run return run tellraw @s {j([EXHAUSTED,BUTTON])}',
         f'tellraw @s {j([EXHAUSTED,BUTTON,{"text":"  层主攻击力 +30%","color":"dark_red"}])}')
    for path,guard in ((R+"travel","unless score #paid"),(F+"routes/travel","unless score #road_paid")):
        p.mc(path,*(row.split("run return",1)[0]+f"run return run function {N}failed" if guard in row else row for row in p.read(path)))
    pick=[]
    for row in p.read(R+"pick"):
        if row == f"function {R}reachable":
            pick.append(f'$execute if data storage {GRAPH} floor.cells[{{cell:$(cell),kind:"boss",present:1b}}] if function {N}budget run return run function {F}run/boss_shortcut')
        if "这间房当前不可达" in row:
            pick.append(f"execute if function {N}budget run return run function {N}failed")
        pick.append(row)
    p.mc(R+"pick",*pick)
    p.mc(F+"run/boss_shortcut", f"execute unless function {R}available run return 0",
         f"execute unless function {N}budget run return 0",
         f"execute if data storage {RUN} choice_room as {PARTY} if score @s sd.flow_pick = #flow_pick sd.floor run return 0",
         f"data modify storage {STATE} boss.cell set from storage {GRAPH} floor.boss",
         f"function {N}boss/access", f"return run function {N}boss/warp with storage {STATE} boss")
    p.mc(N+"boss/access", "scoreboard players set #free fnv.math 0",
         f"function {R}reachable",
         f"function {N}boss/access_cell with storage {GRAPH} floor")
    # The existing flood fills routes through visited rooms; an open final step into the boss costs zero.
    p.mc(N+"boss/access_cell", '$scoreboard players set #boss fnv.math $(boss)',
         '$execute if score #r$(boss) rgp.sys matches 1 run scoreboard players set #free fnv.math 1',
         *(f'execute if score #boss fnv.math matches {b} if score #r{a} rgp.sys matches 1 if score #e{i} rgp.sys matches 1 run scoreboard players set #free fnv.math 1'
           for i,pair in enumerate(EDGES) for a,b in (pair,pair[::-1])))
    p.mc(N+"boss/warp",
         f'$execute unless data storage {GRAPH} floor.cells[{{cell:$(cell),kind:"boss",present:1b}}] run return 0',
         f'$execute store result score #landing fnv.math run function {R}can_land with storage {GRAPH} floor.cells[$(cell)]',
         'execute unless score #landing fnv.math matches 1 run return 0',
         f'execute if score #free fnv.math matches 0 run data modify storage {RUN} emergency_boss set value 1b',
         f'$scoreboard players set {PARTY} sd.flow_last $(cell)',
         f'execute as {PARTY} at @s if entity @s[tag=rgp.open] run function {R}close',
         f'$execute as {PARTY} at @s run function {F}room/teleport_by_index {{cell:$(cell)}}',
         'return 1')
    for path,marker in (("run/start","floor set value 1"),("next/wait","floor set value 2")):
        p.around(F+path,marker,f"data remove storage {RUN} emergency_boss",after=True)
    p.mc(F+"room/status",*(f'execute if function {N}budget run function {N}hint' if "前往层主" in row else row for row in p.read(F+"room/status")))
    p.mc(F+"explore/reset","tag @s remove fnv.boss_hint",*p.read(F+"explore/reset"))
    p.mc(F+"explore/commit", "tag @s remove fnv.boss_hint",*p.read(F+"explore/commit"))
    damage(p)


def damage(p):
    p.around(F+"combat/mobs/impact", "operation #impact_hp sd.floor < #impact_cap",
             f'execute if entity @s[tag=sd.stag.hit] if data storage {RUN} {{emergency_boss:1b}} run function {N}boss/impact')
    p.mc(N+"boss/impact", "scoreboard players set #scale fnv.math 13", "scoreboard players set #div fnv.math 10",
         *(f'scoreboard players operation #{score} sd.floor {op}= #{num} fnv.math'
           for score in ("impact_hp","impact_cap") for op,num in (("*","scale"),("/","div"))))
    for skill in ("wave","echo"):
        type_="fallendream:boss/knight/"+skill+"/hit_one"
        rows=[]
        for row in p.read(type_):
            match = re.search(r"damage @s (\d+(?:\.\d+)?) minecraft:mob_attack",row)
            if match:
                rows.append(f'execute if data storage {RUN} {{emergency_boss:1b}} run '+row.replace(match[0],match[0].replace(match[1],f"{float(match[1])*1.3:g}",1)))
                row=f'execute unless data storage {RUN} {{emergency_boss:1b}} run '+row
            rows.append(row)
        p.mc(type_,*rows)
    p.mc(F+"combat/boss_knight",*p.read(F+"combat/boss_knight"),
         f'execute if data storage {RUN} {{emergency_boss:1b}} as @e[tag=sd.kn.body,distance=0..] run attribute @s minecraft:attack_damage modifier add fallennav:emergency_boss 0.3 add_multiplied_total')


def build(source, output):
    from dream_astral_health import stage
    from dream_room_exit import stage as room_exit
    p=ItemOverlay(output,source)
    p.packs=sorted((path for path in source.iterdir() if path.is_dir() and path.name!=PACK),reverse=True)
    p.asset("pack.mcmeta",j({"pack":{"pack_format":71,"description":"坠梦 · 层主传送与星盘"}}))
    route(p)
    stage(p)
    room_exit(p)


if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("--source",type=Path,default=WORLD/"datapacks")
    cli.add_argument("--output",type=Path,required=True)
    args=cli.parse_args()
    build(args.source,args.output)

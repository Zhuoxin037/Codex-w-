"""Let the reversed Death mark finish its lifetime after a combat win."""
from argparse import ArgumentParser
from pathlib import Path

from dream_items import ItemOverlay, j
from migrate_world_resources import WORLD


PACK = "zzzzzzzzzzzzzzzzzzzzz_fallendream_death_pickup"
T = "fallentarot:"
A = T+"arc/"
R = "fallenrepair:death/"
F = "sweetdream_floor:"
N = "fallendeath:"
DIMS = ("sweetdream:floor_1_forest", "sweetdream:floor_2_trial")
DEATH = "if score #card ft.math matches 15 if score #reverse ft.math matches 1"
MARK = "type=minecraft:marker,tag=ft.pickup"
LINGERING = f"@e[{MARK},tag=fd.death_after,distance=0..]"
PLAYER = ("tag=sd.floor_run,tag=zx.rg_active,tag=!sd.rejoin_pending,tag=!fd.death_ready,"
          "gamemode=!creative,gamemode=!spectator,scores={sd.floor_death=0},"
          "distance=..1.75,sort=nearest,limit=1")


def build(output, source):
    p = ItemOverlay(output, source)
    p.packs = sorted((path for path in source.iterdir() if path.is_dir() and path.name != PACK), reverse=True)
    p.asset("pack.mcmeta", j({"pack":{"pack_format":71,"description":"坠梦 · 镰痕拾取修复"}}))

    p.around(F+"combat/win", T+"combat/clear",
             f"execute {DEATH} if score #armed ft.math matches 1 run function {N}preserve")
    p.mc(N+"preserve",
         f"execute as @e[type=minecraft:marker,tag=ft.watch,distance=0..] at @s run function {A}watch/update with entity @s data",
         f"tag @e[{MARK},scores={{ft.flag=1}},distance=0..] add fd.death_after",
         f"tag {LINGERING} remove ft.field")
    p.around(T+"dimension", T+"combat/clear",
             f"execute {DEATH} as {LINGERING} at @s run function {A}token/tick",
             f"execute unless score #card ft.math matches 15 if entity {LINGERING} run kill {LINGERING}",
             f"execute unless score #reverse ft.math matches 1 if entity {LINGERING} run kill {LINGERING}")

    path = R+"pickup"
    rows = p.read(path)
    player_index = next(i for i, row in enumerate(rows) if "@a[" in row)
    rows[player_index:player_index+1] = [
        f"execute if entity @a[{PLAYER}] run return run function {R}picked {{actor:\"@a[{PLAYER}]\"}}"
    ]
    p.mc(path, *rows)
    p.mc(R+"picked", "tag @s remove ft.pickup",
         f"$execute as $(actor) run function {N}claim",
         "playsound minecraft:entity.experience_orb.pickup master @a[distance=..20] ~ ~ ~ .7 .74",
         "kill @s")
    p.mc(N+"claim", "scoreboard players set @s ft.token 1",
         f"execute unless entity @s[type=minecraft:player] at @s run return run function {N}enemy_claim with storage {F}run encounter",
         "tag @s add fd.death_ready",
         'tellraw @s {text:"已拾取镰痕",color:"light_purple"}')
    audience = ("tag=sd.floor_run,tag=zx.rg_active,tag=!sd.rejoin_pending,distance=0..,"
                "scores={zx.rg_room=$(cell),sd.floor_death=0}")
    p.mc(N+"enemy_claim",
         f'$tellraw @a[{audience}] [{{selector:"@s",color:"light_purple"}},{{text:" 拾取了镰痕。",color:"gray"}}]',
         'execute anchored eyes positioned ^ ^ ^ run particle minecraft:dust{color:[0.76,0.55,1.0],scale:1.25} ~ ~0.15 ~ .28 .22 .28 0 22 force @a[distance=..24]')
    path = A+"token/tick"
    p.around(path, R+"pickup",
             'execute if score @s ft.flag matches 1 run particle minecraft:end_rod ~ ~.62 ~ .11 .23 .11 .01 2 force @a[distance=..22]')
    p.around(A+"join", A+"sample_position",
             f"execute {DEATH} if entity @s[type=minecraft:player,tag=fd.death_ready] run scoreboard players set @s ft.token 1",
             after=True)
    for name in (A+"death/hit", R+"burst"):
        p.around(name,"scoreboard players set @s ft.token 0","tag @s remove fd.death_ready",after=True)
    p.around(T+"tick",T+"idle",
             "tag @a[tag=fd.death_ready,tag=!sd.floor_run] remove fd.death_ready")
    p.mc(N+"reset", "tag @a[tag=fd.death_ready] remove fd.death_ready",
         *(f"execute in {dim} if entity {LINGERING} run kill {LINGERING}" for dim in DIMS))
    for name in (T+"choose_floor",T+"set_card"):
        p.mc(name,f"function {N}reset",*p.read(name))


if __name__ == "__main__":
    ap=ArgumentParser(description=__doc__)
    ap.add_argument("--source",type=Path,default=WORLD/"datapacks")
    ap.add_argument("--output",type=Path,required=True)
    args=ap.parse_args()
    build(args.output,args.source)

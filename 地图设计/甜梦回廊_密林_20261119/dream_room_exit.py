"""Confirm room travel before discarding loose equipment in its origin."""

from dream_items import ACTIVE, F, PARTY, RUN, j


N = "fallennav:exit/"
R = "fallenroute:floor/"
GRAPH = "zx:rogue"
STATE = "fallennav:departure"
INPUT = "fnv.exit"
PENDING = "fnv.pending"
MATH = "fnv.math"
LOOSE = "@e[type=minecraft:item,tag=fnv.exit_gear,distance=0..]"
REPLAY = "fnv.exit_replay"


def check(route, cell, team):
    args = f'{{route:"{route}",cell:{cell},team:{int(team)}}}'
    return f'store result score #exit_guard {MATH} run function {N}check {args}'


def guard(route, cell=-1, team=False):
    prefix = "$" if "$" in str(cell) else ""
    return f'{prefix}execute {check(route, cell, team)}', f'execute if score #exit_guard {MATH} matches 1 run return 0'


def stage(p):
    def mc(path, *rows):
        p.mc(N + path, *rows)

    p.asset("data/minecraft/tags/function/tick.json", j({"values": [N + "tick"]}))
    p.mc("fallennav:load", "scoreboard objectives add fnv.math dummy",
         f"scoreboard objectives add {INPUT} trigger", f"scoreboard objectives add {PENDING} dummy",
         f"scoreboard players add #exit_id {MATH} 0",
         f"data modify storage {STATE} pending set value {{}}",
         f"scoreboard players reset * {PENDING}",
         f"tag @a remove {REPLAY}")
    mc("tick", *(f"execute as @a[scores={{{INPUT}={values}}}] at @s run function {N}reply"
                 for values in ("1..", "..-1")))

    mc("check", f"execute if entity @s[tag={REPLAY}] run return 0",
       f"execute unless entity @s[{ACTIVE}] run return 0",
       "execute unless dimension sweetdream:floor_1_forest unless dimension sweetdream:floor_2_trial run return 0",
       f'$data modify storage {STATE} request set value {{route:"$(route)",cell:$(cell),team:$(team),room:-1,mirror:0,floor:1}}',
       f"function {N}scope",
       f"execute unless entity {LOOSE} run return 0",
       f"tag {LOOSE} remove fnv.exit_gear",
       f"execute store result storage {STATE} request.room int 1 run scoreboard players get @s zx.rg_room",
       f"execute if entity @s[tag=sd.floor_mirror] store result storage {STATE} request.mirror int 1 run scoreboard players get @s sd.mirror_side",
       f"execute store result storage {STATE} request.floor int 1 run data get storage {RUN} floor",
       f"execute store result storage {STATE} request.serial int 1 run scoreboard players get #serial sd.floor",
       f"execute store result storage {STATE} request.phase int 1 run scoreboard players get #phase sd.floor",
       f"execute if score @s {PENDING} matches 1.. run function {N}bind",
       f"scoreboard players set #exit_same {MATH} 0",
       f"execute if score @s {PENDING} matches 1.. store result score #exit_same {MATH} run function {N}same with storage {STATE} ticket",
       f"execute if score #exit_same {MATH} matches 1 run return 1",
       f"function {N}clear",
       f"scoreboard players add #exit_id {MATH} 1",
       f"scoreboard players operation @s {PENDING} = #exit_id {MATH}",
       f"function {N}bind",
       f"function {N}prompt with storage {STATE} ticket",
       "return 1")
    mc("bind", f"execute store result storage {STATE} ticket.id int 1 run scoreboard players get @s {PENDING}")
    mc("same", f'$execute unless data storage {STATE} pending."$(id)" run return 0',
       f'$data modify storage {STATE} previous set from storage {STATE} pending."$(id)"',
       f'execute store success score #exit_changed {MATH} run data modify storage {STATE} previous set from storage {STATE} request',
       f"execute if score #exit_changed {MATH} matches 0 run return 1", "return 0")
    buttons = [
        {"text": "离开后，地上的装备会全部销毁。  ", "color": "gold"},
        {"text": "[确认离开]", "color": "red", "click_event": {"action": "run_command", "command": f"/trigger {INPUT} set $(id)"}},
        {"text": "  "},
        {"text": "[留下]", "color": "gray", "click_event": {"action": "run_command", "command": f"/trigger {INPUT} set -$(id)"}},
    ]
    mc("prompt", f'$data modify storage {STATE} pending."$(id)" set from storage {STATE} request',
       f"scoreboard players enable @s {INPUT}",
       f'$execute if data storage {STATE} request{{team:1}} run return run tellraw @s {j([{"text":"队伍即将离开的房间有掉落装备。","color":"yellow"}, *buttons])}',
       f'$tellraw @s {j([{"text":"这间房还有掉落装备。","color":"yellow"}, *buttons])}')
    mc("clear", f"execute unless score @s {PENDING} matches 1.. run return 0",
       f"function {N}bind", f"function {N}clear_record with storage {STATE} ticket",
       f"scoreboard players reset @s {PENDING}", f"scoreboard players reset @s {INPUT}")
    mc("clear_record", f'$data remove storage {STATE} pending."$(id)"')
    mc("reply", f"scoreboard players operation #exit_reply {MATH} = @s {INPUT}",
       f"scoreboard players set @s {INPUT} 0",
       f"execute unless score @s {PENDING} matches 1.. run return 0",
       f"scoreboard players enable @s {INPUT}",
       f"scoreboard players set #exit_negative {MATH} 0",
       f"scoreboard players operation #exit_negative {MATH} -= @s {PENDING}",
       f"execute if score #exit_reply {MATH} = #exit_negative {MATH} run return run function {N}clear",
       f"execute unless score #exit_reply {MATH} = @s {PENDING} run return 0",
       f"function {N}bind", f"function {N}confirm with storage {STATE} ticket")
    mc("confirm", f'$execute unless data storage {STATE} pending."$(id)" run return run function {N}clear',
       f'$data modify storage {STATE} request set from storage {STATE} pending."$(id)"',
       f"function {N}clear", f"function {N}resume with storage {STATE} request")
    mc("resume", f"execute unless entity @s[{ACTIVE}] run return 0",
       f'execute if data storage {RUN} {{floor:2}} unless dimension sweetdream:floor_2_trial run return 0',
       f'execute unless data storage {RUN} {{floor:2}} unless dimension sweetdream:floor_1_forest run return 0',
       f'$execute unless data storage {RUN} {{floor:$(floor)}} run return 0',
       '$execute unless score #serial sd.floor matches $(serial) run return 0',
       '$execute unless score #phase sd.floor matches $(phase) run return 0',
       '$execute unless score @s zx.rg_room matches $(room) run return 0',
       '$execute if entity @s[tag=sd.floor_mirror] unless score @s sd.mirror_side matches $(mirror) run return 0',
       f'execute unless entity @s[tag=sd.floor_mirror] unless data storage {STATE} request{{mirror:0}} run return 0',
       f"function {N}scope",
       f"tag @s add {REPLAY}",
       f'$execute store result score #exit_moved {MATH} run function {N}resume/$(route) {{cell:$(cell)}}',
       f"tag @s remove {REPLAY}",
       f"execute if score #exit_moved {MATH} matches 1 run kill {LOOSE}",
       f"tag {LOOSE} remove fnv.exit_gear")

    mc("scope", f"tag {LOOSE} remove fnv.exit_gear",
       f'execute if data storage {STATE} request{{team:1}} as {PARTY} at @s run function {N}scan_team with storage {STATE} request',
       f'execute unless data storage {STATE} request{{team:1}} run function {N}scan')
    mc("scan_team", f'$execute if data storage {STATE} request{{route:"boss"}} if entity @s[tag=!sd.floor_mirror] if score @s zx.rg_room matches $(cell) run return 0',
       f"function {N}scan")
    mc("scan", f'execute if entity @s[tag=sd.floor_mirror] run return run function {N}mirror_box',
       f"execute store result storage {STATE} origin.cell int 1 run scoreboard players get @s zx.rg_room",
       f"execute if score @s zx.rg_room matches 0..24 run function {N}cell_box with storage {STATE} origin")
    mc("cell_box", f'$execute if data storage {GRAPH} floor.cells[{{cell:$(cell),present:1b}}] run function {N}room_box with storage {GRAPH} floor.cells[$(cell)]')
    mc("room_box", f'$execute positioned $(x) 76 $(z) positioned ~-$(radius) ~ ~-$(radius) run function {N}width {{radius:$(radius)}}')
    mc("width", f'$scoreboard players set #exit_width {MATH} $(radius)',
       f"scoreboard players operation #exit_width {MATH} += #exit_width {MATH}",
       f"execute store result storage {STATE} box.width int 1 run scoreboard players get #exit_width {MATH}",
       f"function {N}mark with storage {STATE} box")
    mc("mirror_box", *(f"execute if score @s sd.mirror_side matches {i} if data storage {RUN} mirror.{side}.x run function {N}annex with storage {RUN} mirror.{side}"
                       for i, side in enumerate("ab", 1)))
    mc("annex", f'$execute positioned $(x) 112 $(z) positioned ~3 ~ ~3 run function {N}mark {{width:10}}')
    mc("mark", f'$execute as @e[type=minecraft:item,tag=!fnv.exit_gear,dx=$(width),dy=30,dz=$(width)] if function {F}gear/is_equipment run tag @s add fnv.exit_gear')

    travel(p, mc)
    special(p, mc)


def travel(p, mc):
    p.packs.insert(0, p.root)
    for path, route, marker in ((R + "travel", "map", "store result score #paid"),
                                (F + "routes/travel", "door", "store result score #road_paid")):
        p.around(path, marker, *guard(route, "$(cell)"))
    p.around("fallennav:boss/warp", "emergency_boss set value", *guard("boss", "$(cell)", team=True))
    p.packs.pop(0)
    mc("resume/map", f"execute unless function {R}available run return 0",
       f'$execute unless data storage {GRAPH} floor.cells[{{cell:$(cell),present:1b}}] run return 0',
       f"function {R}reachable",
       '$execute unless score #r$(cell) rgp.sys matches 1 unless score #a$(cell) rgp.sys matches 1 run return 0',
       f'$function {R}travel {{cell:$(cell)}}',
       '$execute if score @s zx.rg_room matches $(cell) run return 1', "return 0")
    mc("resume/door", f"execute unless function {R}available run return 0",
       f"function {R}reachable",
       '$execute unless score #a$(cell) rgp.sys matches 1 run return 0',
       f'$function {F}routes/travel {{cell:$(cell)}}',
       f'$execute if score @s zx.rg_room matches $(cell) run return run function {F}routes/portal/arrived', "return 0")
    mc("resume/boss", f"return run function {F}run/boss_shortcut")
    p.around(F + "room/land", "tp @s", f'$execute unless score @s zx.rg_room matches $(cell) run function {N}clear')


def special(p, mc):
    for side, cell in enumerate("ab", 1):
        p.around(F + "junction/go_" + cell, f'unless data storage {RUN} mirror.{cell}.cell run return 0',
                 *guard("mirror", side), after=True)
    mc("resume/mirror", "execute if data storage sweetdream_floor:run encounter run return 0",
       'execute if entity @s[tag=!sd.floor_mirror] unless entity @e[type=minecraft:interaction,tag=sd.mirror_host,distance=..6] run return 0',
       f'$function {N}mirror_side {{side:$(cell)}}',
       '$execute if entity @s[tag=sd.floor_mirror] if score @s sd.mirror_side matches $(cell) run return 1', "return 0")
    mc("mirror_side", f'$scoreboard players set #exit_side {MATH} $(side)',
       f'execute if score #exit_side {MATH} matches 1 run return run function {F}junction/go_a',
       f'execute if score #exit_side {MATH} matches 2 run function {F}junction/go_b')
    p.around(F + "junction/land_mirror", "run tp", f"function {N}clear")
    p.around(F + "junction/exit_to", "store result score #mirror_exit_paid", *guard("mirror_exit", "$(cell)"))
    mc("resume/mirror_exit", "execute unless entity @s[tag=sd.floor_mirror] run return 0",
       f"function {F}junction/mirror_exit",
       '$execute unless entity @s[tag=sd.floor_mirror] if score @s zx.rg_room matches $(cell) run return 1', "return 0")
    p.around(F + "next/start", "function sweetdream_floor:next/snapshot", *guard("next", team=True))
    mc("resume/next", f"function {F}next/start", "execute if score #phase sd.floor matches 6 run return 1", "return 0")
    p.around(F + "lobby/back", "function sweetdream_floor:run/exit", *guard("lobby"))
    mc("resume/lobby", f"function {F}lobby/back", "execute unless entity @s[tag=sd.floor_run] run return 1", "return 0")

    p.around(F + "room/event/map_return", "function sweetdream_floor:room/event/accept", *guard("event", "$(cell)"))
    mc("resume/event", f'$execute unless data storage {RUN} map_targets[{{cell:$(cell)}}] run return 0',
       f'$execute store result score #exit_landing {MATH} run function {R}can_land with storage {GRAPH} floor.cells[$(cell)]',
       f'execute unless score #exit_landing {MATH} matches 1 run return 0',
       f'$function {F}room/event/map_return with storage {GRAPH} floor.cells[$(cell)]',
       '$execute if score @s zx.rg_room matches $(cell) run return 1', "return 0")

    burrow = "fallenitem:burrow/"
    p.around(burrow + "visit", "run function fallenitem:burrow/retreat",
             f'scoreboard players set #exit_guard {MATH} 0',
             *(f'$execute unless score @s zx.rg_room matches $(cell) if score #phase sd.floor matches {phase} {check("burrow", "$(id)", team=(phase == 2))}'
               for phase in (1, 2)),
             f'execute if score #exit_guard {MATH} matches 1 run return 0')
    mc("resume/burrow", 'execute unless data storage fallenitem:burrow holes[1] run return 0',
       f'$execute if data storage fallenitem:burrow holes[0]{{id:$(cell)}} run return run function {N}burrow_hole with storage fallenitem:burrow holes[0]',
       f'$execute if data storage fallenitem:burrow holes[1]{{id:$(cell)}} run return run function {N}burrow_hole with storage fallenitem:burrow holes[1]', "return 0")
    mc("burrow_hole", f'$function {burrow}visit {{id:$(id),cell:$(cell),x:$(x),y:$(y),z:$(z)}}',
       '$execute if score @s zx.rg_room matches $(cell) run return 1', "return 0")

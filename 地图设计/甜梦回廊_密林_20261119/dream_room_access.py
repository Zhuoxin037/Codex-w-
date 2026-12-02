"""Explain a blocked room action and let the player store their chosen armor."""

from dream_items import j


N = "fallenservice:"
F = "sweetdream_floor:"
RUN = F + "run"
CHECK = "fallenfeedback:armor/"
STORE = 3200
REQUESTER = "fsrv.armor_request"
PARTICIPANT = "tag=sd.floor_run,tag=zx.rg_active,tag=!sd.rejoin_pending,gamemode=!spectator,distance=0..,scores={sd.floor_death=0}"


def access(p):
    warning = [
        {"text":"背包盔甲 ","color":"yellow"},
        {"score":{"name":"#carried_armor","objective":"fnv.math"},"color":"gold"},
        {"text":"/4。手持一件盔甲后点击 ","color":"yellow"},
        {"text":"[寄存主手盔甲]","color":"green","click_event":{
            "action":"run_command","command":f"/trigger sd.floor_cmd set {STORE}"}},
    ]
    p.mc(CHECK+"check", f"function {CHECK}count",
         "execute unless score #carried_armor fnv.math matches 5.. run return 0",
         "tellraw @s " + j(warning), "return 1")

    p.mc(CHECK+"team",
         "scoreboard players set #armor_over fnv.math 0",
         f"tag @s add {REQUESTER}",
         f"execute as @a[{PARTICIPANT}] if function {CHECK}check run function {N}armor/team_blocked",
         f"tag @s remove {REQUESTER}",
         "execute if score #armor_over fnv.math matches 1 run return 1", "return 0")
    p.mc(N+"armor/team_blocked",
         "scoreboard players set #armor_over fnv.math 1",
         f'execute unless entity @s[tag={REQUESTER}] run tellraw @a[tag={REQUESTER},distance=0..] '
         '[{selector:"@s",color:"gold"},{text:" 的背包盔甲超出上限。",color:"yellow"}]')

    route = F + "run/route"
    p.around(route, "execute unless score #phase sd.floor matches 1 run return 0",
             f"execute if score #input sd.floor matches {STORE} run return run function {N}armor/store")
    p.mc(N+"armor/store",
         f"execute unless function {F}wardrobe/allowed run return 0",
         f"function {CHECK}count",
         "execute unless score #carried_armor fnv.math matches 5.. run return 0",
         f"execute unless items entity @s weapon.mainhand #fallenfeedback:carried_armor "
         'unless items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["armor"]}] '
         'run return run tellraw @s {text:"请先将要寄存的盔甲拿在主手。",color:"yellow"}',
         f"execute unless items entity @s enderchest.2 * run return run function {N}armor/put {{slot:2}}",
         f"execute unless items entity @s enderchest.3 * run return run function {N}armor/put {{slot:3}}",
         'tellraw @s {text:"盔甲寄存已满。可穿戴一件，或腾出一个寄存位。",color:"yellow"}')
    p.mc(N+"armor/put",
         f"$function {F}wardrobe/put {{slot:$(slot),kind:2}}",
         "execute unless items entity @s weapon.mainhand * run tellraw @s {text:\"已寄存盔甲。\",color:\"green\"}")

    # /trigger requests can reach the server from a spectator or an old
    # chat button. Keep the existing validation and identify the issue.
    path = F + "room/select_go"
    lines = p.read(path)
    for i, line in enumerate(lines):
        if line.startswith("$execute positioned $(minx)") and line.endswith("run return 0"):
            lines[i] = line[:-1] + 'run tellraw @s {text:"请在房间内选择。",color:"gray"}'
    p.mc(path,
         'execute if entity @s[gamemode=spectator] run return run tellraw @s {text:"切回冒险模式后再选择。",color:"gray"}',
         *lines)

    p.mc("fallennav:hud/thp",
         'data modify storage zx:look xline append value {text:"  临生 ",color:"gold",extra:[{score:{name:"@s",objective:"fnv.math"}}]}')

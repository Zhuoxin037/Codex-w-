"""Compose the existing item handlers for Void without copying their rules."""
from dream_items import M, N


def stage_void(p, action, second):
    action("void",
           f"function {N}void/use with storage fallenitem:work work_item",
           f"execute unless score #void_did {M} matches 1 run return 0")
    second("void", f"function {N}void/passives with storage fallenitem:work work_item")
    p.item("void/use",
           f"scoreboard players set #void_did {M} 0",
           f"scoreboard players operation #void_room {M} = @s zx.rg_room",
           "$data modify storage fallenitem:work void.id set value $(id)",
           f'$execute unless data storage fallenitem:items i$(id).absorbed run data modify storage fallenitem:items i$(id).absorbed set value []',
           f"execute as @e[type=minecraft:interaction,tag=fi.button,distance=..64,scores={{fi.instance=1..}}] if score @s fi.room = #void_room {M} at @s run function {N}void/take",
           "$data modify storage fallenitem:work void_queue set from storage fallenitem:items i$(id).absorbed",
           f"execute if data storage fallenitem:work void_queue[0] run function {N}void/active_next")
    p.item("void/take",
           "execute store result storage fallenitem:work void.source int 1 run scoreboard players get @s fi.instance",
           f"function {N}void/append with storage fallenitem:work void",
           f"execute if entity @s[tag=fi.fixed] run return run function {N}pedestal/empty",
           "kill @e[tag=fi.stand,distance=..0.55]")
    p.item("void/append",
           '$execute if data storage fallenitem:items i$(source){type:"void"} run data modify storage fallenitem:items i$(id).absorbed append from storage fallenitem:items i$(source).absorbed[]',
           '$execute unless data storage fallenitem:items i$(source){type:"void"} run data modify storage fallenitem:items i$(id).absorbed append value {id:$(source)}',
           f"scoreboard players set #void_did {M} 1")
    p.item("void/active_next",
           "data modify storage fallenitem:work void_next set from storage fallenitem:work void_queue[0]",
           "data remove storage fallenitem:work void_queue[0]",
           f"function {N}void/copy_active with storage fallenitem:work void_next",
           f"execute if data storage fallenitem:work void_queue[0] run function {N}void/active_next")
    p.item("void/copy_active",
           '$data modify storage fallenitem:work work_item set from storage fallenitem:items i$(id)',
           '$execute store result score #charge fi.math run scoreboard players get #i$(id) fi.charge',
           f"function {N}void/do_active with storage fallenitem:work work_item")
    p.item("void/do_active",
           f"$execute if function {N}effect/$(type)/active run scoreboard players set #void_did {M} 1")
    p.item("void/passives",
           '$execute unless data storage fallenitem:items i$(id).absorbed[0] run return 0',
           '$data modify storage fallenitem:work void_passive set from storage fallenitem:items i$(id).absorbed',
           f"function {N}void/passive_next")
    p.item("void/passive_next",
           "data modify storage fallenitem:work void_next set from storage fallenitem:work void_passive[0]",
           "data remove storage fallenitem:work void_passive[0]",
           f"function {N}passive/second with storage fallenitem:work void_next",
           f"execute if data storage fallenitem:work void_passive[0] run function {N}void/passive_next")

"""A pair of reusable burrows in the rooms of the current floor."""
from dream_items import ACTIVE, F, M, N, PARTY, RUN


def stage_shovel(p, action, second):
    second("shovel")
    action("shovel",
           "execute unless score #phase sd.floor matches 1..2 run return 0",
           "execute unless score @s zx.rg_room matches 0..24 run return 0",
           "execute unless data entity @s {OnGround:1b} run return 0",
           "execute if data storage fallenitem:burrow holes[1] run return 0",
           f"return run execute align xz positioned ~0.5 ~ ~0.5 if block ~ ~ ~ #{F}room_air if block ~ ~1 ~ #{F}room_air unless block ~ ~-1 ~ #{F}room_air unless entity @e[tag=fi.burrow_button,distance=..2] run function {N}burrow/create")
    p.item("burrow/create",
           f"scoreboard players operation #burrow_room {M} = @s zx.rg_room",
           "execute summon minecraft:interaction run function fallenitem:burrow/mark",
           'summon minecraft:block_display ~-0.49 ~0.01 ~-0.49 {Tags:["fi.burrow"],block_state:{Name:"minecraft:black_concrete"},transformation:{translation:[0f,0f,0f],scale:[0.98f,0.04f,0.98f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}',
           'summon minecraft:block_display ~-0.5 ~ ~-0.5 {Tags:["fi.burrow"],block_state:{Name:"minecraft:rooted_dirt"},transformation:{translation:[0f,0f,0f],scale:[1f,0.025f,1f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}',
           "particle minecraft:poof ~ ~0.15 ~ .24 .1 .24 .06 9 normal",
           "playsound minecraft:block.gravel.break block @s ~ ~ ~ 0.85 0.85",
           "return 1")
    p.item("burrow/mark",
           'data merge entity @s {width:1.05f,height:0.7f,response:1b,Tags:["fi.burrow","fi.burrow_button"]}',
           f"scoreboard players add #burrow_serial {M} 1",
           f"scoreboard players operation @s fi.instance = #burrow_serial {M}",
           f"scoreboard players operation @s fi.room = #burrow_room {M}",
           'data modify storage fallenitem:burrow hole set value {id:0,cell:0,x:0.0d,y:0.0d,z:0.0d}',
           f"execute store result storage fallenitem:burrow hole.id int 1 run scoreboard players get #burrow_serial {M}",
           "execute store result storage fallenitem:burrow hole.cell int 1 run scoreboard players get @s fi.room",
           *(f"data modify storage fallenitem:burrow hole.{axis} set from entity @s Pos[{i}]" for i, axis in enumerate("xyz")),
           "data modify storage fallenitem:burrow holes append from storage fallenitem:burrow hole")
    p.advancement("burrow", "player_interacted_with_entity", {"entity": {
        "type": "minecraft:interaction", "nbt": '{Tags:["fi.burrow_button"]}'}}, "burrow/interact")
    p.item("burrow/interact",
           "advancement revoke @s only fallenitem:burrow",
           f"execute unless entity @s[{ACTIVE}] run return 0",
           "execute unless score #phase sd.floor matches 1..2 run return 0",
           "execute unless data storage fallenitem:burrow holes[1] run return 0",
           "data modify storage fallenitem:burrow click.uuid set from entity @s UUID",
           f"function {N}burrow/find with storage fallenitem:burrow click")
    p.item("burrow/find",
           '$execute store result score #hole fi.math run scoreboard players get @e[type=minecraft:interaction,tag=fi.burrow_button,distance=..4,sort=nearest,limit=1,nbt={interaction:{player:$(uuid)}}] fi.instance',
           '$data remove entity @e[type=minecraft:interaction,tag=fi.burrow_button,distance=..4,sort=nearest,limit=1,nbt={interaction:{player:$(uuid)}}] interaction',
           f"execute store result score #same {M} run data get storage fallenitem:burrow holes[0].id",
           f"execute if score #hole {M} = #same {M} run return run function {N}burrow/visit with storage fallenitem:burrow holes[1]",
           f"execute store result score #same {M} run data get storage fallenitem:burrow holes[1].id",
           f"execute if score #hole {M} = #same {M} run function {N}burrow/visit with storage fallenitem:burrow holes[0]")
    p.item("burrow/poll",
           "data modify storage fallenitem:burrow click.uuid set from entity @s interaction.player",
           f"function {N}burrow/poll_actor with storage fallenitem:burrow click",
           "data remove entity @s interaction")
    p.item("burrow/poll_actor",
           f'$execute as @a[{ACTIVE},distance=..4,nbt={{UUID:$(uuid)}},limit=1] at @s run function {N}burrow/interact')
    p.item("burrow/visit",
           f'$execute if score #phase sd.floor matches 2 unless score @s zx.rg_room matches $(cell) run function {N}burrow/retreat',
           f'$execute if entity @s[tag=fi.retreat] positioned $(x) $(y) $(z) run return run function {N}burrow/team {{cell:$(cell)}}',
           f'$execute positioned $(x) $(y) $(z) run return run function {F}room/land {{cell:$(cell)}}')
    p.item("burrow/retreat",
           f"execute as {PARTY} if score @s zx.job matches 4 if score @s zx.j_form matches 1 at @s run function fallendream:profession/twin/return",
           "function fallentarot:combat/clear",
           f"function {N}moon/clear",
           f"function {F}combat/clock/stop",
           "scoreboard players set #phase sd.floor 1",
           "scoreboard players set #door_closed sd.floor 0",
           f"execute if data storage {RUN} encounter run function {F}room/doors/update with storage {RUN} encounter",
           f"data remove storage {RUN} encounter",
           f"data remove storage {RUN} current",
           "kill @e[tag=sd.floor_enemy,distance=0..]",
           "kill @e[tag=sd.mob.prop,distance=0..]",
           "tag @s add fi.retreat")
    p.item("burrow/team",
           f"$execute as {PARTY} run function {F}room/land {{cell:$(cell)}}",
           "tag @s remove fi.retreat",
           "return 1")

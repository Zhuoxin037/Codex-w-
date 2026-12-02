execute if entity @s[tag=zx.cs_voice] run function fallendream:equipment/staff/chorus/voice_tick
execute if entity @s[tag=zx.cs_voice] run return 0
scoreboard players remove @s zx.j_life 1
particle minecraft:note ~ ~1 ~ .2 .35 .2 0 1 force
data modify storage zx:work ub set from entity @s data
function fallendream:lib/u_by
scoreboard players set #quiet zx.meta 0
execute as @a[tag=zx.ub,scores={zx.job=3},limit=1] if items entity @s armor.legs *[custom_data~{zx:["quiet_song"]}] run scoreboard players set #quiet zx.meta 1
execute if score #quiet zx.meta matches 0 run effect give @e[type=!#fallendream:no_damage,distance=..3] minecraft:slowness 1 2 true
execute if score #quiet zx.meta matches 0 as @a[tag=zx.ub,limit=1] if score @s zx.job matches 3 if items entity @s armor.chest *[custom_data~{zx:["inscription"]}] if score @s zx.b22_recend matches 1.. run function fallendream:batch22/inscription/slow
execute if score #quiet zx.meta matches 1 run function fallendream:batch22/quiet_song/tick
execute if score @s zx.j_life matches 0 run tag @s add zx.j_return
execute if entity @s[tag=zx.j_return] run function fallendream:profession/singer/return

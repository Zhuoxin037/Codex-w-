scoreboard players add @s zx.b22_pulse 1
execute unless score @s zx.b22_pulse matches 20.. run return 0
scoreboard players set @s zx.b22_pulse 0
scoreboard players set #cry_worn zx.meta 0
execute as @a[tag=zx.ub,limit=1] if score @s zx.job matches 3 if items entity @s armor.head *[custom_data~{zx:["outcry"]}] run scoreboard players set #cry_worn zx.meta 1
execute as @e[type=#fallendream:living,type=!minecraft:player,tag=!zx.j_body,tag=!zx.j_twin,distance=..3] if data entity @s Health run function fallendream:batch22/quiet_song/drain

data modify storage zx:work ub set from entity @s data
function fallendream:lib/u_by
execute as @a[tag=zx.ub,limit=1] if score @s zx.job matches 3 if items entity @s armor.chest *[custom_data~{zx:["inscription"]}] if score @s zx.b22_recend matches 1.. run function fallendream:batch22/inscription/replay

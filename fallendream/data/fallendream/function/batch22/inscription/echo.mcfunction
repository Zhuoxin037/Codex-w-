scoreboard players set #cry_worn zx.meta 0
execute if score @s zx.job matches 3 if items entity @s armor.head *[custom_data~{zx:["outcry"]}] run scoreboard players set #cry_worn zx.meta 1
execute if score @s zx.job matches 3 if items entity @s armor.legs *[custom_data~{zx:["quiet_song"]}] as @e[type=#fallendream:living,type=!minecraft:player,tag=!zx.j_body,tag=!zx.j_twin,distance=..3] if data entity @s Health run function fallendream:batch22/quiet_song/drain
execute if items entity @s armor.legs *[custom_data~{zx:["quiet_song"]}] run return 0
tag @e[type=#fallendream:living,type=!minecraft:player,tag=!zx.j_body,tag=!zx.j_twin,distance=..3] add zx.b22_echo
function fallendream:batch22/inscription/damage
tag @e[tag=zx.b22_echo,distance=..3] remove zx.b22_echo

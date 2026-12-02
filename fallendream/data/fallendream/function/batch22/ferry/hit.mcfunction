execute if entity @s[tag=zx.b22_ferry_hit] run return 0
function fallendream:profession/twin/locate
execute unless entity @e[type=minecraft:allay,tag=zx.j_shadow,distance=0..,limit=1] run return 0
tag @s add zx.b22_ferry_hit
function fallendream:lib/max_health_score
scoreboard players operation #cost zx.meta = #max_hp zx.meta
scoreboard players operation #cost zx.meta /= #j10 zx.meta
execute store result score #remaining zx.meta run data get entity @e[type=minecraft:allay,tag=zx.j_shadow,distance=0..,limit=1] Health 1000
scoreboard players operation #remaining zx.meta -= #cost zx.meta
execute store result entity @e[type=minecraft:allay,tag=zx.j_shadow,distance=0..,limit=1] Health float 0.001 run scoreboard players get #remaining zx.meta
scoreboard players operation #heal22 zx.meta = #cost zx.meta
function fallendream:batch22/heal_fraction
execute if score #remaining zx.meta matches ..0 run function fallendream:profession/twin/died

tag @s remove zx.b22_ferry_hit

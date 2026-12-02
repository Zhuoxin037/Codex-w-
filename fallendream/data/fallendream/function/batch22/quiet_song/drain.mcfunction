execute if entity @s[type=minecraft:player] run return 0
execute store result score #health zx.meta run data get entity @s Health 1000
execute store result score #drain zx.meta run attribute @s minecraft:max_health get 8
scoreboard players operation #health zx.meta -= #drain zx.meta
execute store result entity @s[type=!minecraft:player] Health float 0.001 run scoreboard players get #health zx.meta

execute if score #cry_worn zx.meta matches 1 if score #drain zx.meta matches 1.. run function fallendream:batch22/outcry/hit

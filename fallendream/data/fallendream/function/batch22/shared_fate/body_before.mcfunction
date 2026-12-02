scoreboard players set #bodycap22 zx.meta 0
function fallendream:lib/max_health_score
scoreboard players operation @s zx.b22_bodycap = #max_hp zx.meta
execute store result score @s zx.b22_bodyhp run data get entity @s Health 1000
execute if entity @s[tag=zx.heal_p] store result score @s zx.b22_bodyhp run attribute @s minecraft:max_health get 1000
execute if score @s zx.j_form matches 1 run function fallendream:profession/twin/locate
execute if score @s zx.j_form matches 1 at @e[tag=zx.j_anchor,limit=1] store result score @s zx.b22_bodyhp run data get entity @e[tag=zx.j_anchor,limit=1] Health 1000
execute if score @s zx.j_form matches 1 as @e[tag=zx.j_anchor,limit=1] store result score #bodycap22 zx.meta run attribute @s minecraft:max_health get 1000
execute if score @s zx.j_form matches 1 run scoreboard players operation @s zx.b22_bodycap = #bodycap22 zx.meta

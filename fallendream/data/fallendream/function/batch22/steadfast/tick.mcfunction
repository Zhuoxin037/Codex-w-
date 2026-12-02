scoreboard players add @s zx.b22_low 0
function fallendream:lib/max_health_score
execute store result score #current zx.meta run data get entity @s Health 1000
scoreboard players operation #max_hp zx.meta /= #j5 zx.meta
execute if score #current zx.meta <= #max_hp zx.meta unless score @s zx.b22_low matches 160 run scoreboard players add @s zx.b22_low 1
execute if score #current zx.meta > #max_hp zx.meta run scoreboard players set @s zx.b22_low 0
execute unless score @s zx.b22_hurtend > #now manacore.meta run scoreboard players set @s zx.b22_hits 0
execute unless score @s zx.b22_hits matches 1.. run return 0
# "恢复速度 -1 秒" = 下一次额外回魔提前 1 秒（仅一次，不再按层数叠加）
# 层数只决定"能提前几次"，每次回魔消耗 1 层（见 regen.mcfunction）
scoreboard players operation #interval22 zx.meta = #interval manacore.meta
scoreboard players remove #interval22 zx.meta 20
execute if score #interval22 zx.meta matches ..0 run scoreboard players set #interval22 zx.meta 1
scoreboard players add @s zx.b22_regtick 1
execute if score @s zx.b22_regtick >= #interval22 zx.meta run function fallendream:batch22/steadfast/regen

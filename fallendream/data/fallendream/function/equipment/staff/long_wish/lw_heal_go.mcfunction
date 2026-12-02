# @s = 领域主人(玩家)。2% 最大生命向上取整到整点 —— lib/heal 只收整点。
# 例 20 点上限 -> 0.4 点 -> 回 1 点; 100 点上限 -> 2 点。
execute store result score #lw_hp zx.meta run attribute @s minecraft:max_health get 1000
scoreboard players operation #lw_hp zx.meta *= #2 zx.meta
scoreboard players operation #lw_hp zx.meta /= #100 zx.meta
scoreboard players add #lw_hp zx.meta 999
scoreboard players operation #heal_pt zx.meta = #lw_hp zx.meta
scoreboard players operation #heal_pt zx.meta /= #1000 zx.meta
function fallendream:lib/heal

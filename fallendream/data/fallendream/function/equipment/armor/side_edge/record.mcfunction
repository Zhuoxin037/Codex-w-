# ============================================================
# fallendream:equipment/armor/side_edge/record —— 狂徒自伤后记录准星位置的生物
# ------------------------------------------------------------
# 【谁调用它】profession/berserker/self_damage（职业自伤结算之后）  【执行者】玩家
# 【文案】"触发职业自伤后，记录自身准星位置的生物 4 秒。"
# 【怎么找】沿视线每 1 格采样一次(2~16 格), 首个落进 1.2 格内的生物就是它;
#   找到就停(return)。不用射线求交是因为原版没有射线 API。
# 【记录】打 zx.sde_rec 标签 + 在它身上写到期刻 zx.sde_e（绝对 tick, 不用每刻递减）。
# ============================================================

tag @e[tag=zx.sde_rec] remove zx.sde_rec

execute anchored eyes positioned ^ ^ ^2 run function fallendream:equipment/armor/side_edge/ray
execute if entity @e[tag=zx.sde_rec,limit=1] run return 0
execute anchored eyes positioned ^ ^ ^3 run function fallendream:equipment/armor/side_edge/ray
execute if entity @e[tag=zx.sde_rec,limit=1] run return 0
execute anchored eyes positioned ^ ^ ^4 run function fallendream:equipment/armor/side_edge/ray
execute if entity @e[tag=zx.sde_rec,limit=1] run return 0
execute anchored eyes positioned ^ ^ ^5 run function fallendream:equipment/armor/side_edge/ray
execute if entity @e[tag=zx.sde_rec,limit=1] run return 0
execute anchored eyes positioned ^ ^ ^6 run function fallendream:equipment/armor/side_edge/ray
execute if entity @e[tag=zx.sde_rec,limit=1] run return 0
execute anchored eyes positioned ^ ^ ^7 run function fallendream:equipment/armor/side_edge/ray
execute if entity @e[tag=zx.sde_rec,limit=1] run return 0
execute anchored eyes positioned ^ ^ ^8 run function fallendream:equipment/armor/side_edge/ray
execute if entity @e[tag=zx.sde_rec,limit=1] run return 0
execute anchored eyes positioned ^ ^ ^9 run function fallendream:equipment/armor/side_edge/ray
execute if entity @e[tag=zx.sde_rec,limit=1] run return 0
execute anchored eyes positioned ^ ^ ^10 run function fallendream:equipment/armor/side_edge/ray
execute if entity @e[tag=zx.sde_rec,limit=1] run return 0
execute anchored eyes positioned ^ ^ ^12 run function fallendream:equipment/armor/side_edge/ray
execute if entity @e[tag=zx.sde_rec,limit=1] run return 0
execute anchored eyes positioned ^ ^ ^14 run function fallendream:equipment/armor/side_edge/ray
execute if entity @e[tag=zx.sde_rec,limit=1] run return 0
execute anchored eyes positioned ^ ^ ^16 run function fallendream:equipment/armor/side_edge/ray

execute unless entity @e[tag=zx.sde_rec,limit=1] run tellraw @s {"text":"侧锋：准星前方没有生物。","color":"gray"}
scoreboard players operation @e[tag=zx.sde_rec] zx.sde_e = #now manacore.meta
scoreboard players add @e[tag=zx.sde_rec] zx.sde_e 80

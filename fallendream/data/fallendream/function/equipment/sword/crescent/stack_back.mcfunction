# ============================================================
# fallendream:equipment/sword/crescent/stack_back —— 超限·缺月: 某一层到期，退还 10 点
# ------------------------------------------------------------
# 【入参】#crs_slot zx.meta = 槽号 1..10(由 stack_tick 设好再调)
# 【执行者】玩家
# 【为什么不用宏】`zx.cr_s$(n)` 这种"宏拼计分项名"会被静态检查当成一个叫
#   `zx.cr_s` 的计分项(它没注册过), 而且宏拼名字本来就容易漏改; 10 条显式更稳。
# ============================================================

scoreboard players set #crs_zero zx.meta 0
execute if score #crs_slot zx.meta matches 1 run scoreboard players operation @s zx.cr_s1 = #crs_zero zx.meta
execute if score #crs_slot zx.meta matches 2 run scoreboard players operation @s zx.cr_s2 = #crs_zero zx.meta
execute if score #crs_slot zx.meta matches 3 run scoreboard players operation @s zx.cr_s3 = #crs_zero zx.meta
execute if score #crs_slot zx.meta matches 4 run scoreboard players operation @s zx.cr_s4 = #crs_zero zx.meta
execute if score #crs_slot zx.meta matches 5 run scoreboard players operation @s zx.cr_s5 = #crs_zero zx.meta
execute if score #crs_slot zx.meta matches 6 run scoreboard players operation @s zx.cr_s6 = #crs_zero zx.meta
execute if score #crs_slot zx.meta matches 7 run scoreboard players operation @s zx.cr_s7 = #crs_zero zx.meta
execute if score #crs_slot zx.meta matches 8 run scoreboard players operation @s zx.cr_s8 = #crs_zero zx.meta
execute if score #crs_slot zx.meta matches 9 run scoreboard players operation @s zx.cr_s9 = #crs_zero zx.meta
execute if score #crs_slot zx.meta matches 10 run scoreboard players operation @s zx.cr_s10 = #crs_zero zx.meta

function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0
data modify storage manacore:in arg set value {uuid:"",key:"max_mana",value:-10.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/stats/add
scoreboard players remove @s zx.cr_st 1

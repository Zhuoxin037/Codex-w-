# ============================================================
# fallendream:equipment/sword/crescent/stack_add —— 超限·缺月: 最大魔力 +10 / 层(每层 10 秒)
# ------------------------------------------------------------
# 【谁调用它】pass3/victim_body 末尾(3 个以上技能在冷却时，每次普攻)
# 【原文】"之后使自身最大魔力值 +10 ，每层持续 10 秒。"
# 【为什么是 10 个槽而不是一个计时器】每一层是**独立**的 10 秒: 连打 5 下应该
#   第 1 层先掉、第 5 层后掉。用一个"总到期刻"会让先来的层被后面的续命，不符原文。
# 【槽怎么挑】按 s1..s10 顺序找第一个"到期刻 <= now"(空槽的分数是 0, 天然满足)。
# 【满 10 层】不再加(与"10 层"上限一致)。
# ============================================================

scoreboard players add @s zx.cr_st 0
execute if score @s zx.cr_st matches 10.. run return 0

scoreboard players set #crs_slot zx.meta 0
execute if score @s zx.cr_s1 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 1
execute if score #crs_slot zx.meta matches 0 if score @s zx.cr_s2 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 2
execute if score #crs_slot zx.meta matches 0 if score @s zx.cr_s3 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 3
execute if score #crs_slot zx.meta matches 0 if score @s zx.cr_s4 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 4
execute if score #crs_slot zx.meta matches 0 if score @s zx.cr_s5 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 5
execute if score #crs_slot zx.meta matches 0 if score @s zx.cr_s6 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 6
execute if score #crs_slot zx.meta matches 0 if score @s zx.cr_s7 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 7
execute if score #crs_slot zx.meta matches 0 if score @s zx.cr_s8 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 8
execute if score #crs_slot zx.meta matches 0 if score @s zx.cr_s9 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 9
execute if score #crs_slot zx.meta matches 0 run scoreboard players set #crs_slot zx.meta 10
execute if score #crs_slot zx.meta matches 0 run return 0

execute if score #crs_slot zx.meta matches 1 run scoreboard players operation @s zx.cr_s1 = #now manacore.meta
execute if score #crs_slot zx.meta matches 2 run scoreboard players operation @s zx.cr_s2 = #now manacore.meta
execute if score #crs_slot zx.meta matches 3 run scoreboard players operation @s zx.cr_s3 = #now manacore.meta
execute if score #crs_slot zx.meta matches 4 run scoreboard players operation @s zx.cr_s4 = #now manacore.meta
execute if score #crs_slot zx.meta matches 5 run scoreboard players operation @s zx.cr_s5 = #now manacore.meta
execute if score #crs_slot zx.meta matches 6 run scoreboard players operation @s zx.cr_s6 = #now manacore.meta
execute if score #crs_slot zx.meta matches 7 run scoreboard players operation @s zx.cr_s7 = #now manacore.meta
execute if score #crs_slot zx.meta matches 8 run scoreboard players operation @s zx.cr_s8 = #now manacore.meta
execute if score #crs_slot zx.meta matches 9 run scoreboard players operation @s zx.cr_s9 = #now manacore.meta
execute if score #crs_slot zx.meta matches 10 run scoreboard players operation @s zx.cr_s10 = #now manacore.meta

execute if score #crs_slot zx.meta matches 1 run scoreboard players add @s zx.cr_s1 200
execute if score #crs_slot zx.meta matches 2 run scoreboard players add @s zx.cr_s2 200
execute if score #crs_slot zx.meta matches 3 run scoreboard players add @s zx.cr_s3 200
execute if score #crs_slot zx.meta matches 4 run scoreboard players add @s zx.cr_s4 200
execute if score #crs_slot zx.meta matches 5 run scoreboard players add @s zx.cr_s5 200
execute if score #crs_slot zx.meta matches 6 run scoreboard players add @s zx.cr_s6 200
execute if score #crs_slot zx.meta matches 7 run scoreboard players add @s zx.cr_s7 200
execute if score #crs_slot zx.meta matches 8 run scoreboard players add @s zx.cr_s8 200
execute if score #crs_slot zx.meta matches 9 run scoreboard players add @s zx.cr_s9 200
execute if score #crs_slot zx.meta matches 10 run scoreboard players add @s zx.cr_s10 200

function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0
data modify storage manacore:in arg set value {uuid:"",key:"max_mana",value:10.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/stats/add
scoreboard players add @s zx.cr_st 1

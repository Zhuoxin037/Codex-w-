# ============================================================
# fallendream:equipment/sword/crescent/stack_tick —— 超限·缺月: 每刻检查哪一层到期
# ------------------------------------------------------------
# 【谁调用它】core/tick, 只对 zx.cr_st >= 1 的玩家跑
# 【节拍】槽数固定 10: 每条"判到期 -> 设槽号 -> 交给 stack_back"; 不用宏循环,
#   以免把计分项名拼成字符串。
# ============================================================

execute if score @s zx.cr_s1 matches 1.. if score @s zx.cr_s1 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 1
execute if score @s zx.cr_s1 matches 1.. if score @s zx.cr_s1 <= #now manacore.meta run function fallendream:equipment/sword/crescent/stack_back
execute if score @s zx.cr_s2 matches 1.. if score @s zx.cr_s2 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 2
execute if score @s zx.cr_s2 matches 1.. if score @s zx.cr_s2 <= #now manacore.meta run function fallendream:equipment/sword/crescent/stack_back
execute if score @s zx.cr_s3 matches 1.. if score @s zx.cr_s3 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 3
execute if score @s zx.cr_s3 matches 1.. if score @s zx.cr_s3 <= #now manacore.meta run function fallendream:equipment/sword/crescent/stack_back
execute if score @s zx.cr_s4 matches 1.. if score @s zx.cr_s4 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 4
execute if score @s zx.cr_s4 matches 1.. if score @s zx.cr_s4 <= #now manacore.meta run function fallendream:equipment/sword/crescent/stack_back
execute if score @s zx.cr_s5 matches 1.. if score @s zx.cr_s5 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 5
execute if score @s zx.cr_s5 matches 1.. if score @s zx.cr_s5 <= #now manacore.meta run function fallendream:equipment/sword/crescent/stack_back
execute if score @s zx.cr_s6 matches 1.. if score @s zx.cr_s6 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 6
execute if score @s zx.cr_s6 matches 1.. if score @s zx.cr_s6 <= #now manacore.meta run function fallendream:equipment/sword/crescent/stack_back
execute if score @s zx.cr_s7 matches 1.. if score @s zx.cr_s7 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 7
execute if score @s zx.cr_s7 matches 1.. if score @s zx.cr_s7 <= #now manacore.meta run function fallendream:equipment/sword/crescent/stack_back
execute if score @s zx.cr_s8 matches 1.. if score @s zx.cr_s8 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 8
execute if score @s zx.cr_s8 matches 1.. if score @s zx.cr_s8 <= #now manacore.meta run function fallendream:equipment/sword/crescent/stack_back
execute if score @s zx.cr_s9 matches 1.. if score @s zx.cr_s9 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 9
execute if score @s zx.cr_s9 matches 1.. if score @s zx.cr_s9 <= #now manacore.meta run function fallendream:equipment/sword/crescent/stack_back
execute if score @s zx.cr_s10 matches 1.. if score @s zx.cr_s10 <= #now manacore.meta run scoreboard players set #crs_slot zx.meta 10
execute if score @s zx.cr_s10 matches 1.. if score @s zx.cr_s10 <= #now manacore.meta run function fallendream:equipment/sword/crescent/stack_back

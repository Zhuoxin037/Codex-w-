# ============================================================
# fallendream:equipment/sword/crescent/is_ol —— 「缺月」手里这把是不是超限版
# ------------------------------------------------------------
# 【谁调用它】cast(扣蓝之前, 结论快照进 zx.cr_ol)
# 【出参】#crs_ol zx.meta: 1 = 主/副手这把是「超限·缺月」, 0 = 原版
# 【为什么快照】冻结窗 6 秒里玩家可能换手, 而 cap/freeze_end/pass 档位都要按
#   "这次施放是不是超限"来判 —— 所以 cast 那一刻定死一份到玩家身上。
# ============================================================

scoreboard players set #crs_ol zx.meta 0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["crescent"],ol:"crescent"}] run scoreboard players set #crs_ol zx.meta 1
execute if items entity @s weapon.offhand *[minecraft:custom_data~{zx:["crescent"],ol:"crescent"}] run scoreboard players set #crs_ol zx.meta 1

# ============================================================
# fallendream:equipment/sword/empty_seat/is_ol —— 「虚位」手里这把是不是超限版
# ------------------------------------------------------------
# 【谁调用它】cast(扣蓝之前) / hit/victim_body(算被动伤害之前)
# 【出参】#es_ol zx.meta: 1 = 主/副手这把是「超限·虚位」, 0 = 原版
# 【判据】物品 custom_data 同时带 zx:["empty_seat"] 与 ol:"empty_seat"
#   ★ 主手**或**副手都算 —— 与 cast/hit 的武器门控两处都查保持同一口径。
# 【为什么每次现判就够】四处分档(魔力 280 / 伤害 8× / 虚弱 6 秒 / 清阵窗)
#   要么在这一次施放里用完, 要么由计分项 zx.vd_win 单独驱动, 没有"跨刻还不知道
#   敲没敲"的场景, 不需要快照。
# ============================================================

scoreboard players set #es_ol zx.meta 0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["empty_seat"],ol:"empty_seat"}] run scoreboard players set #es_ol zx.meta 1
execute if items entity @s weapon.offhand *[minecraft:custom_data~{zx:["empty_seat"],ol:"empty_seat"}] run scoreboard players set #es_ol zx.meta 1

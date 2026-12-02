# ============================================================
# fallendream:equipment/sword/empty_seat/hold_tick —— 清阵窗加值的 8 秒保留期
# ------------------------------------------------------------
# 【谁调用它】core/tick, 只对 zx.vd_hold >= 1 的玩家跑
# 【做什么】保留期到点 -> zx.vd_hold 与 zx.vd_add 一起归零(被动回到每位 10 点)
# 【★ 与 win_tick 的分工】窗还开着时(zx.vd_win >= 1)一律不归零, 否则加值会被
#   窗内的保留计时提前清掉。
# ============================================================

execute if score @s zx.vd_win matches 1.. run return 0
execute if score @s zx.vd_hold > #now manacore.meta run return 0

scoreboard players set @s zx.vd_hold 0
scoreboard players set @s zx.vd_add 0
particle minecraft:enchant ~ ~1 ~ 0.6 0.6 0.6 0.1 6 normal

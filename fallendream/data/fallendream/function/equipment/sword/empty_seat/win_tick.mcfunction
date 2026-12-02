# ============================================================
# fallendream:equipment/sword/empty_seat/win_tick —— 超限·虚位「清阵窗」逐刻推进
# ------------------------------------------------------------
# 【谁调用它】core/tick, 只对 zx.vd_win >= 1 的玩家跑(没开窗的人零开销)
# 【窗口】cast 开窗时写 zx.vd_win = #now + 160(8 秒绝对刻)
# 【窗内做什么】每次发现自身有术阵在占位 -> 清掉, 每清一次被动 +6(zx.vd_add)
#   原文「之后 8 秒内自身召唤术阵时术阵位都会被清除，每清除一次则该武器的被动
#   技能的数值提升 6 点」—— 这里用"窗内检测到占位就清"等价实现:
#   玩家是唯一会给自己布阵的人, 而 formation/clear 按 uuid 过滤, 不会动队友的阵。
# 【窗关时】zx.vd_win 归 0, 并写 zx.vd_hold = now + 160(加值再保留 8 秒),
#   关窗这一刻直接 return, 不与"清阵"抢同一刻。
# ============================================================

scoreboard players set #vd_close zx.meta 0
execute if score @s zx.vd_win <= #now manacore.meta run scoreboard players set #vd_close zx.meta 1
execute if score #vd_close zx.meta matches 1 run scoreboard players set @s zx.vd_win 0
execute if score #vd_close zx.meta matches 1 run scoreboard players operation @s zx.vd_hold = #now manacore.meta
execute if score #vd_close zx.meta matches 1 run scoreboard players add @s zx.vd_hold 160
execute if score #vd_close zx.meta matches 1 run return 0

function fallendream:equipment/sword/empty_seat/win_clear

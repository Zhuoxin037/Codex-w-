# ============================================================
# fallendream:batch21/shield/last —— 池里**最晚**的到期刻
# ------------------------------------------------------------
# 【为什么需要】zx.thp_end 在观测镜里直接显示成「临生 · N 秒」，而
#   lib/thp/tick 也拿它当整份临时生命的到期刻。以前 set 里写死 now+1200，
#   于是静穹写 4 秒、观测镜却报 60 秒（2026-11-29 用户报的第 7 条）。
#   这里跟 next（取最早）配成一对：最早那个给原版吸收效果定时，
#   最晚那个写进 thp_end，各层到期由 shield/tick 逐层扣。
# 【调用】commit：s2_queue 已经装好 s2_keep 的副本，本函数会逐条取走。
# 【执行者】玩家(@s)
# ============================================================
execute store result score #s2_due zx.meta run data get storage zx:work s2_queue[0].end
execute if score #s2_due zx.meta > @s zx.s2_abs_last run scoreboard players operation @s zx.s2_abs_last = #s2_due zx.meta
data remove storage zx:work s2_queue[0]
execute if data storage zx:work s2_queue[0] run function fallendream:batch21/shield/last

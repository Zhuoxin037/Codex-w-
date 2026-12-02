# ============================================================
# fallendream:equipment/staff/triad/nores_start —— 强化重枪: 起一个"抗性失效 2 秒"
# ------------------------------------------------------------
# 【执行者】被打中的那只生物(@s = 目标)
# 【调用者】passive_gun(强化态的重枪命中时, as @e[tag=zx.ball_hit] 进来)
# 【文案】强化中「很重的枪」每次攻击都会使其**抗性提升失效 2 秒**。
# 【做法】打标签 + 设倒计时(**单位 = 刻**, 40 刻 = 2 秒), 由 core/tick 每刻跑
#   nores_tick 反复 effect clear ⇒ 这 2 秒内目标补不上抗性提升。
#   ★ 倒计时单位必须与驱动周期一致: 驱动方 core/tick 每刻跑 ⇒ 这里必须写 40(刻)。
#     写成"2"就会被当成 2 刻 = 0.1 秒(坑 120 同款: 把秒的计数放进刻级函数里)。
# 【为什么拆成 start / tick 两个文件】命中时要"立即清一次"(不然这一下还吃着抗性),
#   而持续清除归 tick —— 两处的执行者都是目标, 拆开最直观。
# ============================================================

tag @s add zx.tri_nores
scoreboard players set @s zx.tri_nores 40
effect clear @s minecraft:resistance
# 2026-11-27 补: 强化重枪"每次攻击使目标的抗性提升失效 2 秒并使其附加「噬心」"
function fallendream:tag/mark {target:"@s",mark:"shixin"}

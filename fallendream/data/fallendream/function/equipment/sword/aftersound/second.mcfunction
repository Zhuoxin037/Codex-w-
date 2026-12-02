# ============================================================
# fallendream:equipment/sword/aftersound/second —— 余响：5 秒判第二阵 / 12 秒窗口收尾
# ------------------------------------------------------------
# 【谁调用它】lib/second：execute as @a at @s run ...
# 【执行者】玩家
# 【时间线】
#   施放当刻  zx.as_t2   = now + 100（5 秒）
#   now≥t2    → second_form（术阵未满就再召唤一个），并把 as_win=1、as_end=now+240
#   now≥as_end→ close（关窗口）
# ============================================================

# 【门】@a 广播调用：既不拿余响、也不在余响的 12 秒窗口里 → 直接跳过。
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["aftersound"]}] unless items entity @s weapon.offhand *[minecraft:custom_data~{zx:["aftersound"]}] unless score @s zx.as_on matches 1 run return 0
execute unless score @s zx.as_on matches 1 run return 0

execute if score @s zx.as_win matches 0 if score @s zx.as_t2 <= #now manacore.meta run function fallendream:equipment/sword/aftersound/second_form
execute if score @s zx.as_win matches 1 if score @s zx.as_end <= #now manacore.meta run function fallendream:equipment/sword/aftersound/close

# 超限: 窗口内每 2 秒补一个持续 1 秒的术阵(满位时 form1 自然失败)
execute if score @s zx.as_win matches 1 if score @s zx.as_ol matches 1 if score @s zx.as_f2 <= #now manacore.meta run function fallendream:equipment/sword/aftersound/second_form1

# 超限: 术阵期间的 +5% 最大魔力到点退还
execute if score @s zx.as_mm matches 1.. if score @s zx.as_mm_e <= #now manacore.meta run function fallendream:equipment/sword/aftersound/mm_back

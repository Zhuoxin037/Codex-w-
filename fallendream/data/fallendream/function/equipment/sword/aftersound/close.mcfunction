# ============================================================
# fallendream:equipment/sword/aftersound/close —— 余响：12 秒窗口收尾
# ------------------------------------------------------------
# 【只是关窗口】zx.as_n 是"本届收回数量"，**不清零** —— 它要留给下一次技能伤害，
#   由 hook_indep 在伤害结算时乘进去并清掉（文案："结束后……下一次技能伤害 +5%"）。
# ============================================================

scoreboard players set @s zx.as_win 0
scoreboard players set @s zx.as_on 0

# 超限: 期间累计收回 ≥5 只 -> 收尾再召唤一个术阵, 本技能冷却 -8 秒
execute if score @s zx.as_ol matches 1 if score @s zx.as_rec matches 5.. run function fallendream:equipment/sword/aftersound/form5
execute if score @s zx.as_ol matches 1 if score @s zx.as_rec matches 5.. run function fallendream:equipment/sword/aftersound/cd_minus8
execute if score @s zx.as_ol matches 1 if score @s zx.as_rec matches 5.. run scoreboard players set @s zx.as_rec 0

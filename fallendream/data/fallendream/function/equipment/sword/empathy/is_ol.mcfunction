# ============================================================
# fallendream:equipment/sword/empathy/is_ol —— 「共感」手里这把是不是超限版
# ------------------------------------------------------------
# 【谁调用它】skill(扣蓝之前) / profession/twin/reflect(算倍率与半径之前)
# 【出参】#em_ol zx.meta
# 【超限差异(用户 11-19 手稿)】魔力 320 / 被动半径 6 格 /
#   主动窗口内被动伤害 280%(原版 250%)、目标 8 只(原版 5 只)
# ============================================================

scoreboard players set #em_ol zx.meta 0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["empathy"],ol:"empathy"}] run scoreboard players set #em_ol zx.meta 1
execute if items entity @s weapon.offhand *[minecraft:custom_data~{zx:["empathy"],ol:"empathy"}] run scoreboard players set #em_ol zx.meta 1

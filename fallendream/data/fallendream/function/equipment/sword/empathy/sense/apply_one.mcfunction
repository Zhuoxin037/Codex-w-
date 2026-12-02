# ============================================================
# fallendream:equipment/sword/empathy/sense/apply_one —— 给一只被反击波及的生物附「感官」
# ------------------------------------------------------------
# @s = 生物   【原文】"受到伤害的生物将被附加 10 秒「感官」。"
# 【为什么用绝对刻】zx.em_end = now + 200(10 秒), 由 core/tick 每秒对一次,
#   比"每秒减 1"稳(漏一拍也不会提前掉)。
# ============================================================

execute if entity @s[type=minecraft:player] run return 0
scoreboard players operation @s zx.em_end = #now manacore.meta
scoreboard players add @s zx.em_end 200
tag @s add zx.em_sense

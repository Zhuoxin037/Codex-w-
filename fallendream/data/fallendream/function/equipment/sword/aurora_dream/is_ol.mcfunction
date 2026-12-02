# ============================================================
# fallendream:equipment/sword/aurora_dream/is_ol —— 「极光与幻梦」手里这把是不是超限版
# ------------------------------------------------------------
# 【谁调用它】cast(扣蓝之前)
# 【出参】#ad_ol zx.meta: 1 = 主/副手这把是「超限·极光与幻梦」, 0 = 原版
# 【超限差异】魔力 800 / 冷却 150 秒 / 范围 6→8 格 /
#   期间"每对同一只时停生物打满 3 次" → 时停 +1 秒 + ×0.12 固定真实伤害(最多 8 次)
# ============================================================

scoreboard players set #ad_ol zx.meta 0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["aurora_dream"],ol:"aurora_dream"}] run scoreboard players set #ad_ol zx.meta 1
execute if items entity @s weapon.offhand *[minecraft:custom_data~{zx:["aurora_dream"],ol:"aurora_dream"}] run scoreboard players set #ad_ol zx.meta 1

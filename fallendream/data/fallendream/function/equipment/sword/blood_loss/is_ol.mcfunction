# ============================================================
# fallendream:equipment/sword/blood_loss/is_ol —— 「失血」手里这把是不是超限版
# ------------------------------------------------------------
# 【谁调用它】cast(扣蓝之前) / hit_go/victim_body(判层数上限之前)
# 【出参】#bld_ol zx.meta: 1 = 主/副手这把是「超限·失血」, 0 = 原版
# 【超限差异】层数 3→5 / 魔力 120→240 / ×0.35→×0.4 / 每层 +3% 最大生命 /
#   5 层时追加 3 格范围真伤 + 噬心 + 流失 5%
# ============================================================

scoreboard players set #bld_ol zx.meta 0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["blood_loss"],ol:"blood_loss"}] run scoreboard players set #bld_ol zx.meta 1
execute if items entity @s weapon.offhand *[minecraft:custom_data~{zx:["blood_loss"],ol:"blood_loss"}] run scoreboard players set #bld_ol zx.meta 1

# ============================================================
# fallendream:equipment/sword/contract_rift/is_ol —— 「裂契」手里这把是不是超限版
# ------------------------------------------------------------
# 【谁调用它】cast(扣蓝之前)
# 【出参】#crf_ol zx.meta(同时写进契印 marker 的 data.ol)
# 【超限差异】魔力 300 / 进攻兑现 ×6 / 1 秒后追加 ×2 真伤 + 一层侵蚀 /
#   守护兑现返还 80%
# ============================================================

scoreboard players set #crf_ol zx.meta 0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["contract_rift"],ol:"contract_rift"}] run scoreboard players set #crf_ol zx.meta 1
execute if items entity @s weapon.offhand *[minecraft:custom_data~{zx:["contract_rift"],ol:"contract_rift"}] run scoreboard players set #crf_ol zx.meta 1

# ============================================================
# fallendream:equipment/sword/blind_candle/is_ol —— 「盲烛」手里这把是不是超限版
# ------------------------------------------------------------
# 【谁调用它】passive(选目标之前) / candle(附流火之前) / cast(扣蓝之前)
# 【出参】#bcd_ol zx.meta: 1 = 主/副手这把是「超限·盲烛」, 0 = 原版
# 【超限三处差异】魔力 320 / 主动 ×0.15 / 被动 3 格 3 只 + 追加流火 + 烛火 +2 秒
# ============================================================

scoreboard players set #bcd_ol zx.meta 0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["blind_candle"],ol:"blind_candle"}] run scoreboard players set #bcd_ol zx.meta 1
execute if items entity @s weapon.offhand *[minecraft:custom_data~{zx:["blind_candle"],ol:"blind_candle"}] run scoreboard players set #bcd_ol zx.meta 1

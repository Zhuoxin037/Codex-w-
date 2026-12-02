# ============================================================
# fallendream:equipment/sword/aftersound/is_ol —— 「余响」手里这把是不是超限版
# ------------------------------------------------------------
# 【谁调用它】cast(扣蓝之前, 同时把结论拍进 zx.as_ol 供后续段落读)
# 【出参】#as_ol zx.meta: 1 = 主/副手这把是「超限·余响」, 0 = 原版
# 【超限差异】魔力 350 / 冷却 38 / 收回每只 +8%(原版 +5%) /
#   术阵期间最大魔力 +5% / 窗口内每 2 秒补一个 1 秒阵 / 收回≥5 个收尾再加阵 + 冷却 -8 秒
# 【★ 为什么还要 zx.as_ol ★】hook_indep 在"伤害结算那一刻"跑, 那时玩家手上
#   可能已经换成别的武器了 —— 分档必须跟着"这次施放"走, 所以 cast 时快照一份到玩家身上。
# ============================================================

scoreboard players set #as_ol zx.meta 0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["aftersound"],ol:"aftersound"}] run scoreboard players set #as_ol zx.meta 1
execute if items entity @s weapon.offhand *[minecraft:custom_data~{zx:["aftersound"],ol:"aftersound"}] run scoreboard players set #as_ol zx.meta 1

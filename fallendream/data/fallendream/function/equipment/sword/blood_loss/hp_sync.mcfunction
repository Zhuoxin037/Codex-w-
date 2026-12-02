# ============================================================
# fallendream:equipment/sword/blood_loss/hp_sync —— 超限·失血: 每层「心血」+3% 最大生命
# ------------------------------------------------------------
# 【谁调用它】cast(第 ⑩ 步归零之后) / hit_go/victim_body(第 ⑥ 步 +1 之后) / core/tick(掉手兜底)
# 【原文】"自身持有「心血」时每有一层则手持该武器时自身最大生命值 +3% 。"
# 【★ 为什么用 attribute modifier 而不是 api/stats/add ★】
#   add_multiplied_base 加的是"基础最大生命"的百分比, 叠 5 层正好 +15%,
#   而且不会因为"已加过血量"而滚雪球(加成不参与自身基数)。
# 【★ 为什么一档一条 ★】modifier 的数值只能是字面量, 不能代变量 ⇒
#   层数 1..5 各挂一条, 靠计分项判是否够层。挂之前先整体撤掉, 避免重复叠加。
# 【★ 不随 /reload 消失 ★】modifier 是实体上的, 重载不清 ⇒ 所以每次都是
#   "先撤 5 条 + 再按层数重挂", 幂等。
# ============================================================

# 只在手持该武器时成立(副手也算, 与 cast/hit 的门控一致)
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["blood_loss"]}] unless items entity @s weapon.offhand *[minecraft:custom_data~{zx:["blood_loss"]}] run function fallendream:equipment/sword/blood_loss/hp_clear
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["blood_loss"]}] unless items entity @s weapon.offhand *[minecraft:custom_data~{zx:["blood_loss"]}] run return 0

function fallendream:equipment/sword/blood_loss/hp_clear

execute if score @s zx.bld_n matches 1.. run attribute @s minecraft:max_health modifier add fallendream:bld_hp_1 0.03 add_multiplied_base
execute if score @s zx.bld_n matches 2.. run attribute @s minecraft:max_health modifier add fallendream:bld_hp_2 0.03 add_multiplied_base
execute if score @s zx.bld_n matches 3.. run attribute @s minecraft:max_health modifier add fallendream:bld_hp_3 0.03 add_multiplied_base
execute if score @s zx.bld_n matches 4.. run attribute @s minecraft:max_health modifier add fallendream:bld_hp_4 0.03 add_multiplied_base
execute if score @s zx.bld_n matches 5.. run attribute @s minecraft:max_health modifier add fallendream:bld_hp_5 0.03 add_multiplied_base

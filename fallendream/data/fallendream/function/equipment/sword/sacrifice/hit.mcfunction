# ============================================================
# fallendream:equipment/sword/sacrifice/hit —— 牺牲：流血期间的平A附「噬心」
# ------------------------------------------------------------
# 【谁调用它】internal/attack/dispatch（全包平A分发, 与 throe/hit 同一个入口）
# 【执行者】玩家
# 【文案（2026-11-27 合稿）】流血期间，攻击命中的生物附加「噬心」。
# 【流血中怎么判】zx.sc_on == 1（cast 置 1 / end 归 0）—— 不要拿 `zx.sc_until > #now`
#   去判: 那是"到期时刻", 已经流到 20% 提前收尾时它还没到, 会多挂几秒噬心。
# 【只认平A】dispatch 里技能追加伤害也会进来, 文案写的是"攻击命中" ⇒ 只走 melee。
# ============================================================

execute unless score @s zx.sc_on matches 1 run return 0
execute unless data storage zx:combat events[-1].event{kind:"melee"} run return 0

# 手持判定(主手为主, 副手兜底 —— 与包内其它 hit 一致)
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["sacrifice"]}] unless items entity @s weapon.offhand *[minecraft:custom_data~{zx:["sacrifice"]}] run return 0

# 找出刚被打中的那只, 附「噬心」
#   ★ 宏行不能写在本文件里 —— dispatch 是无参调用, $(vx_uuid) 绑不上会被整段跳过。
#     所以真正打标签的那一行在 sacrifice/mark, 这里只用 with storage 把参数传过去。
function fallendream:lib/victim
execute unless data storage zx:victim context.vx_uuid run return 0
function fallendream:equipment/sword/sacrifice/mark with storage zx:victim context

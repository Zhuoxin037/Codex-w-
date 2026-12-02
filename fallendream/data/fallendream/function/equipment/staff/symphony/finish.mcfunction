# ============================================================
# fallendream:equipment/staff/symphony/finish —— 交响: 8 拍走完的收尾
# ------------------------------------------------------------
# 【谁调用它】symphony/tick(已过刻数 > 320)
# 【技能原文】技能结束后若本次成功精准 6 次及以上，则自身下一次最大魔力值技能倍率 +20%。
# 【+20% 落在哪】zx.mm_add(最大魔力值技能倍率的**通用加算池**, 百分点整数, 20 = +20%)。
#   它是全包统一的"下一次最大魔力值技能"机制: lib/mm_add/hook_calc 在每次
#   api/damage/calc 的 damage_calc 事件里把它折进加算池, 由 lib/mm_add/take 消费。
#   ⇒ 不需要每个技能自己接一行, 也不需要新开一套倒计时。
#   ★ 已知口径(与风声 / 忘川彼岸同款, 不是本件独有): 消费判据是"这次结算走没走
#     最大魔力值通道", 所以**下一发走 mm 通道的普攻也会把它吃掉**。
#     交响的普攻正是 mm 通道 —— 但精准那一发挂了 zx.mm_hold(文案"不会消耗技能
#     倍率"), 所以真正会把 +20% 吃掉的只有"失败/良好"的普攻。要不要连这两档
#     也保护起来, 属于口径变更, 待用户点头。
# ============================================================

# ① 先关拍子(先把开关关掉, 后面无论哪行出错都不会重复收尾)
scoreboard players set @s zx.sym_on 0
scoreboard players set @s zx.sym_pb -1

# ② 精准 ≥6 -> 下一次最大魔力值技能倍率 +20%
execute if score @s zx.sym_pt matches 6.. run scoreboard players add @s zx.mm_add 20
execute if score @s zx.sym_pt matches 6.. run title @s actionbar [{"text":"演奏完成　下一次最大魔力值技能倍率 ","color":"light_purple"},{"text":"+20%","color":"aqua"}]
scoreboard players operation #sym_pt zx.meta = @s zx.sym_pt
execute if score #sym_pt zx.meta matches ..5 run title @s actionbar [{"text":"演奏结束　精准 ","color":"gray"},{"score":{"name":"#sym_pt","objective":"zx.meta"},"color":"gray"},{"text":" 次（不足 6 次）","color":"gray"}]

# ③ 清账(连击/总数不再有意义; zx.sym_t0 留着当"上次起手"无害, 也让调试看得出时间)
scoreboard players set @s zx.sym_pc 0
scoreboard players set @s zx.sym_pt 0

# ④ 保险: 万一某一发精准在中途异常中断, 把"不消耗技能倍率"的标记收掉
tag @s remove zx.mm_hold

# ⑤ 表现
playsound minecraft:block.note_block.bell player @a ~ ~ ~ 0.8 0.8
execute at @s run particle minecraft:end_rod ~ ~1.2 ~ 0.8 0.6 0.8 0.06 16 normal

# fallendream:equipment/staff/eight_tail/night —— 八尾·主动: 8 点狐火时把「流火」转「夜火」
# ------------------------------------------------------------
# 【执行者】施放主动的玩家
# 【触发】skill 里 X=8（本次恰有 8 点狐火）时, 在 prepare 之后调一次
# 【口径(2026-11-27)】"最后一段将本段命中的生物身上的「流火」转换为「夜火」"
#   · 名单 = zx.et_seg（prepare 每段累积的命中生物）
#   · 只转**此刻还带着流火**的; 没流火的不动
#   · 转换必须先 unmark 再 mark: 流火挂着 -20% 护甲的 attribute modifier,
#     只加夜火不摘流火 = 护甲永久 -20%（且不报错）。
#   · 先落一个中间标签 zx.et_night: unmark 会把 zx.status.liuhuo 摘掉,
#     摘完再用 `tag=zx.status.liuhuo` 选人就选空了。
# ------------------------------------------------------------

tag @e[tag=zx.et_night] remove zx.et_night
tag @e[tag=zx.et_seg,tag=zx.status.liuhuo] add zx.et_night
execute if entity @e[tag=zx.et_night] run function fallendream:tag/unmark {target:"@e[tag=zx.et_night]",mark:"liuhuo"}
execute if entity @e[tag=zx.et_night] run function fallendream:tag/mark {target:"@e[tag=zx.et_night]",mark:"yehuo"}
# 表现: 一簇幽蓝火从受击者身上翻起来
#   ★ 必须排在"清 zx.et_night"之前 —— 后面两行就不再有人能选了。
execute if entity @e[tag=zx.et_night] at @e[tag=zx.et_night] run particle minecraft:soul_fire_flame ~ ~1 ~ 0.3 0.3 0.3 0.02 8 normal
tag @e[tag=zx.et_night] remove zx.et_night
tag @e[tag=zx.et_seg] remove zx.et_seg

# ============================================================
# fallendream:equipment/axe/pyre/boom —— 葬火第二段: 自身 5 格内 X×0.5 点伤害
# ------------------------------------------------------------
# 【谁调用它】pyre/tick(倒计时归零)
# 【执行者】玩家  【位置】玩家当前所在处(文案是"对自身 5 格范围内", 以**当时**的自己为圆心)
# 【数值】X×0.5 = zx.py_x × 5 ÷ 10
# ============================================================

scoreboard players operation #py_d zx.meta = @s zx.py_x
scoreboard players operation #py_d zx.meta *= #5 zx.meta
scoreboard players operation #py_d zx.meta /= #10 zx.meta

data modify storage zx:in arg set value {target:"@e[type=!#fallendream:no_damage,distance=..5]",damage:0.0}
execute store result storage zx:in arg.damage double 1 run scoreboard players get #py_d zx.meta
execute at @s run function fallendream:internal/attack/api_skill

# ② 两段都被命中、且身上还带「流火」的 -> 转「夜火」(2026-11-27 补)
#   ★ 名单 = 第一段打的 zx.py_hit1 ∩ 此刻还在 5 格内的; 距离按**现在**算,
#     2 秒内跑出 5 格的就不算"被第二段命中"(它也没吃到上面的那一发)。
#   ★ 转换必须 unmark 再 mark: 流火挂着 -20% 护甲的 attribute modifier,
#     不摘就永久残留(且不报错)。
#   ★ 先落中间标签: unmark 会把 zx.status.liuhuo 摘掉, 摘完再按它选人就选空了。
tag @e[tag=zx.py_conv] remove zx.py_conv
tag @e[tag=zx.py_hit1,distance=..5,tag=zx.status.liuhuo] add zx.py_conv
execute if entity @e[tag=zx.py_conv] run function fallendream:tag/unmark {target:"@e[tag=zx.py_conv]",mark:"liuhuo"}
execute if entity @e[tag=zx.py_conv] run function fallendream:tag/mark {target:"@e[tag=zx.py_conv]",mark:"yehuo"}
execute if entity @e[tag=zx.py_conv] at @e[tag=zx.py_conv] run particle minecraft:soul_fire_flame ~ ~1 ~ 0.3 0.3 0.3 0.02 8 normal
tag @e[tag=zx.py_conv] remove zx.py_conv
tag @e[tag=zx.py_hit1] remove zx.py_hit1

# 收尾: X 清 0(观测镜「葬火」那一段随之消失)
scoreboard players set @s zx.py_x 0

# 表现
execute at @s run particle minecraft:flame ~ ~0.2 ~ 2.6 0.3 2.6 0.08 60 normal
execute at @s run particle minecraft:large_smoke ~ ~0.2 ~ 2.6 0.3 2.6 0.05 40 normal
execute at @s run playsound minecraft:entity.generic.explode player @a ~ ~ ~ 1.0 0.7

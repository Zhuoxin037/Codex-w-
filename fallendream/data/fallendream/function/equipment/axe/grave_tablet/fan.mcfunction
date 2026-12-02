# ============================================================
# fallendream:equipment/axe/grave_tablet/fan —— 断碑 追加段：前方 4 格 120° 扇形
# ------------------------------------------------------------
# 【何时跑】cast ⑨：本次减完冷却后 cooldown/get 报 ready=1b 才进（按当前数值不会触发）。
# 【范围】前方 4 格、总张角 120°（左右各 60°）。采样 = 7 个角度 × 4 个距离环，
#   每个采样点判定半径 1.0 格，足够覆盖 4 格处的弧长（2.1 格/20°）。
# 【伤害】基础攻击力 ×3 真实伤害（cast ⑤ 预算好的 gt.f3）。
# 【击退】"被打向本次攻击的中间位置" = 施法者视线正前方 2 格处（裂口中点），
#   逐个朝那一点推 1 格；用 tp 式击退（Motion 写不出方向），撞不可替换方块就不推。
# 【执行者】玩家。
# ============================================================
tag @e[tag=zx.gt_fan] remove zx.gt_fan
kill @e[tag=zx.gt_mid]
execute at @s rotated ~ 0 positioned ^ ^ ^2 run summon minecraft:marker ~ ~ ~ {Tags:["zx.gt_mid"]}
execute rotated ~-60 0 positioned ^ ^ ^1.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~-40 0 positioned ^ ^ ^1.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~-20 0 positioned ^ ^ ^1.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~ 0 positioned ^ ^ ^1.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~20 0 positioned ^ ^ ^1.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~40 0 positioned ^ ^ ^1.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~60 0 positioned ^ ^ ^1.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~-60 0 positioned ^ ^ ^2.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~-40 0 positioned ^ ^ ^2.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~-20 0 positioned ^ ^ ^2.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~ 0 positioned ^ ^ ^2.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~20 0 positioned ^ ^ ^2.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~40 0 positioned ^ ^ ^2.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~60 0 positioned ^ ^ ^2.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~-60 0 positioned ^ ^ ^3.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~-40 0 positioned ^ ^ ^3.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~-20 0 positioned ^ ^ ^3.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~ 0 positioned ^ ^ ^3.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~20 0 positioned ^ ^ ^3.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~40 0 positioned ^ ^ ^3.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~60 0 positioned ^ ^ ^3.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~-60 0 positioned ^ ^ ^4.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~-40 0 positioned ^ ^ ^4.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~-20 0 positioned ^ ^ ^4.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~ 0 positioned ^ ^ ^4.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~20 0 positioned ^ ^ ^4.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~40 0 positioned ^ ^ ^4.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan
execute rotated ~60 0 positioned ^ ^ ^4.0 run tag @e[type=!#fallendream:no_damage,distance=..1.0] add zx.gt_fan

# 逐个结算（真实伤害 ×3）
execute as @e[tag=zx.gt_fan,distance=..6] at @s run function fallendream:equipment/axe/grave_tablet/fan_one

# 打向裂口中点（1 格）
execute as @e[tag=zx.gt_fan,distance=..6] at @s run function fallendream:equipment/axe/grave_tablet/fan_push

tag @e[tag=zx.gt_fan] remove zx.gt_fan
kill @e[tag=zx.gt_mid]

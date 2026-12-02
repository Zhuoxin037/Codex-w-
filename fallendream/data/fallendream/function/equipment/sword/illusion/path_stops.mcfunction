# ============================================================
# fallendream:profession/twin/path_stops —— 幻象主动: 有「本质」的路径目标逐个兑现
# ------------------------------------------------------------
# 【用户 2026-11-07 原稿】路径目标有「本质」时消耗全部层数，时停 1 秒，之后 ×2 真伤。
# 【用户 2026-12-02 定稿】时停改为"相当于其本质层数的时间（最高 3 秒）"；
#   处于侵蚀丢失仇恨状态的生物所受伤害额外 +30%（独立乘区），且技能持续时间 +1 秒。
# 【★ 只对有本质的目标做 ★】原来对整条路径无条件时停+×2，这次按文案收紧。
# ============================================================

# ① 施法者 UUID（传给每个目标做伤害归属）
data modify storage zx:work il set value {uuid:"",u0:0,u1:0,u2:0,u3:0}
data modify storage zx:work il.uuid set from storage zx:data self.uuid
execute store result storage zx:work il.u0 int 1 run scoreboard players get @s manacore.u0
execute store result storage zx:work il.u1 int 1 run scoreboard players get @s manacore.u1
execute store result storage zx:work il.u2 int 1 run scoreboard players get @s manacore.u2
execute store result storage zx:work il.u3 int 1 run scoreboard players get @s manacore.u3

# ② 逐个有本质的路径目标结算（zx.il_ess 只是本次的临时名单）
tag @e[tag=zx.il_ess] remove zx.il_ess
execute as @e[tag=zx.j_path_v,distance=0..30,scores={zx.j_ess=1..}] run tag @s add zx.il_ess
execute as @e[tag=zx.il_ess,distance=0..30] at @s run function fallendream:equipment/sword/illusion/path_stop_one
tag @e[tag=zx.il_ess] remove zx.il_ess

# ③ 侵蚀目标触发: 本技能持续时间 +1 秒（每次施放只加一次，由 extend 内部标签闸门拦）
execute if entity @e[tag=zx.j_path_v,tag=zx.j_eroded,distance=0..30] run function fallendream:equipment/sword/illusion/extend

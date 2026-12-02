# ============================================================
# fallendream:equipment/axe/xiugou/bite —— 咬 3 格内最近的一个敌人
# ------------------------------------------------------------
# 【执行者】marker（锈犬）
# 【★ 目标怎么选】`sort=nearest,limit=1` 一次只咬一个 —— 不是范围伤害。
#   "3 格内最近的敌人"是设计里的原话，别改成 AOE。
# 【★ 不写实体 NBT】标记目标这一步不需要 tag：直接把 marker 的 dmg/UUID
#   复制进 storage，再 as 目标跑宏。2026-10-20 那条延迟坑就是"每刻给生物加 tag"。
# ============================================================
execute unless entity @e[type=!#fallendream:no_damage,distance=0.1..3,sort=nearest,limit=1] run return 0

# ---- 目标指纹：marker 自己记"上一口咬的是谁"（和 ol_bite 同一套，UUID[3] + UUID[0]）----
#   ★ 为什么要记：2026-11-27 文案改了口径 —— 「首次咬中的猎物附加噬心，之后若**再次咬中
#     这只猎物**且它仍带噬心才改真伤」。所以"是不是同一只犬的同一只猎物"必须由犬自己记，
#     不能只看目标身上有没有噬心（那样任何带噬心的生物第一口就是真伤，是错的）。
scoreboard players add @s zx.xg_tg 0
scoreboard players add @s zx.xg_th 0
scoreboard players set #xg_tg zx.meta 0
scoreboard players set #xg_th zx.meta 0
execute store result score #xg_tg zx.meta run data get entity @e[type=!#fallendream:no_damage,distance=0.1..3,sort=nearest,limit=1] UUID[3]
execute store result score #xg_th zx.meta run data get entity @e[type=!#fallendream:no_damage,distance=0.1..3,sort=nearest,limit=1] UUID[0]
scoreboard players set #xg_same zx.meta 0
execute if score @s zx.xg_tg = #xg_tg zx.meta if score @s zx.xg_th = #xg_th zx.meta run scoreboard players set #xg_same zx.meta 1
scoreboard players operation @s zx.xg_tg = #xg_tg zx.meta
scoreboard players operation @s zx.xg_th = #xg_th zx.meta

data modify storage zx:work xg set value {dmg:0,same:0,u0:0,u1:0,u2:0,u3:0}
data modify storage zx:work xg.dmg set from entity @s data.zx.dmg
execute store result storage zx:work xg.same int 1 run scoreboard players get #xg_same zx.meta
data modify storage zx:work xg.s2_b_dmg set value {n:0,d:1}
data modify storage zx:work xg.s2_b_dmg set from entity @s data.zx.s2_b_dmg
data modify storage zx:work xg.u0 set from entity @s data.zx.u[0]
data modify storage zx:work xg.u1 set from entity @s data.zx.u[1]
data modify storage zx:work xg.u2 set from entity @s data.zx.u[2]
data modify storage zx:work xg.u3 set from entity @s data.zx.u[3]
execute unless data storage zx:work xg.s2_b_dmg run data modify storage zx:work xg.s2_b_dmg set value {n:0,d:1}
execute as @e[type=!#fallendream:no_damage,distance=0.1..3,sort=nearest,limit=1] at @s run function fallendream:equipment/axe/xiugou/bite_one with storage zx:work xg

scoreboard players add @s zx.xg_n 1
execute at @s run particle minecraft:crit ~ ~0.25 ~ 0.3 0.2 0.3 0.02 8 normal
execute at @s run playsound minecraft:entity.wolf.bite player @a ~ ~ ~ 0.7 1.0

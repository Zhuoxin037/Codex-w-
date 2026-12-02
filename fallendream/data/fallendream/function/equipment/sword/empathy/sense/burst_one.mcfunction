# ============================================================
# fallendream:equipment/sword/empathy/sense/burst_one —— 单只「感官」生物的同步伤害
# ------------------------------------------------------------
# @s = 感官生物   #em_d = 本次应受伤害(毫点)
# 【每只最多 3 次】计数器 zx.em_hit 打在生物身上, 到期清零(见 sense/tick)。
# ============================================================

execute if score @s zx.em_hit matches 3.. run return 0
scoreboard players add @s zx.em_hit 1

data modify storage zx:work a set value {target:"@s",type:"fallendream:true_damage",num:0.0}
execute store result storage zx:work a.num double .001 run scoreboard players get #em_d zx.meta
function fallendream:lib/num/plain
data modify storage zx:work a.u0 set from storage zx:work em.u0
data modify storage zx:work a.u1 set from storage zx:work em.u1
data modify storage zx:work a.u2 set from storage zx:work em.u2
data modify storage zx:work a.u3 set from storage zx:work em.u3
data modify storage zx:work a.uncapped set value 1b
function fallendream:internal/attack/submit_skill

# 2 格内的生物同步吃一份等量伤害(不含本身与其它感官者, 避免互相串)
tag @e[tag=zx.em_spl,distance=0..] remove zx.em_spl
execute at @s run tag @e[type=!#fallendream:no_damage,distance=0.01..2,tag=!zx.em_sense] add zx.em_spl
data modify storage zx:work a set value {target:"@e[tag=zx.em_spl,distance=0..]",type:"fallendream:true_damage",num:0.0}
execute store result storage zx:work a.num double .001 run scoreboard players get #em_d zx.meta
function fallendream:lib/num/plain
data modify storage zx:work a.u0 set from storage zx:work em.u0
data modify storage zx:work a.u1 set from storage zx:work em.u1
data modify storage zx:work a.u2 set from storage zx:work em.u2
data modify storage zx:work a.u3 set from storage zx:work em.u3
data modify storage zx:work a.uncapped set value 1b
function fallendream:internal/attack/submit_skill
tag @e[tag=zx.em_spl,distance=0..] remove zx.em_spl

execute at @s run particle minecraft:dust{color:[0.85,0.35,0.45],scale:1.1} ~ ~1 ~ 0.4 0.4 0.4 0.02 10 normal

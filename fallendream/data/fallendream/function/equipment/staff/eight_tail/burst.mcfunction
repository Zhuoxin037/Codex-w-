scoreboard players remove @s zx.et_fox 4
data modify storage manacore:in arg set value {uuid:"",other_mul:0.1}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
# ①.5 圈目标打成标签 —— 「使其附加流火」要按**这批受击者**来挂, 用标签冻结名单
#   ★ 原先是直接把选择器写进 a.target, 只求值一次; 现在结算后还要再用一次, 所以先落标签。
tag @e[tag=zx.et_hit,distance=0..] remove zx.et_hit
tag @e[type=!#fallendream:no_damage,distance=..3] add zx.et_hit
data modify storage zx:work a set value {target:"@e[tag=zx.et_hit,distance=0..]",type:"fallendream:skill",u0:0,u1:0,u2:0,u3:0,num:0.0}
execute store result storage zx:work a.u0 int 1 run scoreboard players get @s manacore.u0
execute store result storage zx:work a.u1 int 1 run scoreboard players get @s manacore.u1
execute store result storage zx:work a.u2 int 1 run scoreboard players get @s manacore.u2
execute store result storage zx:work a.u3 int 1 run scoreboard players get @s manacore.u3
data modify storage zx:work a.num set from storage manacore:out r.damage
data modify storage zx:work a.s2_b_num set value {n:0,d:1}
data modify storage zx:work a.s2_b_num set from storage manacore:out r.s2_b_damage
function fallendream:lib/num/plain
function fallendream:internal/attack/submit_skill
# ② 受到伤害的生物附加「流火」(2026-11-27 补: 文案写了、旧代码没写)
execute if entity @e[tag=zx.et_hit,distance=0..] run function fallendream:tag/mark {target:"@e[tag=zx.et_hit,distance=0..]",mark:"liuhuo"}
tag @e[tag=zx.et_hit,distance=0..] remove zx.et_hit
execute if score @s zx.job matches 1 run function fallendream:profession/mage/add_orb
execute if score @s zx.job matches 2 run function fallendream:profession/berserker/attack
execute if score @s zx.job matches 4 if items entity @s armor.feet *[custom_data~{zx:["ferry"]}] if score @s zx.j_form matches 0 unless score @s zx.j_reborn matches 1.. run function fallendream:batch22/ferry/hit
particle minecraft:flame ~ ~1 ~ 1.0 0.3 1.0 0.03 25 normal

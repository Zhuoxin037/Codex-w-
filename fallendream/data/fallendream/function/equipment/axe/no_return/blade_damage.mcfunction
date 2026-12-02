scoreboard players add @s zx.nr_count 1
function fallendream:lib/uuid
data modify storage manacore:in arg set value {uuid:"",attack_mul:2.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
data modify storage zx:work a set value {target:"@e[tag=zx.nr_target,distance=0..]",type:"fallendream:true_damage",uncapped:1b,u0:0,u1:0,u2:0,u3:0,num:0.0}
execute store result storage zx:work a.u0 int 1 run scoreboard players get @s manacore.u0
execute store result storage zx:work a.u1 int 1 run scoreboard players get @s manacore.u1
execute store result storage zx:work a.u2 int 1 run scoreboard players get @s manacore.u2
execute store result storage zx:work a.u3 int 1 run scoreboard players get @s manacore.u3
data modify storage zx:work a.num set from storage manacore:out r.damage
data modify storage zx:work a.s2_b_num set value {n:0,d:1}
data modify storage zx:work a.s2_b_num set from storage manacore:out r.s2_b_damage
function fallendream:lib/num/plain
function fallendream:internal/attack/submit_skill
# ②.5 每次进入「不归」后的**第一道**血刃: 被它打到的生物附「噬心」
#   ★ zx.nr_count 在 cast 里清零, 本文件首行 +1 ⇒ 第一道时正好是 1。
#   ★ 排在这之后(文档:"血刃时对造成了伤害的生物附加"), 打在伤害结算后。
execute if score @s zx.nr_count matches 1 if entity @e[tag=zx.nr_target,distance=0..] run function fallendream:tag/mark {target:"@e[tag=zx.nr_target,distance=0..]",mark:"shixin"}

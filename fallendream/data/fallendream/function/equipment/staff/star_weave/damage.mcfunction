function fallendream:lib/uuid
data modify storage manacore:in arg set value {uuid:"",max_mana_mul:0.08}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
data modify storage zx:work a set value {target:"@e[tag=zx.weave_edge,distance=0..]",type:"fallendream:skill",uncapped:1b,weave_hit:1b,u0:0,u1:0,u2:0,u3:0,num:0.0}
execute store result storage zx:work a.u0 int 1 run scoreboard players get @s manacore.u0
execute store result storage zx:work a.u1 int 1 run scoreboard players get @s manacore.u1
execute store result storage zx:work a.u2 int 1 run scoreboard players get @s manacore.u2
execute store result storage zx:work a.u3 int 1 run scoreboard players get @s manacore.u3
data modify storage zx:work a.num set from storage manacore:out r.damage
data modify storage zx:work a.s2_b_num set value {n:0,d:1}
data modify storage zx:work a.s2_b_num set from storage manacore:out r.s2_b_damage
function fallendream:lib/num/plain
function fallendream:internal/attack/submit_skill
execute unless score #weave_n zx.meta matches 3 run return 0
function fallendream:lib/uuid
data modify storage manacore:in arg set value {uuid:"",max_mana_mul:0.05}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
data modify storage zx:work a set value {target:"@e[tag=zx.weave_area,distance=0..]",type:"fallendream:skill",uncapped:1b,weave_hit:1b,u0:0,u1:0,u2:0,u3:0,num:0.0}
execute store result storage zx:work a.u0 int 1 run scoreboard players get @s manacore.u0
execute store result storage zx:work a.u1 int 1 run scoreboard players get @s manacore.u1
execute store result storage zx:work a.u2 int 1 run scoreboard players get @s manacore.u2
execute store result storage zx:work a.u3 int 1 run scoreboard players get @s manacore.u3
data modify storage zx:work a.num set from storage manacore:out r.damage
data modify storage zx:work a.s2_b_num set value {n:0,d:1}
data modify storage zx:work a.s2_b_num set from storage manacore:out r.s2_b_damage
function fallendream:lib/num/plain
function fallendream:internal/attack/submit_skill

# ③ 闭环(3 个星点) 且 第一轮 ⇒ 环内**吃了这记额外伤害**的那批附「白昼梦」
#   ★ 必须排在 submit_skill **之后**: 文案是"受到额外伤害的生物", 先挂就变成
#     "将要受伤的生物"; 而且这一发打死的那只也没必要再挂(标签随实体消亡)。
#   ★ 名单就是上一步的 zx.weave_area(area_prepare 圈出的环内), 与额外伤害同一批。
#   ★ 这里 @s 仍是施法者玩家 -> tag/mark 内部的 dream_check 能正常攒「回光」。
execute if score #weave_round zx.meta matches 1 if entity @e[tag=zx.weave_area,distance=0..,limit=1] run function fallendream:tag/mark {target:"@e[tag=zx.weave_area,distance=0..]",mark:"dream"}

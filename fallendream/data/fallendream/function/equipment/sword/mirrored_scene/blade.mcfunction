function fallendream:batch21/shape/prepare
execute as @e[type=!#fallendream:no_damage,distance=..9] run function fallendream:batch21/shape/line
tag @e[tag=zx.s2_scene_landed,distance=..10] remove zx.s2_scene_landed
data modify storage zx:work a set value {target:"@e[tag=zx.s2_hit,distance=..9]",type:"fallendream:skill",uncapped:1b,s2_scene:1b,u0:0,u1:0,u2:0,u3:0,num:0.0}
data modify storage zx:work a.num set from storage zx:work s2_scene_origin.damage
data modify storage zx:work a.s2_b_num set value {n:0,d:1}
data modify storage zx:work a.s2_b_num set from storage zx:work s2_scene_origin.s2_b_damage
data modify storage zx:work a.u0 set from storage zx:work s2_scene_origin.u0
data modify storage zx:work a.u1 set from storage zx:work s2_scene_origin.u1
data modify storage zx:work a.u2 set from storage zx:work s2_scene_origin.u2
data modify storage zx:work a.u3 set from storage zx:work s2_scene_origin.u3
function fallendream:lib/num/plain
function fallendream:internal/attack/submit_skill
# 「白昼梦」（2026-11-27 联动稿）：消耗「本质」的同时给它附「白昼梦」。
#   ★ 必须排在 essence 减本质**之前** —— 减完就不满足 scores={zx.j_ess=1..}，一只都挑不出来。
#   ★ 只在 j_form == 1（同生体形态）给：文案把"消耗本质 + 白昼梦 + 两层侵蚀"写在同一条里。
execute if score @s zx.j_form matches 1 run function fallendream:tag/mark {target:"@e[tag=zx.s2_scene_landed,scores={zx.j_ess=1..},distance=..9]",mark:"dream"}
execute as @e[tag=zx.s2_scene_landed,scores={zx.j_ess=1..},distance=..9] run function fallendream:equipment/sword/mirrored_scene/essence
tag @e[tag=zx.s2_scene_landed,distance=..10] remove zx.s2_scene_landed
tag @e[tag=zx.s2_hit,distance=..10] remove zx.s2_hit
execute rotated ~ 0 positioned ^ ^1 ^4 run particle minecraft:sweep_attack ~ ~ ~ 0 0 3 0 6 force

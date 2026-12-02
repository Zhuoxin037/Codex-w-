# ①.5 本段命中的生物全部记进 zx.et_seg —— 主动"最后一段把流火转夜火"要按累计名单处理
#   ★ 标签只加不清(整个主动打完由 skill 末尾统一清), 所以 X 段打下来的都留着。
$tag @e[type=!#fallendream:no_damage,distance=..$(x)] add zx.et_seg
$data modify storage zx:work a set value {target:"@e[tag=zx.et_seg,distance=0..]",type:"fallendream:skill",uncapped:1b,u0:$(u0),u1:$(u1),u2:$(u2),u3:$(u3),num:0.0}
data modify storage zx:work a.num set from storage zx:work fox8.damage
data modify storage zx:work a.s2_b_num set value {n:0,d:1}
data modify storage zx:work a.s2_b_num set from storage zx:work fox8.s2_b_damage
function fallendream:lib/num/plain
data modify storage zx:work fox8.attack set from storage zx:work a
scoreboard players operation #fox8_left zx.meta = #fox8_x zx.meta
function fallendream:equipment/staff/eight_tail/repeat

# ============================================================
# fallendream:equipment/axe/grave_tablet/fan_one —— 扇形单目标结算（@s = 目标）
# 伤害用 cast ⑤ 预算好的 gt.f3（基础攻击力 ×3 真实伤害）。
# ============================================================
data modify storage zx:work a set value {target:"@s",type:"fallendream:true_damage"}
data modify storage zx:work a.num set from storage zx:work gt.f3
data modify storage zx:work a.s2_b_num set value {n:0,d:1}
data modify storage zx:work a.s2_b_num set from storage zx:work gt.s2_b_f3
function fallendream:lib/num/plain
data modify storage zx:work a.u0 set from storage zx:work gt.u0
data modify storage zx:work a.u1 set from storage zx:work gt.u1
data modify storage zx:work a.u2 set from storage zx:work gt.u2
data modify storage zx:work a.u3 set from storage zx:work gt.u3
function fallendream:internal/attack/submit_skill
execute at @s run particle minecraft:dust{color:[0.2,0.75,0.85],scale:1.1} ~ ~1 ~ 0.4 0.4 0.4 0.02 10 normal

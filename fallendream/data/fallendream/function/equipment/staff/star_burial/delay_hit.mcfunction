$execute unless entity @e[type=!#fallendream:no_damage,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},distance=0..,limit=1] run return 0
data modify storage zx:work a set from entity @s data
$data modify storage zx:work a.target set value "@e[type=!#fallendream:no_damage,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},distance=0..,limit=1]"
data modify storage zx:work a.type set value "fallendream:true_damage"
data modify storage zx:work a.uncapped set value 1b
function fallendream:lib/num/plain
function fallendream:internal/attack/submit_extra
# ② 提前引爆: 受到这次真实伤害的生物附「噬心」
#   ★ 只有 burial_early=1b（detonate_owned 打的标记，explode 随快照传下来）才给;
#     到点自动引爆 / 目标死亡引爆都不给。
#   ★ 排在 submit_extra 之后 —— 文案是"受到这次真实伤害的生物"。
$execute if data entity @s data{burial_early:1b} if entity @e[type=!#fallendream:no_damage,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},distance=0..,limit=1] run function fallendream:tag/mark {target:"@e[type=!#fallendream:no_damage,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},distance=0..,limit=1]",mark:"shixin"}

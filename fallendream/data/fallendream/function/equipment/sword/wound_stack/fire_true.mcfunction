# ============================================================
# fallendream:equipment/sword/wound_stack/fire_true —— 积伤：半血时的「那一个」改真实伤害
# ------------------------------------------------------------
# 【执行者】施法者(玩家)   【入参】zx:work wsk.dmg（与普通段同一个冻结值）
# 【文案(2026-11-27)】"施放时自身生命值低于一半，则对受击生物中最近的一个附有「噬心」
#   的生物改为造成真实伤害。"
# 【为什么单独一发】普通段用 `tag=!zx.wsk_tx` 把这个人摘掉了, 两段加起来正好是
#   "每个受击者各吃一次", 不会重复也不会漏。
# ============================================================

execute unless entity @e[tag=zx.wsk_tx,distance=0..,limit=1] run return 0

data modify storage zx:work a set value {target:"@e[tag=zx.wsk_tx,distance=0..]",damage:0.0,type:"fallendream:true_damage",uncapped:1b,u0:0,u1:0,u2:0,u3:0,num:0.0}
execute if data storage zx:config damage_type run data modify storage zx:work a.type set from storage zx:config damage_type
data modify storage zx:work a.damage set from storage zx:work wsk.dmg
data modify storage zx:work a.num set from storage zx:work wsk.dmg
execute store result storage zx:work a.u0 int 1 run scoreboard players get @s manacore.u0
execute store result storage zx:work a.u1 int 1 run scoreboard players get @s manacore.u1
execute store result storage zx:work a.u2 int 1 run scoreboard players get @s manacore.u2
execute store result storage zx:work a.u3 int 1 run scoreboard players get @s manacore.u3
function fallendream:lib/num/plain
execute at @s run function fallendream:internal/attack/submit_skill

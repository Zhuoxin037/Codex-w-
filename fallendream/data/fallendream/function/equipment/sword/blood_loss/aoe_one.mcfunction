# ============================================================
# fallendream:equipment/sword/blood_loss/aoe_one —— 超限·失血范围段的「流失 5%」
# ------------------------------------------------------------
# @s = 被波及的生物
# 【5% 按谁算】按**它自己**的最大生命值(不是施法者的), 所以只能逐只算。
# 【为什么单独一发 true_damage】"流失"不吃减伤/增伤; 用 true_damage + uncapped
#   保证同刻叠加不被无敌帧吞掉。
# 【归因】执行者已经是生物, 拿不到施法者 ⇒ 用 aoe_full 先拍下的 zx:work ba.u0..u3。
# ============================================================

execute store result storage zx:work ao.hp double 1.0 run attribute @s minecraft:max_health get
data modify storage zx:work a set value {fixed:1b,target:"@s",type:"fallendream:true_damage"}
data modify storage zx:work a.num set value 0.0
execute store result storage zx:work a.num double 0.05 run data get storage zx:work ao.hp
function fallendream:lib/num/plain
data modify storage zx:work a.u0 set from storage zx:work ba.u0
data modify storage zx:work a.u1 set from storage zx:work ba.u1
data modify storage zx:work a.u2 set from storage zx:work ba.u2
data modify storage zx:work a.u3 set from storage zx:work ba.u3
data modify storage zx:work a.uncapped set value 1b
function fallendream:internal/attack/submit_skill

execute at @s run particle minecraft:dust{color:[0.6,0.02,0.05],scale:1.4} ~ ~1 ~ 0.4 0.5 0.4 0.02 12 normal

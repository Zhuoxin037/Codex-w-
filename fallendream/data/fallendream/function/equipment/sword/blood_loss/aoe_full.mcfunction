# ============================================================
# fallendream:equipment/sword/blood_loss/aoe_full —— 超限·失血: 满 5 层的那一发范围段
# ------------------------------------------------------------
# 【谁调用它】cast ⑨.5   【执行者】施法的玩家
# 【原文】"若本次消耗了 5 层「心血」，则使其 3 格内的全部生物受到一次相等的真实伤害
#   并附加「噬心」，且都将会流失 5% 生命值。"
# 【"相等"】= 与主目标那一发完全相同的伤害(直接取 manacore:out r.damage 的现值,
#   不重新 calc, 否则会按"当前生命"再算一遍, 数值就不相等了)。
# 【范围】以主目标为心、3 格内全部活体(含主目标自己 —— 原文"其 3 格内的全部生物")。
# 【流失 5%】原文没给时长, 按**即时**结算(一次真实伤害), 不走逐秒。
# ============================================================

tag @e[tag=zx.bld_aoe,distance=0..] remove zx.bld_aoe
execute at @e[tag=zx.bld_tgt,distance=0..,limit=1] run tag @e[type=!#fallendream:no_damage,distance=0..3] add zx.bld_aoe
execute unless entity @e[tag=zx.bld_aoe,distance=0..,limit=1] run return 0

# ① 同额真实伤害
data modify storage zx:in arg set value {target:"",damage:0.0}
data modify storage zx:in arg.target set value "@e[tag=zx.bld_aoe,distance=0..]"
data modify storage zx:in arg.damage set from storage manacore:out r.damage
data modify storage zx:in arg.s2_b_damage set value {n:0,d:1}
data modify storage zx:in arg.s2_b_damage set from storage manacore:out r.s2_b_damage
data modify storage zx:in arg.type set value "fallendream:true_damage"
execute at @s run function fallendream:internal/attack/api_skill

# ② 附加「噬心」(执行者仍是玩家 -> 来源归属正确)
function fallendream:tag/mark {target:"@e[tag=zx.bld_aoe,distance=0..]",mark:"shixin"}

# ③ 流失 5% 最大生命(逐只算, 每只按自己的最大生命)
data modify storage zx:work ba.u0 set from entity @s UUID[0]
data modify storage zx:work ba.u1 set from entity @s UUID[1]
data modify storage zx:work ba.u2 set from entity @s UUID[2]
data modify storage zx:work ba.u3 set from entity @s UUID[3]
execute as @e[tag=zx.bld_aoe,distance=0..] at @s run function fallendream:equipment/sword/blood_loss/aoe_one

tag @e[tag=zx.bld_aoe,distance=0..] remove zx.bld_aoe

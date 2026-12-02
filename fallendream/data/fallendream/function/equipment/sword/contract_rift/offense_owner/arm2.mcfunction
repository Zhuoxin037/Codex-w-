# ============================================================
# fallendream:equipment/sword/contract_rift/offense_owner/arm2 —— 超限·裂契: 排第二段延时
# ------------------------------------------------------------
# 【谁调用它】offense_owner/victim_body(第一段 delay_new 之后)
# 【位置】调用点已经 `at <目标>`, 所以这里直接 summon, 不再切坐标
# 【伤害】基础攻击力 ×2, 真实伤害, uncapped(同刻叠加不被无敌帧吞)
# ============================================================

function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0

data modify storage manacore:in arg set value {uuid:"",attack_mul:2.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc

data modify storage zx:work cr_delay.num set from storage manacore:out r.damage
data modify storage zx:work cr_delay.s2_b_num set value {n:0,d:1}
data modify storage zx:work cr_delay.s2_b_num set from storage manacore:out r.s2_b_damage
data modify storage zx:work cr_delay.type set value "fallendream:true_damage"
data modify storage zx:work cr_delay.uncapped set value 1b

function fallendream:equipment/sword/contract_rift/delay_new2

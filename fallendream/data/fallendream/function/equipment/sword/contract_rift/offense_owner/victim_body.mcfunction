function fallendream:lib/uuid
# 原版 ×3.5 / 超限 ×6(2026-12-02)
scoreboard players set #cr_am zx.meta 35
execute if data storage zx:work cr_delay{ol:1b} run scoreboard players set #cr_am zx.meta 60
data modify storage manacore:in arg set value {uuid:"",attack_mul:3.5}
execute store result storage manacore:in arg.attack_mul double 0.1 run scoreboard players get #cr_am zx.meta
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
data modify storage zx:work cr_delay.num set from storage manacore:out r.damage
data modify storage zx:work cr_delay.s2_b_num set value {n:0,d:1}
data modify storage zx:work cr_delay.s2_b_num set from storage manacore:out r.s2_b_damage
data modify storage zx:work cr_delay.type set value "fallendream:skill"
data modify storage zx:work cr_delay.uncapped set value 1b
$execute at $(vx_uuid) run function fallendream:equipment/sword/contract_rift/delay_new

# 超限: 再排一次 1 秒后的 ×2 基础攻击力真伤(打完补一层「侵蚀」)
$execute if data storage zx:work cr_delay{ol:1b} at $(vx_uuid) run function fallendream:equipment/sword/contract_rift/offense_owner/arm2
function fallendream:equipment/sword/contract_rift/heal_body_find with storage zx:work cr_delay

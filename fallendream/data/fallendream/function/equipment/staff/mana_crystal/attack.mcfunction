execute unless score @s zx.job matches 1 run tellraw @s {"text":"当前职业无法使用这件专属装备。","color":"red"}
execute unless score @s zx.job matches 1 run return fail
function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return fail
function fallendream:equipment/staff/gate
execute unless score #st_gate zx.meta matches 1 run return fail
data modify storage manacore:in arg set value {uuid:"",skill:"fallendream:mana_crystal_attack",mana:35.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/skill/check
execute unless data storage manacore:out r{success:1b} run return fail
data modify storage manacore:in arg set value {uuid:"",value:35.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function fallendream:lib/mana/pay
execute unless data storage manacore:out r{success:1b} run return fail
data modify storage manacore:in arg set value {uuid:"",attack_mul:0.0,custom_damage:0.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
function fallendream:profession/mage/tally
scoreboard players operation #jcrbase zx.meta = #jorbs zx.meta
scoreboard players set #jcr_three zx.meta 3
scoreboard players operation #jcrbase zx.meta *= #jcr_three zx.meta
data modify storage manacore:in arg set value {uuid:"",attack_mul:0.0,custom_damage:0.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
execute store result storage manacore:in arg.custom_damage double 1 run scoreboard players get #jcrbase zx.meta
function manacore:api/damage/calc
data modify storage zx:work ball set value {dmg:0.0,style:"mana_crystal",hit:"fallendream:profession/ball_hit/mana_crystal"}
data modify storage zx:work ball.dmg set from storage manacore:out r.damage
data modify storage zx:work ball.s2_b_dmg set value {n:0,d:1}
data modify storage zx:work ball.s2_b_dmg set from storage manacore:out r.s2_b_damage
function fallendream:equipment/staff/attack

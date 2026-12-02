execute if score @s zx.wp_until > #now manacore.meta run return run function fallendream:equipment/staff/world_parting/switch
function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return fail
data modify storage manacore:in arg set value {uuid:"",skill:"fallendream:world_parting",mana:450.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/skill/check
execute unless data storage manacore:out r{success:1b} run return fail
data modify storage manacore:in arg set value {uuid:"",value:450.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function fallendream:lib/mana/pay
execute unless data storage manacore:out r{success:1b} run return fail
data modify storage manacore:in arg set value {uuid:"",skill:"fallendream:world_parting",cooldown_seconds:70.0,reduce:1b}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/cooldown/start
scoreboard players operation @s zx.wp_until = #now manacore.meta
scoreboard players add @s zx.wp_until 240
scoreboard players set @s zx.wp_switch 0
# 「隔世期间第一次触发双印附白昼梦」的轮次标记: 每次进入隔世重置
tag @s remove zx.wp_dmed

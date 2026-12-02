function fallendream:lib/uuid
data modify storage manacore:in arg set value {uuid:""}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/mana/get
execute store result storage manacore:in arg.value double 0.0000100000 run data get storage manacore:out r.max 1000
function manacore:api/mana/add

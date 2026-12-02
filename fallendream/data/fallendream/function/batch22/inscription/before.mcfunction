function fallendream:lib/uuid
data modify storage manacore:in arg set value {uuid:""}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/mana/get
execute store result score @s zx.b22_pre run data get storage manacore:out r.value 1000

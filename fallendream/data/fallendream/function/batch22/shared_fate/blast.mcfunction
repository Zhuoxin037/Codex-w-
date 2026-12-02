function fallendream:lib/uuid
data modify storage manacore:in arg set value {uuid:"",max_mana_mul:0.1}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
data modify storage zx:b22 blast.owner set from storage zx:data self.uuid
function manacore:api/damage/calc
data modify storage zx:b22 blast.amount set from storage manacore:out r.damage
function fallendream:batch22/shared_fate/hit with storage zx:b22 blast

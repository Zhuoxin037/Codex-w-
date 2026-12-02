scoreboard players operation #delta zx.meta = #want zx.meta
scoreboard players operation #delta zx.meta -= @s zx.b22_slot
data modify storage manacore:in arg set value {uuid:"",key:"formation_limit"}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
execute store result storage manacore:in arg.value double 1 run scoreboard players get #delta zx.meta
function manacore:api/stats/add
scoreboard players operation @s zx.b22_slot = #want zx.meta

scoreboard players operation #delta zx.meta = #record_want zx.meta
scoreboard players operation #delta zx.meta -= @s zx.b22_recordmm
data modify storage manacore:in arg set value {key:"max_mana"}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
execute store result storage manacore:in arg.value double 0.001 run scoreboard players get #delta zx.meta
function manacore:api/stats/add
scoreboard players operation @s zx.b22_recordmm = #record_want zx.meta

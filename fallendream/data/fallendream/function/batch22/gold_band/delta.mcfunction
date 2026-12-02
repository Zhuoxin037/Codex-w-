function fallendream:lib/uuid
scoreboard players operation #banddiff zx.meta = #band zx.meta
scoreboard players operation #banddiff zx.meta -= @s zx.b22_band
data modify storage manacore:in arg set value {key:"base_attack"}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
execute store result storage manacore:in arg.value double 0.001 run scoreboard players get #banddiff zx.meta
function manacore:api/stats/add
data modify storage manacore:in arg.key set value "max_mana"
execute store result storage manacore:in arg.value double 0.005 run scoreboard players get #banddiff zx.meta
function manacore:api/stats/add
execute if score @s zx.b22_band matches 1.. run attribute @s minecraft:attack_damage modifier remove fallendream:gold_band
scoreboard players operation @s zx.b22_band = #band zx.meta
execute store result storage zx:b22 band.value double 0.001 run scoreboard players get #band zx.meta
execute if score #band zx.meta matches 1.. run function fallendream:batch22/gold_band/native with storage zx:b22 band

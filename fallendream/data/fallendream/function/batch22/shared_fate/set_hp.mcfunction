scoreboard players operation #delta zx.meta = #want zx.meta
scoreboard players operation #delta zx.meta -= @s zx.b22_fhp
data modify storage manacore:in arg set value {key:"max_health"}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
execute store result storage manacore:in arg.value double 0.001 run scoreboard players get #delta zx.meta
function manacore:api/stats/add
scoreboard players operation @s zx.b22_fhp = #want zx.meta
attribute @s minecraft:max_health modifier remove fallendream:fate_hp
execute store result storage zx:b22 attr.value double 0.001 run scoreboard players get #want zx.meta
execute unless score #want zx.meta matches 0 run function fallendream:batch22/shared_fate/native_hp with storage zx:b22 attr

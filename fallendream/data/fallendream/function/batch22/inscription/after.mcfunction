function fallendream:lib/uuid
data modify storage manacore:in arg set value {uuid:""}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/mana/get
execute store result score @s zx.b22_record run data get storage manacore:out r.value 1000
scoreboard players operation @s zx.b22_record -= @s zx.b22_pre
scoreboard players operation @s zx.b22_recend = #now manacore.meta
scoreboard players add @s zx.b22_recend 320

data modify storage zx:b22 player.uuid set from storage zx:data self.uuid
function fallendream:batch22/inscription/save with storage zx:b22 player

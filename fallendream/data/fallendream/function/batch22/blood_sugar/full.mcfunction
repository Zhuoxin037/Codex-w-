scoreboard players set @s zx.b22_sugar 0
scoreboard players set #heal_pt zx.meta 1024
function fallendream:lib/heal
scoreboard players operation #expiry zx.meta = #now manacore.meta
scoreboard players add #expiry zx.meta 320
execute if score @s zx.j_b_t1 > #now manacore.meta run scoreboard players operation @s zx.j_b_t1 = #expiry zx.meta
execute if score @s zx.j_b_t2 > #now manacore.meta run scoreboard players operation @s zx.j_b_t2 = #expiry zx.meta
execute if score @s zx.j_b_t3 > #now manacore.meta run scoreboard players operation @s zx.j_b_t3 = #expiry zx.meta

function fallendream:lib/uuid
data modify storage zx:b22 player.uuid set from storage zx:data self.uuid
function fallendream:batch22/blood_sugar/extend with storage zx:b22 player

execute if score @s zx.b22_res_end > #now manacore.meta run effect give @s minecraft:resistance 16 2 true
execute if score @s zx.b22_res_end > #now manacore.meta run scoreboard players operation @s zx.b22_res_end = #expiry zx.meta

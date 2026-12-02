data modify storage manacore:in arg set value {key:"max_health"}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/stats/get
execute store result score #raw zx.meta run data get storage manacore:out r.value 1000
scoreboard players add @s zx.b22_fhp 0
scoreboard players operation #raw zx.meta -= @s zx.b22_fhp
scoreboard players operation #mp_src zx.meta = #raw zx.meta
scoreboard players operation #mp_src zx.meta += #raw zx.meta
execute if score @s zx.j_form matches 0 run scoreboard players remove #mp_src zx.meta 11000
execute if score @s zx.j_form matches 1 run scoreboard players add #mp_src zx.meta 11000
scoreboard players set #mp_mul zx.meta 600
execute if score @s zx.j_reborn matches 1.. run scoreboard players operation #mp_src zx.meta = #raw zx.meta
execute if score @s zx.j_reborn matches 1.. run scoreboard players set #mp_mul zx.meta 800
function fallendream:lib/math/mul_permille
scoreboard players operation #want zx.meta = #mp_out zx.meta
scoreboard players operation #want zx.meta -= #raw zx.meta
execute unless score #want zx.meta = @s zx.b22_fhp run function fallendream:batch22/shared_fate/set_hp

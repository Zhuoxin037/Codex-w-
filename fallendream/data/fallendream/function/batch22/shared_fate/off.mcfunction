function fallendream:lib/uuid
tag @s remove zx.b22_fate
scoreboard players set #want zx.meta 0
execute if score @s zx.b22_fmm matches -2147483648.. run function fallendream:batch22/shared_fate/set_mm
scoreboard players set #want zx.meta 0
execute if score @s zx.b22_fat matches -2147483648.. run function fallendream:batch22/shared_fate/set_at
scoreboard players set #want zx.meta 0
execute if score @s zx.b22_fhp matches -2147483648.. run function fallendream:batch22/shared_fate/set_hp
scoreboard players set #want zx.meta 0
execute if score @s zx.b22_frg matches -2147483648.. run function fallendream:batch22/shared_fate/set_rg

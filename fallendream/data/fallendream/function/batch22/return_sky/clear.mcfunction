scoreboard players reset @s zx.b22_sky
scoreboard players reset @s zx.b22_flip
scoreboard players reset @s zx.b22_orb0
scoreboard players reset @s zx.b22_orb1
scoreboard players reset @s zx.b22_orb2

scoreboard players set #sky_want zx.meta 0
execute if score @s zx.b22_skymm matches -2147483648.. unless score @s zx.b22_skymm matches 0 run function fallendream:batch22/return_sky/apply

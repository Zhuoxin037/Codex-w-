function fallendream:batch22/return_sky/count
execute if score @s zx.b22_sky matches 3 run return run function fallendream:batch22/return_sky/burst
execute unless score @s zx.b22_orb0 > #now manacore.meta run return run function fallendream:batch22/return_sky/layer0
execute unless score @s zx.b22_orb1 > #now manacore.meta run return run function fallendream:batch22/return_sky/layer1
execute unless score @s zx.b22_orb2 > #now manacore.meta run return run function fallendream:batch22/return_sky/layer2

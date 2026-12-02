execute unless entity @s[type=#fallendream:living] run return 0
execute if entity @s[nbt={Health:0.0f}] run return 0
execute unless entity @s[tag=zx.b22_outcry] store success score #outcry_added zx.meta run attribute @s minecraft:attack_damage modifier add fallendream:outcry -0.3 add_multiplied_base
execute unless entity @s[tag=zx.b22_outcry] unless score #outcry_added zx.meta matches 1 run return 0
tag @s add zx.b22_outcry
scoreboard players operation @s zx.b22_cryend = #now manacore.meta
scoreboard players add @s zx.b22_cryend 160

advancement revoke @s only fallendream:equipment/batch22_hurt
execute if items entity @s armor.feet *[custom_data~{zx:["quick_stride"]}] run execute unless score @s zx.b22_stridecd > #now manacore.meta run function fallendream:batch22/quick_stride/start
execute if score @s zx.job matches 2 if items entity @s armor.feet *[custom_data~{zx:["steadfast"]}] run function fallendream:batch22/steadfast/hurt

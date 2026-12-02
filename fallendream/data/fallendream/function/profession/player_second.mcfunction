function fallendream:profession/stats
execute if score @s zx.job matches 1 run function fallendream:profession/mage/regen
execute if score @s zx.job matches 4 run function fallendream:profession/twin/second
execute if score @s zx.j_bloom matches 1 run function fallendream:profession/mage/bloom
scoreboard players enable @s zx.prophecy_tg

function fallendream:profession/protection_cleanup

execute if score @s zx.job matches 1 if items entity @s armor.chest *[custom_data~{zx:["empty_case"]}] if score @s zx.b22_empty matches 1 run function fallendream:batch22/empty_case/regen

execute if score @s zx.job matches 1 if items entity @s armor.legs *[custom_data~{zx:["plentitude"]}] if score @s zx.b22_full matches 160 run function fallendream:batch22/plentitude/regen

execute if score @s zx.job matches 4 if items entity @s armor.feet *[custom_data~{zx:["ferry"]}] if score @s zx.j_reborn matches 1.. run function fallendream:batch22/ferry/exception

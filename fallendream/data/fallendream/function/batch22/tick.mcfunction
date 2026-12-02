# 每玩家独立状态

execute if score @s zx.job matches 2 if items entity @s armor.head *[custom_data~{zx:["gold_band"]}] unless entity @s[tag=zx.b22_gold_band] run function fallendream:batch22/gold_band/wear
execute if entity @s[tag=zx.b22_gold_band] unless items entity @s armor.head *[custom_data~{zx:["gold_band"]}] run function fallendream:batch22/gold_band/off

execute if score @s zx.job matches 2 if items entity @s armor.chest *[custom_data~{zx:["blood_sugar"]}] unless entity @s[tag=zx.b22_blood_sugar] run function fallendream:batch22/blood_sugar/wear
execute if entity @s[tag=zx.b22_blood_sugar] unless items entity @s armor.chest *[custom_data~{zx:["blood_sugar"]}] run function fallendream:batch22/blood_sugar/off

execute if score @s zx.job matches 2 if items entity @s armor.feet *[custom_data~{zx:["steadfast"]}] unless entity @s[tag=zx.b22_steadfast] run function fallendream:batch22/steadfast/wear
execute if entity @s[tag=zx.b22_steadfast] unless items entity @s armor.feet *[custom_data~{zx:["steadfast"]}] run function fallendream:batch22/steadfast/off

execute if score @s zx.job matches 1 if items entity @s armor.chest *[custom_data~{zx:["empty_case"]}] run function fallendream:batch22/empty_case/check

execute if score @s zx.b22_empty matches -2147483648.. unless items entity @s armor.chest *[custom_data~{zx:["empty_case"]}] run function fallendream:batch22/empty_case/clear

execute if score @s zx.b22_sky matches -2147483648.. unless items entity @s armor.head *[custom_data~{zx:["return_sky"]}] run function fallendream:batch22/return_sky/clear

execute if score @s zx.job matches 1 if items entity @s armor.head *[custom_data~{zx:["return_sky"]}] run function fallendream:batch22/return_sky/tick

execute if items entity @s armor.feet *[custom_data~{zx:["quick_stride"]}] run function fallendream:batch22/quick_stride/tick

execute if score @s zx.b22_stride matches -2147483648.. unless items entity @s armor.feet *[custom_data~{zx:["quick_stride"]}] run function fallendream:batch22/quick_stride/clear

execute if score @s zx.job matches 1 if items entity @s armor.legs *[custom_data~{zx:["plentitude"]}] run function fallendream:batch22/plentitude/tick

execute if score @s zx.b22_full matches -2147483648.. unless items entity @s armor.legs *[custom_data~{zx:["plentitude"]}] run function fallendream:batch22/plentitude/clear

execute if score @s zx.job matches 2 if items entity @s armor.head *[custom_data~{zx:["gold_band"]}] run function fallendream:batch22/gold_band/tick

execute if score @s zx.b22_recend matches -2147483648.. unless items entity @s armor.chest *[custom_data~{zx:["inscription"]}] run function fallendream:batch22/inscription/clear

execute if score @s zx.job matches 4 if items entity @s armor.chest *[custom_data~{zx:["shared_fate"]}] run function fallendream:batch22/shared_fate/worn

execute if entity @s[tag=zx.b22_fate] unless items entity @s armor.chest *[custom_data~{zx:["shared_fate"]}] run function fallendream:batch22/shared_fate/off

execute if score @s zx.job matches 4 if items entity @s armor.legs *[custom_data~{zx:["link_thread"]}] run function fallendream:batch22/link_thread/tick

execute if score @s zx.b22_link matches -2147483648.. unless items entity @s armor.legs *[custom_data~{zx:["link_thread"]}] run function fallendream:batch22/link_thread/clear

execute if score @s zx.job matches 2 if items entity @s armor.feet *[custom_data~{zx:["steadfast"]}] run function fallendream:batch22/steadfast/tick

execute if score @s zx.b22_low matches -2147483648.. unless items entity @s armor.feet *[custom_data~{zx:["steadfast"]}] run function fallendream:batch22/steadfast/clear

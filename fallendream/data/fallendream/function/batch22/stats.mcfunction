execute if items entity @s armor.head *[custom_data~{zx:["plain_crown"]}] run scoreboard players add #s2_want_mana zx.meta 20
execute if items entity @s armor.chest *[custom_data~{zx:["bare_plate"]}] run scoreboard players add #s2_want_mana zx.meta 30
execute if items entity @s armor.feet *[custom_data~{zx:["quick_stride"]}] run scoreboard players add #s2_want_mana zx.meta 60
execute if score @s zx.job matches 1 if items entity @s armor.chest *[custom_data~{zx:["empty_case"]}] run scoreboard players add #s2_want_mana zx.meta 190
execute if score @s zx.job matches 3 if items entity @s armor.legs *[custom_data~{zx:["quiet_song"]}] run scoreboard players add #s2_want_mana zx.meta 180
execute if score @s zx.job matches 3 if items entity @s armor.head *[custom_data~{zx:["outcry"]}] run scoreboard players add #s2_want_mana zx.meta 80
execute if score @s zx.job matches 1 if items entity @s armor.legs *[custom_data~{zx:["plentitude"]}] run scoreboard players add #s2_want_mana zx.meta 90
execute if score @s zx.job matches 4 if items entity @s armor.feet *[custom_data~{zx:["ferry"]}] run scoreboard players add #s2_want_mana zx.meta 80
execute if score @s zx.job matches 2 if items entity @s armor.feet *[custom_data~{zx:["steadfast"]}] run scoreboard players add #s2_want_mana zx.meta 90
execute if score @s zx.job matches 4 if items entity @s armor.legs *[custom_data~{zx:["link_thread"]}] run scoreboard players add #s2_want_mana zx.meta 80
execute if items entity @s armor.head *[custom_data~{zx:["plain_crown"]}] run scoreboard players add #s2_want_hp zx.meta 2
execute if items entity @s armor.head *[custom_data~{zx:["plain_crown"]}] run scoreboard players add #s2_want_atk zx.meta 1
execute if score @s zx.job matches 4 if items entity @s armor.feet *[custom_data~{zx:["ferry"]}] run execute if score @s zx.j_reborn matches 1.. run scoreboard players add #s2_want_mana zx.meta 80

scoreboard players set #want zx.meta 0
execute if score @s zx.job matches 3 if items entity @s armor.legs *[custom_data~{zx:["quiet_song"]}] run scoreboard players set #want zx.meta 1
scoreboard players add @s zx.b22_slot 0
execute unless score @s zx.b22_slot = #want zx.meta run function fallendream:batch22/quiet_song/apply



scoreboard players set #record_want zx.meta 0
execute if score @s zx.job matches 3 if items entity @s armor.chest *[custom_data~{zx:["inscription"]}] if score @s zx.b22_recend > #now manacore.meta run scoreboard players operation #record_want zx.meta = @s zx.b22_record
scoreboard players add @s zx.b22_recordmm 0
execute unless score @s zx.b22_recordmm = #record_want zx.meta run function fallendream:batch22/inscription/stat

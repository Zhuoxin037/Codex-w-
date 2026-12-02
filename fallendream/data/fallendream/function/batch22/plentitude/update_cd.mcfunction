function fallendream:lib/uuid
function fallendream:upgrade/api/bonus_held
scoreboard players set #cdr zx.meta 0
scoreboard players set #t zx.meta 0
execute store result score #t zx.meta run data get storage zx:out r.cd 1000
scoreboard players operation #cdr zx.meta -= #t zx.meta
execute if score #cdr zx.meta matches ..-1 run scoreboard players set #cdr zx.meta 0
execute if score @s zx.job matches 1 if items entity @s armor.legs *[custom_data~{zx:["plentitude"]}] if score @s zx.b22_full matches 160 run scoreboard players add #cdr zx.meta 80
execute if score #cdr zx.meta matches 1001.. run scoreboard players set #cdr zx.meta 1000
execute unless score #cdr zx.meta = @s zx.cdr run function fallendream:upgrade/api/cd_stat

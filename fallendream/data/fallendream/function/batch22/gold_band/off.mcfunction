attribute @s minecraft:max_health modifier remove fallendream:gold_band
tag @s remove zx.b22_gold_band

scoreboard players set #band zx.meta 0
execute if score @s zx.b22_band matches 1.. run function fallendream:batch22/gold_band/delta
scoreboard players reset @s zx.b22_loss1
scoreboard players reset @s zx.b22_loss2
scoreboard players reset @s zx.b22_loss3

scoreboard players reset @s zx.b22_extra
function fallendream:lib/uuid
data modify storage zx:b22 player.uuid set from storage zx:data self.uuid
function fallendream:batch22/gold_band/forget_extra with storage zx:b22 player

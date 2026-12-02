scoreboard players add @s zx.b22_sugar 0
scoreboard players operation @s zx.b22_sugar += @s zx.b22_loss
function fallendream:lib/max_health_score
execute if score @s zx.b22_sugar >= #max_hp zx.meta run function fallendream:batch22/blood_sugar/full

scoreboard players add @s zx.b22_extra 0
execute if score @s zx.b22_extra matches ..-1 run scoreboard players set @s zx.b22_extra 0
scoreboard players operation #band zx.meta = @s zx.b22_extra
execute if score @s zx.j_b_t1 > #now manacore.meta run scoreboard players operation #band zx.meta += @s zx.b22_loss1
execute if score @s zx.j_b_t2 > #now manacore.meta run scoreboard players operation #band zx.meta += @s zx.b22_loss2
execute if score @s zx.j_b_t3 > #now manacore.meta run scoreboard players operation #band zx.meta += @s zx.b22_loss3
scoreboard players add @s zx.b22_band 0
execute unless score @s zx.b22_band = #band zx.meta run function fallendream:batch22/gold_band/delta

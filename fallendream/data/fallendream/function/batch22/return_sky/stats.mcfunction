function fallendream:profession/mage/tally
scoreboard players set #ball_rate zx.meta -40
execute if score @s zx.b22_flip > #now manacore.meta run scoreboard players set #ball_rate zx.meta 40
scoreboard players operation #ball_rate zx.meta *= #jorbs zx.meta
scoreboard players operation #sky_want zx.meta = #ball_rate zx.meta
scoreboard players set #layer zx.meta 80
scoreboard players operation #layer zx.meta *= @s zx.b22_sky
scoreboard players operation #sky_want zx.meta += #layer zx.meta
scoreboard players add @s zx.b22_skymm 0
execute unless score @s zx.b22_skymm = #sky_want zx.meta run function fallendream:batch22/return_sky/apply

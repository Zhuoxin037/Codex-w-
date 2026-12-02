function fallendream:profession/mage/tally
execute if score #jorbs zx.meta matches 3.. unless score @s zx.b22_full matches 160 run function fallendream:batch22/plentitude/charge
execute if score #jorbs zx.meta matches ..2 if score @s zx.b22_full matches 160 run function fallendream:batch22/plentitude/burst
execute if score #jorbs zx.meta matches ..2 run scoreboard players set @s zx.b22_full 0

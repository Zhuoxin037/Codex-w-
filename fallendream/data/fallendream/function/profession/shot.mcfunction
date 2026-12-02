advancement revoke @s only fallendream:profession/shot
execute if score @s zx.job matches 2 run function fallendream:profession/berserker/attack
execute if score @s zx.job matches 4 if items entity @s armor.feet *[custom_data~{zx:["ferry"]}] if score @s zx.j_form matches 0 unless score @s zx.j_reborn matches 1.. run function fallendream:batch22/ferry/hit

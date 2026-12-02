execute unless score @s zx.wp_red > #now manacore.meta unless score @s zx.wp_white > #now manacore.meta run return 0
scoreboard players set #vis_red_end zx.meta 0
scoreboard players set #vis_white_end zx.meta 0
execute if score @s zx.wp_red > #now manacore.meta run scoreboard players operation #vis_red_end zx.meta = @s zx.wp_red
execute if score @s zx.wp_white > #now manacore.meta run scoreboard players operation #vis_white_end zx.meta = @s zx.wp_white
$execute as @e[type=#fallendream:living,distance=0..,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},limit=1] run function fallendream:tag/weapon_double_target

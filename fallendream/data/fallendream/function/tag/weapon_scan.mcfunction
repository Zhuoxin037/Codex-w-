# Read the real markers for this dimension. Reset only the previous recipients.
scoreboard players reset @e[distance=0..,tag=zx.icon_linked] zx.icon_star
scoreboard players reset @e[distance=0..,tag=zx.icon_linked] zx.icon_oath
scoreboard players reset @e[distance=0..,tag=zx.icon_linked] zx.icon_host
scoreboard players reset @e[distance=0..,tag=zx.icon_linked] zx.icon_red
scoreboard players reset @e[distance=0..,tag=zx.icon_linked] zx.icon_white
tag @e[distance=0..,tag=zx.icon_linked] remove zx.icon_linked
tag @e[distance=0..,tag=zx.icon_echo] remove zx.icon_echo
execute as @e[type=minecraft:marker,distance=0..,tag=zx.weave_mark] if score @s zx.weave_until > #now manacore.meta at @s run function fallendream:tag/weapon_star with entity @s data
execute as @e[type=minecraft:marker,distance=0..,tag=zx.cr_mark,scores={zx.cr_layers=1..}] if score @s zx.cr_until > #now manacore.meta at @s run function fallendream:tag/weapon_oath with entity @s data
execute as @e[type=minecraft:marker,distance=0..,tag=zx.j_host_watch] at @s run function fallendream:tag/weapon_host with entity @s data
execute as @e[type=minecraft:marker,distance=0..,tag=zx.wp_mark] at @s run function fallendream:tag/weapon_double with entity @s data
execute as @a[distance=0..,tag=zx.de_run] run function fallendream:tag/weapon_echo
tag @e[distance=0..,tag=zx.icon_linked,tag=!zx.icon_custom] add zx.icon_custom
tag @e[distance=0..,tag=zx.icon_echo,tag=!zx.icon_custom] add zx.icon_custom
tag @e[distance=0..,tag=zx.br_g,tag=!zx.icon_custom] add zx.icon_custom
tag @e[distance=0..,tag=zx.gp_tgt,tag=!zx.icon_custom] add zx.icon_custom
tag @e[distance=0..,tag=zx.ld_mark,tag=!zx.icon_custom] add zx.icon_custom

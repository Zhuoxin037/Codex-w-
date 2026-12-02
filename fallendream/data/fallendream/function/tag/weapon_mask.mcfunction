# Display-only scores. A finite status dims during its last three seconds.
scoreboard players set #tag_weapon zx.meta 0
scoreboard players set #vw_star_t zx.meta 0
execute if score @s zx.icon_star matches 1.. run scoreboard players operation #vw_star_t zx.meta = @s zx.icon_star
scoreboard players operation #vw_star_t zx.meta -= #now manacore.meta
execute if score #vw_star_t zx.meta matches 1.. run scoreboard players add #tag_weapon zx.meta 1
execute if score #vw_star_t zx.meta matches 1..60 run scoreboard players add #tag_weapon zx.meta 2
scoreboard players set #vw_fold_t zx.meta 0
execute if score @s zx.br_gl matches 1.. run scoreboard players operation #vw_fold_t zx.meta = @s zx.br_gl
scoreboard players operation #vw_fold_t zx.meta -= #now manacore.meta
scoreboard players set #vw_fold zx.meta 0
execute if score @s zx.br_gn matches 1.. run scoreboard players operation #vw_fold zx.meta = @s zx.br_gn
execute unless entity @s[tag=zx.br_g] run scoreboard players set #vw_fold_t zx.meta 0
execute unless score #vw_fold zx.meta matches 1..3 run scoreboard players set #vw_fold_t zx.meta 0
execute if score #vw_fold_t zx.meta matches 1.. if score #vw_fold zx.meta matches 1 run scoreboard players add #tag_weapon zx.meta 4
execute if score #vw_fold_t zx.meta matches 1.. if score #vw_fold zx.meta matches 2 run scoreboard players add #tag_weapon zx.meta 8
execute if score #vw_fold_t zx.meta matches 1.. if score #vw_fold zx.meta matches 3 run scoreboard players add #tag_weapon zx.meta 12
execute if score #vw_fold_t zx.meta matches 1..60 run scoreboard players add #tag_weapon zx.meta 16
scoreboard players set #vw_gu_t zx.meta 0
execute if score @s zx.gp_t matches 1.. run scoreboard players operation #vw_gu_t zx.meta = @s zx.gp_t
execute unless entity @s[tag=zx.gp_tgt] run scoreboard players set #vw_gu_t zx.meta 0
execute if score #vw_gu_t zx.meta matches 1.. run scoreboard players add #tag_weapon zx.meta 32
execute if score #vw_gu_t zx.meta matches 1..3 run scoreboard players add #tag_weapon zx.meta 64
scoreboard players set #vw_lucid_t zx.meta 0
execute if score @s zx.ld_end matches 1.. run scoreboard players operation #vw_lucid_t zx.meta = @s zx.ld_end
scoreboard players operation #vw_lucid_t zx.meta -= #now manacore.meta
execute unless entity @s[tag=zx.ld_mark] run scoreboard players set #vw_lucid_t zx.meta 0
execute if score #vw_lucid_t zx.meta matches 1.. run scoreboard players add #tag_weapon zx.meta 128
execute if score #vw_lucid_t zx.meta matches 1..60 run scoreboard players add #tag_weapon zx.meta 256
scoreboard players set #vw_red_t zx.meta 0
execute if score @s zx.icon_red matches 1.. run scoreboard players operation #vw_red_t zx.meta = @s zx.icon_red
scoreboard players operation #vw_red_t zx.meta -= #now manacore.meta
execute if score #vw_red_t zx.meta matches 1.. run scoreboard players add #tag_weapon zx.meta 512
execute if score #vw_red_t zx.meta matches 1..60 run scoreboard players add #tag_weapon zx.meta 1024
scoreboard players set #vw_white_t zx.meta 0
execute if score @s zx.icon_white matches 1.. run scoreboard players operation #vw_white_t zx.meta = @s zx.icon_white
scoreboard players operation #vw_white_t zx.meta -= #now manacore.meta
execute if score #vw_white_t zx.meta matches 1.. run scoreboard players add #tag_weapon zx.meta 2048
execute if score #vw_white_t zx.meta matches 1..60 run scoreboard players add #tag_weapon zx.meta 4096
scoreboard players set #vw_oath_t zx.meta 0
execute if score @s zx.icon_oath matches 1.. run scoreboard players operation #vw_oath_t zx.meta = @s zx.icon_oath
scoreboard players operation #vw_oath_t zx.meta %= #vis_oath_unit zx.meta
scoreboard players set #vw_oath zx.meta 0
execute if score @s zx.icon_oath matches 1.. run scoreboard players operation #vw_oath zx.meta = @s zx.icon_oath
scoreboard players operation #vw_oath zx.meta /= #vis_oath_unit zx.meta
execute unless score #vw_oath zx.meta matches 1..8 run scoreboard players set #vw_oath_t zx.meta 0
execute if score #vw_oath_t zx.meta matches 1.. if score #vw_oath zx.meta matches 1 run scoreboard players add #tag_weapon zx.meta 8192
execute if score #vw_oath_t zx.meta matches 1.. if score #vw_oath zx.meta matches 2 run scoreboard players add #tag_weapon zx.meta 16384
execute if score #vw_oath_t zx.meta matches 1.. if score #vw_oath zx.meta matches 3 run scoreboard players add #tag_weapon zx.meta 24576
execute if score #vw_oath_t zx.meta matches 1.. if score #vw_oath zx.meta matches 4 run scoreboard players add #tag_weapon zx.meta 32768
execute if score #vw_oath_t zx.meta matches 1.. if score #vw_oath zx.meta matches 5 run scoreboard players add #tag_weapon zx.meta 40960
execute if score #vw_oath_t zx.meta matches 1.. if score #vw_oath zx.meta matches 6 run scoreboard players add #tag_weapon zx.meta 49152
execute if score #vw_oath_t zx.meta matches 1.. if score #vw_oath zx.meta matches 7 run scoreboard players add #tag_weapon zx.meta 57344
execute if score #vw_oath_t zx.meta matches 1.. if score #vw_oath zx.meta matches 8 run scoreboard players add #tag_weapon zx.meta 65536
execute if score #vw_oath_t zx.meta matches 1..60 run scoreboard players add #tag_weapon zx.meta 131072
scoreboard players set #vw_host_t zx.meta 0
execute if score @s zx.icon_host matches 1.. run scoreboard players operation #vw_host_t zx.meta = @s zx.icon_host
execute if score #vw_host_t zx.meta matches 1.. run scoreboard players add #tag_weapon zx.meta 262144
execute if score #vw_host_t zx.meta matches 1..60 run scoreboard players add #tag_weapon zx.meta 524288
scoreboard players set #vw_echo_t zx.meta 0
execute if entity @s[tag=zx.icon_echo] run scoreboard players set #vw_echo_t zx.meta 1
execute if score #vw_echo_t zx.meta matches 1.. run scoreboard players add #tag_weapon zx.meta 1048576

# 拾星 拾取收尾  【执行者】星点 marker
tag @a[tag=zx.star_me] remove zx.star_me
execute as @a[distance=..2.0,limit=1] run tag @s add zx.star_me
execute at @s run particle minecraft:end_rod ~ ~0.6 ~ 0.3 0.4 0.3 0.05 18 normal
execute at @s run playsound minecraft:block.amethyst_block.chime player @a ~ ~ ~ 1.0 1.6
execute as @a[tag=zx.star_me,limit=1] run function fallendream:equipment/armor/star_pick/grant
tag @a[tag=zx.star_me] remove zx.star_me
execute at @s run kill @e[type=minecraft:item_display,tag=zx.star_v,distance=..0.9,limit=1,sort=nearest]
kill @s

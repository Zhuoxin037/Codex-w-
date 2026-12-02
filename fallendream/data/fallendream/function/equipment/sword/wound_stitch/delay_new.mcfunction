execute store result storage zx:work wst.t0 int 1 run data get entity @s UUID[0]
execute store result storage zx:work wst.t1 int 1 run data get entity @s UUID[1]
execute store result storage zx:work wst.t2 int 1 run data get entity @s UUID[2]
execute store result storage zx:work wst.t3 int 1 run data get entity @s UUID[3]
# 这一颗要不要在结算时附「噬心」(只有被 prepare_delay 标成 zx.ws_first 的那一只)
data modify storage zx:work wst.shixin set value 0b
execute if entity @s[tag=zx.ws_first] run data modify storage zx:work wst.shixin set value 1b
summon minecraft:marker ~ ~ ~ {Tags:["zx.ws_delay","zx.ws_new"],data:{}}
data modify entity @e[tag=zx.ws_new,distance=0..,limit=1] data set from storage zx:work wst
scoreboard players operation @e[tag=zx.ws_new,distance=0..,limit=1] zx.ws_due = #now manacore.meta
scoreboard players add @e[tag=zx.ws_new,distance=0..,limit=1] zx.ws_due 10
tag @e[tag=zx.ws_new,distance=0..] remove zx.ws_new

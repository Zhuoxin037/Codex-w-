scoreboard players operation #lnk_par22 zx.meta = #ray22 zx.meta
scoreboard players operation #lnk_par22 zx.meta %= #2 zx.meta
execute if score #lnk_par22 zx.meta matches 0 run particle minecraft:dust{color:[.55,.35,.85],scale:.5} ~ ~0.6 ~ 0 0 0 0 1 force
execute positioned ~-.25 ~.25 ~-.25 run tag @e[type=#fallendream:living,type=!minecraft:player,tag=!zx.j_twin,tag=!zx.j_body,tag=!zx.b22_tip,dx=.5,dy=.5,dz=.5] add zx.b22_touch
execute if entity @e[tag=zx.b22_touch] run scoreboard players add #lnk_touch22 zx.meta 1
scoreboard players add #ray22 zx.meta 1
execute if score #ray22 zx.meta matches ..24 unless entity @e[tag=zx.b22_tip,distance=..0.3] if entity @e[tag=zx.b22_tip,distance=..12.1] positioned ^ ^ ^0.5 run function fallendream:batch22/link_thread/sample

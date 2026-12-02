$data modify storage zx:jobs p."$(uuid)".twin set value {hp:5.0,mana:130.0}
tellraw @s {"text":"同生体已再生。","color":"light_purple"}

execute if score @s zx.job matches 4 if items entity @s armor.feet *[custom_data~{zx:["ferry"]}] at @s as @e[type=#fallendream:living,type=!minecraft:player,tag=!zx.j_twin,tag=!zx.j_body,distance=..3] run function fallendream:batch22/ferry/control

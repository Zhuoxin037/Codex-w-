function fallendream:profession/twin/locate
execute if score @s zx.j_form matches 0 if entity @e[tag=zx.j_shadow,distance=..12,limit=1] unless score @s zx.j_reborn matches 1.. facing entity @e[tag=zx.j_shadow,distance=..12,limit=1] feet run return run function fallendream:batch22/link_thread/start_shadow
execute if score @s zx.j_form matches 1 if entity @e[tag=zx.j_anchor,distance=..12,limit=1] facing entity @e[tag=zx.j_anchor,distance=..12,limit=1] feet run return run function fallendream:batch22/link_thread/start_anchor
execute if score @s zx.b22_link matches 1 run function fallendream:batch22/link_thread/break

data modify storage zx:b22 beam.u0 set from entity @s UUID[0]
scoreboard players add #lnk_contact22 zx.meta 1
data modify storage zx:b22 beam.u1 set from entity @s UUID[1]
data modify storage zx:b22 beam.u2 set from entity @s UUID[2]
data modify storage zx:b22 beam.u3 set from entity @s UUID[3]
function fallendream:batch22/link_thread/target with storage zx:b22 beam

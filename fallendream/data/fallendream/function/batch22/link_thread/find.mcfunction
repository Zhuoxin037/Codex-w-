$execute if score @s zx.j_form matches 0 unless score @s zx.j_reborn matches 1.. if entity @e[tag=zx.j_twin,tag=zx.owner.$(uuid),distance=..12,limit=1] run return run function fallendream:batch22/link_thread/aim_twin {uuid:"$(uuid)"}
$execute if score @s zx.j_form matches 1 if entity @e[tag=zx.j_body,tag=zx.owner.$(uuid),distance=..12,limit=1] run return run function fallendream:batch22/link_thread/aim_body {uuid:"$(uuid)"}
execute if score @s zx.j_host_t matches 1.. run return run function fallendream:batch22/link_thread/legacy
execute if score @s zx.b22_link matches 1 run function fallendream:batch22/link_thread/break

advancement revoke @s only fallendream:profession/melee
function fallendream:lib/atk_charge
execute unless score @s zx.atk_ok matches 1 run return 0
execute if data storage zx:combat events[-1].event{kind:"melee"} if score @s zx.job matches 4 if items entity @s armor.feet *[custom_data~{zx:["ferry"]}] if score @s zx.j_form matches 0 unless score @s zx.j_reborn matches 1.. run function fallendream:batch22/ferry/hit
execute if data storage zx:combat events[-1].event{kind:"melee"} if score @s zx.job matches 2 run function fallendream:profession/berserker/attack
function fallendream:lib/victim
execute unless data storage zx:victim context.vx_uuid run return 0
data modify storage zx:work vx_frames append value {context:{}}
data modify storage zx:work vx_frames[-1].context set from storage zx:victim context
function fallendream:profession/melee/victim_body with storage zx:work vx_frames[-1].context
data modify storage zx:victim context set from storage zx:work vx_frames[-1].context
data remove storage zx:work vx_frames[-1]

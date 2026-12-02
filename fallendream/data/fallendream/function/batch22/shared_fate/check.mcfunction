scoreboard players operation #bodyhp zx.meta = @s zx.b22_bodyhp
scoreboard players operation #max_hp zx.meta = @s zx.b22_bodycap
scoreboard players operation #half zx.meta = #max_hp zx.meta
scoreboard players operation #half zx.meta /= #j2 zx.meta
execute unless score #bodyhp zx.meta >= #half zx.meta run return 0
execute store result storage zx:b22 cost.amount double 0.0003 run scoreboard players get #max_hp zx.meta
execute if entity @s[tag=zx.heal_p] run function fallendream:batch22/shared_fate/pending_cost
execute unless entity @s[tag=zx.heal_p] run function fallendream:batch22/shared_fate/cost with storage zx:b22 cost
function fallendream:profession/twin/reborn_due
function fallendream:profession/stats
function fallendream:profession/twin/record
function fallendream:batch22/shared_fate/refill with storage zx:work jt
execute at @s run function fallendream:profession/twin/park
function fallendream:profession/twin/locate
execute at @e[tag=zx.j_shadow,distance=0..,limit=1] run function fallendream:batch22/shared_fate/blast

function fallendream:batch22/shared_fate/parked with storage zx:work jt

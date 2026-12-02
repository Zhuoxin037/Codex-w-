function fallendream:lib/max_health_score
scoreboard players operation #heal22 zx.meta = #max_hp zx.meta
scoreboard players set #twohundred zx.meta 200
scoreboard players operation #heal22 zx.meta /= #twohundred zx.meta
function fallendream:batch22/heal_fraction

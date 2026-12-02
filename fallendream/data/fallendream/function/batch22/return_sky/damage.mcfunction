scoreboard players set #layer zx.meta 5
scoreboard players operation #layer zx.meta *= @s zx.b22_sky
execute store result storage zx:work put.pct int 1 run scoreboard players get #layer zx.meta
data modify storage zx:work put.ch set value "mm"
function fallendream:lib/dmg_add_put with storage zx:work put

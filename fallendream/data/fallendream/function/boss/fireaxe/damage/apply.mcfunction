$execute store success score @s zx.rt_hit run function fallendream:internal/hurt/enemy_hit {target:"@s",amount:"$(amount)",type:"minecraft:mob_attack",tail:" by @e[tag=sd.fb.current_body,limit=1,distance=0..]",dedup:"0"}
execute if score @s zx.rt_hit matches 1 run function fallendream:equipment/tool/retro_shine/from_entity {source:"@e[tag=sd.fb.current_body,limit=1,distance=0..]"}
return run scoreboard players get @s zx.rt_hit

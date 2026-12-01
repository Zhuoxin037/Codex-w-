$execute store success score @s zx.rt_hit run function fallendream:internal/hurt/enemy_hit {target:"@s",amount:"$(amount)",type:"fallendream:knight_blade",tail:" by @e[tag=sd.kn.current_body,distance=0..,limit=1]",dedup:"1"}
execute if score @s zx.rt_hit matches 1 run function fallendream:equipment/tool/retro_shine/from_entity {source:"@e[tag=sd.kn.current_body,distance=0..,limit=1]"}

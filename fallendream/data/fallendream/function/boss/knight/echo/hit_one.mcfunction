$execute if data storage fallendream:knight waves."$(id)".echo_hits[{uuid:$(uuid)}] run return 0
scoreboard players set @s sdk.clear 0
scoreboard players set @s sdk.ray 0
execute at @e[tag=sd.kn.current_trace,distance=0..,limit=1] facing entity @s eyes run function fallendream:boss/knight/hit/ray
execute unless score @s sdk.clear matches 1 run return 0
$execute unless data storage fallendream:knight waves."$(id)".echo_hits run data modify storage fallendream:knight waves."$(id)".echo_hits set value []
$data modify storage fallendream:knight waves."$(id)".echo_hits append value {uuid:$(uuid)}
execute store success score @s zx.rt_hit run function fallendream:internal/hurt/enemy_hit {target:"@s",amount:"6",type:"minecraft:mob_attack",tail:" by @e[tag=sd.kn.current_body,distance=0..,limit=1]",dedup:"1"}
execute if score @s zx.rt_hit matches 1 run function fallendream:equipment/tool/retro_shine/from_entity {source:"@e[tag=sd.kn.current_body,distance=0..,limit=1]"}

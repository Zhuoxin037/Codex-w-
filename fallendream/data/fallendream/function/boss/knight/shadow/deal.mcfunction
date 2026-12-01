$execute store success score @s zx.rt_hit store success score $(ghost_uuid) sdk.hit0 run function fallendream:internal/hurt/enemy_hit {target:"@s",amount:"10",type:"fallendream:knight_blade",tail:" by $(body_uuid)",dedup:"1"}
$execute if score @s zx.rt_hit matches 1 run function fallendream:equipment/tool/retro_shine/from_entity {source:"$(body_uuid)"}
$execute unless entity $(ghost_uuid) run scoreboard players reset $(ghost_uuid)

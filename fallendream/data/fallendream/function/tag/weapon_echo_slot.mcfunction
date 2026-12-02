data remove storage zx:tag echo.uuid
$data modify storage zx:tag echo.uuid set from storage manacore:index "$(slot)".uuid
execute if data storage zx:tag echo.uuid run function fallendream:tag/weapon_echo_target with storage zx:tag echo

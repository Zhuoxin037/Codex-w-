execute unless score @s manacore.slot matches 0.. run return 0
execute store result storage zx:tag echo.slot int 1 run scoreboard players get @s manacore.slot
function fallendream:tag/weapon_echo_slot with storage zx:tag echo

$execute store result score #until zx.meta run data get storage zx:b22 p."$(owner)".cool[0].until
execute if score #until zx.meta > #now manacore.meta run return 0
$data remove storage zx:b22 p."$(owner)".cool[0]
$execute if data storage zx:b22 p."$(owner)".cool[0] run function fallendream:batch22/link_thread/expire with storage zx:b22 beam

$execute unless data storage zx:b22 p."$(owner)".cool run data modify storage zx:b22 p."$(owner)".cool set value []
$data modify storage zx:b22 p."$(owner)".next set value []
$execute if data storage zx:b22 p."$(owner)".cool[0] run function fallendream:batch22/link_thread/expire with storage zx:b22 beam

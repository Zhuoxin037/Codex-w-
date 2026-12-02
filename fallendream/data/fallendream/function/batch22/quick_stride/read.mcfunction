$execute unless data storage zx:b22 p."$(uuid)".stride[0] run return run scoreboard players set @s zx.b22_stride 0
$execute store result score #due22 zx.meta run data get storage zx:b22 p."$(uuid)".stride[0].due
execute if score #due22 zx.meta > #now manacore.meta run return 0
$execute unless score @s zx.b22_stridecd > #now manacore.meta run function fallendream:batch22/quick_stride/distance with storage zx:b22 p."$(uuid)".stride[0]
$data remove storage zx:b22 p."$(uuid)".stride[0]
$function fallendream:batch22/quick_stride/read {uuid:"$(uuid)"}

$execute unless data storage zx:b22 p."$(uuid)".stride run data modify storage zx:b22 p."$(uuid)".stride set value []
$data modify storage zx:b22 p."$(uuid)".stride append value {}
$execute store result storage zx:b22 p."$(uuid)".stride[-1].due int 1 run scoreboard players get #due22 zx.meta
$data modify storage zx:b22 p."$(uuid)".stride[-1].x set from entity @s Pos[0]
$data modify storage zx:b22 p."$(uuid)".stride[-1].y set from entity @s Pos[1]
$data modify storage zx:b22 p."$(uuid)".stride[-1].z set from entity @s Pos[2]
$data modify storage zx:b22 p."$(uuid)".stride[-1].dim set from entity @s Dimension

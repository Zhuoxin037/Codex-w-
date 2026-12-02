execute unless entity @s[tag=zx.burial_core] run return 0
scoreboard players set #burial_found zx.meta 1
# 「是不是提前引爆」必须在摘标签**之前**读走 —— 下面一行就把 zx.burial_core 摘了,
#   而 zx.burial_early 是 detonate_owned（玩家再次右键）刚打上的。
scoreboard players set #burial_early zx.meta 0
execute if entity @s[tag=zx.burial_early] run scoreboard players set #burial_early zx.meta 1
tag @s remove zx.burial_early
tag @s remove zx.burial_core
data modify storage zx:work burial_snapshot set from entity @s data
# 把"提前"这个事实随快照传给 0.5 秒后的追加真伤（那一步才知道要不要附噬心）
#   ★ 写顶层 burial_early（不是 .data.）: delay_new 是把整个 snapshot 赋给 marker 的 data,
#     所以 0.5 秒后的判定写作 `data entity @s data{burial_early:1b}`。
execute if score #burial_early zx.meta matches 1 run data modify storage zx:work burial_snapshot.burial_early set value 1b
execute store result storage zx:work burial_snapshot.num double .001 run scoreboard players get @s zx.burial_val
data modify storage zx:work ub set from entity @s data
function fallendream:lib/u_by
tag @e[tag=zx.burial_landed,distance=0..] remove zx.burial_landed
execute as @a[tag=zx.ub,scores={zx.job=1},distance=0..,limit=1] positioned ~ ~ ~ run function fallendream:equipment/staff/star_burial/explosion_damage
execute as @e[tag=zx.burial_landed,distance=0..] at @s run function fallendream:equipment/staff/star_burial/delay_new
tag @e[tag=zx.burial_landed,distance=0..] remove zx.burial_landed
kill @s

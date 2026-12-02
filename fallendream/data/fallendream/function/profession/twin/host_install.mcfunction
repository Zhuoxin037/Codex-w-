$tag @e[tag=zx.j_host,distance=0..,nbt={data:{jhost:{owner:"$(uuid)"}}}] remove zx.j_host
data modify entity @e[tag=zx.j_host_pick,limit=1] data.jhost set value {owner:"",u0:0,u1:0,u2:0,u3:0}
$data modify entity @e[tag=zx.j_host_pick,limit=1] data.jhost set value {owner:"$(uuid)",u0:$(u0),u1:$(u1),u2:$(u2),u3:$(u3)}
execute store result score @s zx.j_host_n run scoreboard players get @e[tag=zx.j_host_pick,limit=1] zx.j_ess
scoreboard players operation @s zx.j_host_t = @s zx.j_host_n
scoreboard players set #j160 zx.meta 160
scoreboard players operation @s zx.j_host_t *= #j160 zx.meta
scoreboard players set @e[tag=zx.j_host_pick,limit=1] zx.j_ess 0
# 「白昼梦」（2026-11-27 联动稿）：宿主在**寄宿开始时**带「白昼梦」→ 消耗它，时长 +8 秒。
#   ★ 160 刻 = 8 秒，与上面每层 160 刻同一口径（zx.j_host_t 存的是刻）。
#   ★ 必须在 tag/unmark 之前判 —— 摘掉就认不出来了。
#   ★ 只有这一处算"寄宿开始"：中途再被挂上白昼梦不延（文案写的是"寄宿开始时"）。
execute if entity @e[tag=zx.j_host_pick,limit=1,tag=zx.status.dream] run scoreboard players add @s zx.j_host_t 160
execute if entity @e[tag=zx.j_host_pick,limit=1,tag=zx.status.dream] run function fallendream:tag/unmark {target:"@e[tag=zx.j_host_pick,limit=1]",mark:"dream"}
tag @e[tag=zx.j_host_pick,limit=1] add zx.j_host

function fallendream:profession/twin/host_watch_new with storage zx:work jt

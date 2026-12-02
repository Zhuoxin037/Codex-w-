# 清醒梦 漫彩期每 3 秒补一次「白昼梦」—— @s = 被标记生物。
# 【为什么先打临时标签】tag/mark 的 $(target) 在"以射手身份执行"时求值,
#   直接写 @s 会变成射手自己; 先给这只生物一个唯一临时标签再按标签选。
tag @s add zx.ld_per
data modify storage zx:work ldby set value {u0:0,u1:0,u2:0,u3:0}
execute store result storage zx:work ldby.u0 int 1 run scoreboard players get @s zx.ld_u0
execute store result storage zx:work ldby.u1 int 1 run scoreboard players get @s zx.ld_u1
execute store result storage zx:work ldby.u2 int 1 run scoreboard players get @s zx.ld_u2
execute store result storage zx:work ldby.u3 int 1 run scoreboard players get @s zx.ld_u3
function fallendream:lib/find_by with storage zx:work ldby
data modify storage zx:work ic set value {target:"@e[tag=zx.ld_per,limit=1]",mark:"dream"}
execute as @a[tag=zx.mc_by,limit=1] run function fallendream:tag/mark with storage zx:work ic
tag @a remove zx.mc_by
tag @e[tag=zx.ld_per,distance=0..] remove zx.ld_per

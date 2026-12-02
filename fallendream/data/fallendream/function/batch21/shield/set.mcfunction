execute if entity @s[tag=zx.thp_on] run attribute @s minecraft:max_absorption modifier remove fallendream:thp_cap
effect clear @s minecraft:absorption
scoreboard players set #s2_fourthousand zx.meta 4000
scoreboard players operation #s2_amp zx.meta = #s2_target zx.meta
scoreboard players add #s2_amp zx.meta 3999
scoreboard players operation #s2_amp zx.meta /= #s2_fourthousand zx.meta
scoreboard players operation #s2_mod zx.meta = #s2_amp zx.meta
scoreboard players operation #s2_mod zx.meta *= #s2_fourthousand zx.meta
scoreboard players operation #s2_mod zx.meta -= #s2_target zx.meta
scoreboard players set #s2_neg zx.meta -1
scoreboard players operation #s2_mod zx.meta *= #s2_neg zx.meta
scoreboard players remove #s2_amp zx.meta 1
# 原版吸收效果的秒数 = 池里**最近一层**的剩余时间（不足 1 秒按 1 秒，最多 60 秒）。
# 以前这里不给，lib/thp/apply 写死 60 ⇒ 静穹写 4 秒、效果却挂 60 秒。
scoreboard players operation #s2_sec zx.meta = @s zx.s2_abs_next
scoreboard players operation #s2_sec zx.meta -= #now manacore.meta
scoreboard players add #s2_sec zx.meta 19
scoreboard players operation #s2_sec zx.meta /= #20 zx.meta
execute if score #s2_sec zx.meta matches ..1 run scoreboard players set #s2_sec zx.meta 1
execute if score #s2_sec zx.meta matches 60.. run scoreboard players set #s2_sec zx.meta 60
data modify storage zx:work s2_abs_apply set value {amp:0,mod:0.0,seconds:60}
execute store result storage zx:work s2_abs_apply.amp int 1 run scoreboard players get #s2_amp zx.meta
execute store result storage zx:work s2_abs_apply.mod double .001 run scoreboard players get #s2_mod zx.meta
execute store result storage zx:work s2_abs_apply.seconds int 1 run scoreboard players get #s2_sec zx.meta
function fallendream:lib/thp/apply with storage zx:work s2_abs_apply
scoreboard players operation @s zx.thp = #s2_target zx.meta
scoreboard players add @s zx.thp 999
scoreboard players operation @s zx.thp /= #1000 zx.meta
# 观测镜的「临生 · N 秒」直接读 thp_end ⇒ 这里必须写池里最晚一层的到期刻，
# 以前写死 now+1200 就是「文案 4 秒、面板 60 秒」的来源。
scoreboard players operation @s zx.thp_end = @s zx.s2_abs_last

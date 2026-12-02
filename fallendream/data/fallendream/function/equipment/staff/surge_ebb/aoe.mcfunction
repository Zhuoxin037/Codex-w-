# 每个目标单独投递；宏参数在入口冻结，不借用可能被嵌套调用改写的se。
$data modify storage zx:work se_pulse set value {v:$(v),u0:$(u0),u1:$(u1),u2:$(u2),u3:$(u3)}
execute as @e[type=!#fallendream:no_damage,distance=..5] run function fallendream:equipment/staff/surge_ebb/one with storage zx:work se_pulse
execute as @a[tag=!zx.se_c,distance=..5] run function fallendream:equipment/staff/surge_ebb/one with storage zx:work se_pulse
summon minecraft:marker ~ ~ ~ {Tags:["zx.se_src"]}
# 击退: 能推的那几只顺手打 zx.se_push —— 下面"追奉者击退的附渊海"要按**真被推到的**算
#   ★ 两行条件完全一样, 只有最后一截不同(一行打标签、一行真的 tp):
#     拆开写是因为 tp 之后生物位置变了, 再判条件就不准了。
execute as @e[type=!#fallendream:no_damage,distance=..5] at @s facing entity @e[tag=zx.se_src,distance=..64,limit=1] feet positioned ^ ^ ^-1 if block ~ ~ ~ #minecraft:replaceable if block ~ ~1 ~ #minecraft:replaceable run tag @s add zx.se_push
execute as @e[type=!#fallendream:no_damage,distance=..5] at @s facing entity @e[tag=zx.se_src,distance=..64,limit=1] feet positioned ^ ^ ^-1 if block ~ ~ ~ #minecraft:replaceable if block ~ ~1 ~ #minecraft:replaceable run tp @s ~ ~ ~
# 「每个追奉者击退生物时，使被它击退的非玩家生物附加「渊海」」(2026-11-27 补)
#   ★ #se_se = 1 表示这一趟是**追奉者**发起的(second ⑤), 0 = 施法者自己(second ④);
#     文案只给追奉者那一支, 自己拍出去的不附。
#   ★ zx.se_push 只由上面 `type=!#fallendream:no_damage` 那一路打上 ⇒ 天然排除玩家。
execute if score #se_se zx.meta matches 1 if entity @e[tag=zx.se_push,distance=0..] run function fallendream:tag/mark {target:"@e[tag=zx.se_push,distance=0..]",mark:"yuanhai"}
tag @e[tag=zx.se_push] remove zx.se_push
kill @e[tag=zx.se_src,distance=..64,limit=1]

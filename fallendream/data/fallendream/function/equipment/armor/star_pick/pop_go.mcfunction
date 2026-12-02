# 拾星 星点自毁结算  【执行者】星点 marker
# 文案: "星点"自毁并对其 3 格内的一个生物造成一次相当于释放者最大魔力值 ×0.02 的伤害。
# 伤害值由 spawn 预算好放在 zx:work spd.num；归属 UUID 也在 spd.u0..u3。
tag @e[type=!#fallendream:no_damage,tag=!zx.star_v,distance=..3,sort=random,limit=1] add zx.sp_v
data modify storage zx:work a set value {target:"@e[tag=zx.sp_v,limit=1]",type:"fallendream:skill",uncapped:1b}
data modify storage zx:work a.num set from storage zx:work spd.num
function fallendream:lib/num/plain
data modify storage zx:work a.u0 set from storage zx:work spd.u0
data modify storage zx:work a.u1 set from storage zx:work spd.u1
data modify storage zx:work a.u2 set from storage zx:work spd.u2
data modify storage zx:work a.u3 set from storage zx:work spd.u3
function fallendream:internal/damage/with_from with storage zx:work a
tag @e[tag=zx.sp_v] remove zx.sp_v
execute at @s run particle minecraft:end_rod ~ ~0.6 ~ 0.5 0.5 0.5 0.06 22 normal
execute at @s run playsound minecraft:block.amethyst_cluster.break player @a ~ ~ ~ 0.9 0.7
execute at @s run kill @e[type=minecraft:item_display,tag=zx.star_v,distance=..0.9,limit=1,sort=nearest]
kill @s

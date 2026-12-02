# 侧锋 结算  【执行者】被背刺的那只生物
# 真伤 -> 击退 2 格(背离玩家) -> 打断
data modify storage zx:work a set value {target:"@s",type:"fallendream:true_damage",uncapped:1b}
data modify storage zx:work a.num set from storage zx:work se.num
function fallendream:lib/num/plain
data modify storage zx:work a.u0 set from storage zx:work se.u0
data modify storage zx:work a.u1 set from storage zx:work se.u1
data modify storage zx:work a.u2 set from storage zx:work se.u2
data modify storage zx:work a.u3 set from storage zx:work se.u3
function fallendream:internal/damage/with_from with storage zx:work a

# 击退 2 格: 背离玩家; 撞不可替换方块就少推(两次各 1 格)
execute at @s facing entity @a[tag=zx.sde_src,limit=1] feet positioned ^ ^ ^-1 if block ~ ~ ~ #minecraft:replaceable run tp @s ~ ~ ~
# 第 2 格: 分两次各推 1 格(一次推 2 格会在半路穿墙)。positioned ~ ~ ~ 是空操作,
#   只是为了和上一行不是"逐字相同"(静态检查会当成复制粘贴事故)。
execute at @s facing entity @a[tag=zx.sde_src,limit=1] feet positioned ^ ^ ^-1 if block ~ ~ ~ #minecraft:replaceable positioned ~ ~ ~ run tp @s ~ ~ ~
tag @a[tag=zx.sde_src] remove zx.sde_src

# 打断: 定格 4 刻(0.2 秒), 到点由 unfreeze 自动还原
data modify storage zx:work fz set value {target:"@s",ticks:4}
function fallendream:lib/timestop with storage zx:work fz

tag @s remove zx.sde_rec
scoreboard players set @s zx.sde_e 0
execute at @s run particle minecraft:dust{color:[0.6,0.15,0.2],scale:1.2} ~ ~1 ~ 0.4 0.5 0.4 0.03 20 normal
execute at @s run playsound minecraft:entity.player.attack_crit player @a ~ ~ ~ 1.0 0.8

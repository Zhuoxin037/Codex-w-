# 长愿 普攻转移回血: 由领域 marker 反查主人, 回 2% 最大生命。
# 【执行者】任意(来自 lw_transfer, 此时 zx.lw_active 仍指向本次领域)。
# ★ 用 lib/find_by 而非宏拼 UUID, 避免上一次"UUID 拼 NBT"整函数静默作废的坑。
data modify storage zx:work lwfb set from entity @e[tag=zx.lw_active,limit=1] data.zx
function fallendream:lib/find_by with storage zx:work lwfb
execute as @a[tag=zx.mc_by,limit=1] run function fallendream:equipment/staff/long_wish/lw_heal_go
tag @a remove zx.mc_by

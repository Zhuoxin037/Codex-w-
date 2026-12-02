# 拾星 定点召唤(宏 $(yaw) $(dist))  【执行者】玩家
# 落点不是可替换方块就不放（否则星点会卡在墙里，玩家永远捡不到）。
$execute rotated ~$(yaw) 0 positioned ^ ^ ^$(dist) if block ~ ~ ~ #minecraft:replaceable run function fallendream:equipment/armor/star_pick/put with storage zx:work sp
# 原地不可放（地板/半砖/楼梯）就抬一格再试——否则这一次召唤等于什么都没发生
$execute rotated ~$(yaw) 0 positioned ^ ^ ^$(dist) unless block ~ ~ ~ #minecraft:replaceable positioned ~ ~1 ~ if block ~ ~ ~ #minecraft:replaceable run function fallendream:equipment/armor/star_pick/put with storage zx:work sp

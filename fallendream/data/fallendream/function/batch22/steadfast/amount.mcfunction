# 只有"坚定自己触发的那一次额外回魔"才加成；原版每秒回魔原样通过（2026-12-02 修：
# 原来无标签时把 #regen 清零，导致坚定玩家平时完全不回魔，全靠额外那次）
execute unless entity @s[tag=zx.b22_regen] run return 0
# 一次额外回魔只兑现"一份"：+1 点（低血时 +0.5% 最大魔力），不再乘层数
scoreboard players set #plus zx.meta 1000
execute if score @s zx.b22_low matches 160 run scoreboard players operation #plus zx.meta = #jregenmax zx.meta
execute if score @s zx.b22_low matches 160 run scoreboard players operation #plus zx.meta /= #j2 zx.meta
scoreboard players operation #regen manacore.math += #plus zx.meta

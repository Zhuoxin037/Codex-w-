# Keep the caller and position so "by @s" and relative selectors still refer to the same source.
# ------------------------------------------------------------
# dedup:"1" = 调用方已按「一刀一次」自行去重(骑士: sd.kn.hit tag / waves.hits 名单 / ghost hit0),
#   这一路 **不读也不置** 10 刻时间窗 ⇒ 每一刀独立结算, 连段不会被上一刀吞掉。
# dedup:"0" = 旧行为, 玩家 10 刻内只吃一次敌方伤害(留给还没做刀级去重的 boss 兜底)。
# ★ 参数必传 ★ 宏里缺 $(dedup) 会让整个函数在调用时报「缺少参数」而作废。
# ------------------------------------------------------------
$scoreboard players set #hdedup zx.meta $(dedup)
$execute if score $(target) zx.pguard matches 1.. if score #hdedup zx.meta matches 0 run return fail
scoreboard players set #pguard_target zx.meta 0
$execute as $(target) if entity @s[type=minecraft:player] run scoreboard players set #pguard_target zx.meta 1
# The destination of store is resolved before the hit, even if the target dies or teleports during it.
$execute if score #pguard_target zx.meta matches 1 if score #hdedup zx.meta matches 0 store result score $(target) zx.pguard run return run function fallendream:internal/hurt/guard_hit {target:"$(target)",amount:"$(amount)",type:"$(type)",tail:"$(tail)"}
$return run damage $(target) $(amount) $(type)$(tail)

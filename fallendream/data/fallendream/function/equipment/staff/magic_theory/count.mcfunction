# ============================================================
# fallendream:equipment/staff/magic_theory/count —— 数"同一个生物吃了几发导轨"
# ------------------------------------------------------------
# 【执行者】被命中的生物; 宏参数 {owner,target}
# 【存储】zx:b21 rails.<主人uuid>.<生物uuid> = 该生物这一轮吃到的发数
# 【★ 「每个目标在同一轮导轨中最多触发一次三发追加爆炸」】
#   超限会补回导轨, 一轮里可能打出 4 发以上 ⇒ 同一个生物会第二次凑到 3。
#   所以追加爆炸一触发就把这格记成 99(哨兵), 之后直接 return, 不再累加。
#   基础版永远只有 3 发导轨, 走不到第二条, 行为与以前完全一致。
# 【★ 为什么把 99 写回存储而不是只改分数】分数是临时量, 下一发会重新 data get;
#   不写回就等于没记住"这个目标已经爆过了"。
# ============================================================
scoreboard players set #s2_rail_hits zx.meta 0
$execute store result score #s2_rail_hits zx.meta run data get storage zx:b21 rails."$(owner)"."$(target)"
execute if score #s2_rail_hits zx.meta matches 99.. run return 0
scoreboard players add #s2_rail_hits zx.meta 1
$execute store result storage zx:b21 rails."$(owner)"."$(target)" int 1 run scoreboard players get #s2_rail_hits zx.meta

# ---- 「白昼梦」：第二发就提前爆（2026-11-27 联动稿）----
#   原文："若第二发命中时该生物附有「白昼梦」，则消耗其「白昼梦」，将这次爆炸提前到第二发。"
#   ★ 必须排在写回存储之后：上面那一行已经把 2 记进去了，这里才把它抬到 3，
#     下面"到 3 发"的判定才会认。抬之前先判 dream，免得每次都白抬。
#   ★ 消耗走 tag/unmark（它会连白昼梦挂的攻击力修饰符一起撤）。
execute if score #s2_rail_hits zx.meta matches 2 if entity @s[tag=zx.status.dream] run scoreboard players set #s2_rail_hits zx.meta 3
execute if score #s2_rail_hits zx.meta matches 3 if entity @s[tag=zx.status.dream] run function fallendream:tag/unmark {target:"@s",mark:"dream"}

execute unless score #s2_rail_hits zx.meta matches 3 run return 0
# 到 3 发: 结算爆炸。
#   ★ 超限是**归零**不是 99 哨兵 —— 文案写的是"每次爆炸后重新计算该生物的命中次数"，
#     而且超限会补回导轨，同一轮里可以再爆；记 99 就等于永远只爆一次。
#     基础版只有 3 发导轨，走不到第二次，归不归零都一样。
execute if score #s2_rail_ol zx.meta matches 1 run scoreboard players set #s2_rail_hits zx.meta 0
$execute if score #s2_rail_ol zx.meta matches 1 run execute store result storage zx:b21 rails."$(owner)"."$(target)" int 1 run scoreboard players get #s2_rail_hits zx.meta
data modify storage zx:work ub set from storage zx:work s2_rail
function fallendream:lib/u_by
execute as @a[tag=zx.ub,limit=1] positioned ~ ~ ~ run function fallendream:equipment/staff/magic_theory/burst

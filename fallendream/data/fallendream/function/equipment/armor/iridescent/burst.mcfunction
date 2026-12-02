# ============================================================
# fallendream:equipment/armor/iridescent/burst —— 异彩: 累计 3 次伤害的全效果爆发
# ------------------------------------------------------------
# 【执行者】玩家(受伤的那位)
# 【文案】"若自身累计受到 3 次伤害，则对自身 6 格内的全部生物施加全部效果，
#          该效果每 6 秒只能触发一次。"
# 【范围】跟随本件既有口径 —— 12×12×12 判定箱(以自己为中心 ±6 格),
#   不用 distance(高个子生物脚底太远会被漏掉)。
# 【闸门】zx.ir_gate 存**绝对到期刻**(= now + 120), 由 hurt 比较, 不靠每刻递减。
# 【★ 一次性 ★】打完立刻把 zx.ir_n 归零, 所以下一次要重新攒 3 次。
# ============================================================

tag @e[tag=zx.ir_all] remove zx.ir_all
execute at @s positioned ~-6 ~-6 ~-6 as @e[type=!#fallendream:no_damage,dx=12.0,dy=12.0,dz=12.0] run tag @s add zx.ir_all
function fallendream:equipment/armor/iridescent/dispatch_all with storage zx:work ir_owner
tag @e[tag=zx.ir_all] remove zx.ir_all

# 计数归零 + 闸门 6 秒
scoreboard players set @s zx.ir_n 0
scoreboard players operation @s zx.ir_gate = #now manacore.meta
scoreboard players add @s zx.ir_gate 120

# 表现: 一圈彩色向外炸开
execute at @s run particle minecraft:end_rod ~ ~1 ~ 2.4 0.6 2.4 0.08 60 normal
execute at @s run particle minecraft:witch ~ ~1 ~ 2.0 0.5 2.0 0.05 40 normal
execute at @s run playsound minecraft:block.amethyst_cluster.break player @a ~ ~ ~ 1.0 0.9
tag @a[tag=zx.ir_src] remove zx.ir_src

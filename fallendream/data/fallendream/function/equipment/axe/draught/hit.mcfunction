# ============================================================
# fallendream:equipment/axe/draught/hit —— 饮鸩：加成期间命中生命比例更高的生物 → 附「噬心」
# ------------------------------------------------------------
# 【谁调用它】internal/attack/dispatch（每次直接平A命中）
# 【执行者】动手的玩家
# 【文案（2026-11-27 联动稿）】
#   基础："期间攻击生命比例高于自身的生物时，使其附加「噬心」。"
#   超限："**两种效果持续期间**，攻击生命比例高于自身的生物时，使其附加「噬心」。"
#   ⇒ "期间" 取两个窗口的并集：第一形态 zx.dg_on > 0 / 第二形态 zx.dg_on2 > 0。
#   ⚠ 注意文案是"**高于自身**"，与常见的"低于"相反：自身血多才附噬心，别写反。
# 【比例怎么比】两边的 Health 与 max_health 都换成 0..100 的百分比再比多少。
#   ★ 不能直接比 Health 绝对值 —— 双方最大生命不同（20 的怪和 40 的怪血条一样长
#     不代表比例一样）。也不能交叉相乘：max_hp 是毫点(×1000)，两个相乘会溢出 int。
#   ★ 谁算目标那一半必须是**目标身份**，所以走 probe 宏叶子；结论回 storage，
#     施加仍由本文件以玩家身份发起（tag/mark 只在 @s 是玩家时给施加者记「回光」）。
# ============================================================

# ① 两个窗口都不在 -> 收工（一条计分项判断，比 items 检测便宜得多）
scoreboard players add @s zx.dg_on 0
scoreboard players add @s zx.dg_on2 0
execute unless score @s zx.dg_on matches 1.. unless score @s zx.dg_on2 matches 1.. run return 0

# ② 还握着饮鸩吗（主副手都算，超限版也带 zx:["draught"]）
scoreboard players set #dg_h zx.meta 0
execute if items entity @s weapon.mainhand iron_axe[minecraft:custom_data~{zx:["draught"]}] run scoreboard players set #dg_h zx.meta 1
execute if items entity @s weapon.offhand iron_axe[minecraft:custom_data~{zx:["draught"]}] run scoreboard players set #dg_h zx.meta 1
execute if score #dg_h zx.meta matches 0 run return 0

# ③ 刚被打中的那一只
function fallendream:lib/victim
execute unless data storage zx:victim context.vx_uuid run return 0

# ④ 自身生命百分比（0..100，向下取整）
#   ★ 精度口径：Health 读 ×100（百分位），max_hp 是 ×1000（毫点）所以先 ÷10。
#     这样"×100 再 ×100"最大只到 1e6，离 int32 上限很远（R05：×1000 定点再乘会溢出）。
scoreboard players set #dg_100 zx.meta 100
scoreboard players set #dg_sp zx.meta 0
execute store result score #dg_sp zx.meta run data get entity @s Health 100
function fallendream:lib/max_health_score
execute if score #max_hp zx.meta matches ..0 run return 0
scoreboard players operation #max_hp zx.meta /= #10 zx.meta
scoreboard players operation #dg_sp zx.meta *= #dg_100 zx.meta
scoreboard players operation #dg_sp zx.meta /= #max_hp zx.meta

# ⑤ 目标生命百分比（probe 在目标身份下算，结论写 zx:work dgchk）
data modify storage zx:work dgchk set value {ok:0b}
function fallendream:equipment/axe/draught/probe with storage zx:victim context

# ⑥ 目标的百分比更低 -> 附「噬心」
execute if data storage zx:work dgchk{ok:1b} run function fallendream:equipment/axe/draught/mark with storage zx:victim context

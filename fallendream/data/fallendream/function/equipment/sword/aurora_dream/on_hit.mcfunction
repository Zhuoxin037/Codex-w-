# ============================================================
# fallendream:equipment/sword/aurora_dream/on_hit —— 超限·极光与幻梦: 每次普攻命中计数
# ------------------------------------------------------------
# 【谁调用它】internal/attack/dispatch_melee 最后一行(带 events[-1].event 宏参)
# 【执行者】动手的玩家   【宏参】$(vx_uuid) = 刚打中的那只
# 【原文】"期间对每对本武器时停的生物造成 3 次伤害则使其时停时间 +1 秒，
#   且其受到一次相当于自身最大魔力值 x0.12 点固定真实伤害，最多触发 8 次。"
# 【三个门】① 在自己这 12 秒窗口内(zx.ad_on) ② 本次已触发 < 8 次(zx.ad_n)
#   ③ 目标处于时停(zx.stop) —— 时停本来就是本武器给的, 落在窗口内的 zx.stop
#   基本就等于"本武器时停的生物"。
# 【每只各自计数】计数器 zx.ad_h 打在**生物身上**, 与玩家无关。
# ============================================================

execute unless score @s zx.ad_on > #now manacore.meta run return 0
execute if score @s zx.ad_n matches 8.. run return 0
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["aurora_dream"]}] unless items entity @s weapon.offhand *[minecraft:custom_data~{zx:["aurora_dream"]}] run return 0

$execute unless entity $(vx_uuid) run return 0
$execute as $(vx_uuid) unless entity @s[tag=zx.stop] run return 0

$scoreboard players add $(vx_uuid) zx.ad_h 1
$execute if score $(vx_uuid) zx.ad_h matches 3.. run tag $(vx_uuid) add zx.ad_t
execute if entity @e[tag=zx.ad_t,distance=0..,limit=1] run function fallendream:equipment/sword/aurora_dream/third
tag @e[tag=zx.ad_t,distance=0..] remove zx.ad_t

# ============================================================
# fallendream:equipment/axe/draught/probe —— 饮鸩：算目标的生命百分比并比大小（宏）
# ------------------------------------------------------------
# 【谁调用它】draught/hit ⑤（with storage zx:victim context）
# 【宏参数】vx_uuid = 刚被打中的那只的 UUID 字符串
# 【执行者】调用时是玩家，本文件自己 `as` 过去——因为算比例要读**目标**的 Health / max_health
# 【出参】zx:work dgchk.ok = 1b 表示"目标生命比例 < 自身生命比例"（#dg_sp 已在 hit ④ 算好）
# 【★ 不能 return 早退的原因 ★】这里 return 掉的只是本函数，hit 那边照样往下走；
#   所以"算不出来"一律按 ok:0b 收场，不会误挂标签。
# ============================================================

$execute unless entity $(vx_uuid) run return 0

# ① 目标 Health（×1000 毫点口径，和 #dg_sp 一致）
scoreboard players set #dg_tp zx.meta 0
$execute as $(vx_uuid) store result score #dg_tp zx.meta run data get entity @s Health 100

# ② 目标最大生命（lib/max_health_score 读的是执行者 @s ⇒ 必须先 as 过去）
$execute as $(vx_uuid) run function fallendream:lib/max_health_score
execute if score #max_hp zx.meta matches ..0 run return 0

# ③ 换成 0..100 的百分比（#max_hp 是毫点，先 ÷10 对齐到百分位；见 hit ④ 的说明）
scoreboard players set #dg_100 zx.meta 100
scoreboard players operation #max_hp zx.meta /= #10 zx.meta
scoreboard players operation #dg_tp zx.meta *= #dg_100 zx.meta
scoreboard players operation #dg_tp zx.meta /= #max_hp zx.meta

# ④ 目标比例 < 自身比例
execute if score #dg_tp zx.meta < #dg_sp zx.meta run data modify storage zx:work dgchk.ok set value 1b

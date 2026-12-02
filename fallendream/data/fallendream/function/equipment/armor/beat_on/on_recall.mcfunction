# ============================================================
# fallendream:equipment/armor/beat_on/on_recall —— 主动收回追随者: 续命 + 返魔
# ------------------------------------------------------------
# 【谁调用它】profession/singer/refund（追随者回到主人身边、真正回收的那一刻）
# 【执行者】被收回的那只追随者（还没 kill）
# 【文案】"自身的「追随者」被自身收回后，若是主动收回则随机给在场的「追随者」
#   及其衍生物增加相等的持续时间，并为自身额外恢复剩余时间 ×10 的魔力值。"
# 【★ 怎么区分主动 / 自然到期 ★】follower_tick 只在 j_life 归零时才自动打
#   zx.j_return；主动收回（余响、众声转声部等）是别处直接打的标签 ⇒
#   "被回收时 zx.j_life ≥ 1" 就是主动收回。这一条既是判据也是"剩余时间"。
# 【★ 剩余时间按秒算 ★】j_life 是刻；÷20 得秒，再 ×10 = 返魔量（10 秒 → 100）。
# ============================================================

execute unless score @s zx.j_life matches 1.. run return 0
execute unless entity @s[tag=zx.j_follower] run return 0

# 主人反查（追随者 data 里存着 u0..u3）
data modify storage zx:work fb set from entity @s data
function fallendream:lib/find_by with storage zx:work fb
execute unless entity @a[tag=zx.mc_by,limit=1] run return 0
execute unless entity @a[tag=zx.mc_by,scores={zx.job=3},limit=1] run tag @a remove zx.mc_by
execute unless entity @a[tag=zx.mc_by,scores={zx.job=3},limit=1] run return 0
execute as @a[tag=zx.mc_by,scores={zx.job=3},limit=1] unless items entity @s armor.feet *[custom_data~{zx:["beat_on"]}] run tag @a remove zx.mc_by
execute unless entity @a[tag=zx.mc_by,limit=1] run return 0

# 记下：剩余时间(刻) / 剩余秒 / 主人 UUID / 排除自己用的标签
data modify storage zx:work bo set value {life:0,sec:0,u0:0,u1:0,u2:0,u3:0}
execute store result storage zx:work bo.life int 1 run scoreboard players get @s zx.j_life
scoreboard players operation #bo_l zx.meta = @s zx.j_life
scoreboard players set #bo_20 zx.meta 20
scoreboard players operation #bo_l zx.meta /= #bo_20 zx.meta
execute store result storage zx:work bo.sec int 1 run scoreboard players get #bo_l zx.meta
execute store result storage zx:work bo.u0 int 1 run data get entity @s data.u0
execute store result storage zx:work bo.u1 int 1 run data get entity @s data.u1
execute store result storage zx:work bo.u2 int 1 run data get entity @s data.u2
execute store result storage zx:work bo.u3 int 1 run data get entity @s data.u3

tag @s add zx.bon_self
# ① 随机给在场的一只（及其身边 2 格内的衍生物）等量续命
function fallendream:equipment/armor/beat_on/ext with storage zx:work bo
# ② 给主人返魔: 剩余秒 × 10
execute as @a[tag=zx.mc_by,scores={zx.job=3},limit=1] run function fallendream:equipment/armor/beat_on/pay with storage zx:work bo
tag @s remove zx.bon_self
tag @a remove zx.mc_by

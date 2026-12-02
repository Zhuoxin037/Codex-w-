# ============================================================
# fallendream:equipment/armor/side_edge/second —— 侧锋每秒入口
# ------------------------------------------------------------
# 【执行者】全部玩家（净值差量：不筛玩家的话，脱下来那一秒没人把加成退回去）
# 【两笔账】魔力上限 +50（计分项账本 zx.sde_m，走 api/stats/add 差值）
#           最大生命值 +3（attribute modifier fallendream:eqp_se_hp，固定值直接挂/摘）
# ============================================================
function fallendream:lib/in_bak

scoreboard players set #se_on zx.meta 0
execute if items entity @s armor.legs *[custom_data~{zx:["side_edge"]}] run scoreboard players set #se_on zx.meta 1

# ① 魔力上限 +50
scoreboard players set #want zx.meta 0
execute if score #se_on zx.meta matches 1 run scoreboard players set #want zx.meta 50
scoreboard players operation #diff zx.meta = #want zx.meta
scoreboard players operation #diff zx.meta -= @s zx.sde_m
execute unless score #diff zx.meta matches 0 run function fallendream:equipment/armor/side_edge/mana_apply

# ② 最大生命值 +3（modifier 数值只能是字面量 -> 先用宏也不行, 这里固定 3, 直接写）
attribute @s minecraft:max_health modifier remove fallendream:eqp_se_hp
execute if score #se_on zx.meta matches 1 run attribute @s minecraft:max_health modifier add fallendream:eqp_se_hp 3 add_value

function fallendream:lib/in_restore

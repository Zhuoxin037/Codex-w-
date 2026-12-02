# ============================================================
# fallendream:equipment/armor/beat_on/second —— 让拍每秒入口（魔力上限 +60）
# ------------------------------------------------------------
# 【执行者】全部玩家：差值账本，脱下那一秒也要能退回去。
# ============================================================
function fallendream:lib/in_bak

scoreboard players set #bo_on zx.meta 0
execute if items entity @s armor.feet *[custom_data~{zx:["beat_on"]}] run scoreboard players set #bo_on zx.meta 1
scoreboard players set #want zx.meta 0
execute if score #bo_on zx.meta matches 1 run scoreboard players set #want zx.meta 60
scoreboard players operation #diff zx.meta = #want zx.meta
scoreboard players operation #diff zx.meta -= @s zx.bon_m
execute unless score #diff zx.meta matches 0 run function fallendream:equipment/armor/beat_on/mana_apply

function fallendream:lib/in_restore

# ============================================================
# fallendream:equipment/sword/aftersound/mm_back —— 超限·余响: 退掉那 +5% 最大魔力
# ------------------------------------------------------------
# 【谁调用它】second(到期) / player_reset(死亡/换装兜底)
# 【退法】按账本 zx.as_mm 取负加回去, 加完立刻清账本 —— 重复调用是安全的空操作。
# ============================================================

execute unless score @s zx.as_mm matches 1.. run return 0

function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0

scoreboard players set #mm_n zx.meta 0
scoreboard players operation #mm_n zx.meta = @s zx.as_mm
scoreboard players set #mm_m1 zx.meta -1
scoreboard players operation #mm_n zx.meta *= #mm_m1 zx.meta

data modify storage manacore:in arg set value {uuid:"",key:"max_mana",value:0.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
execute store result storage manacore:in arg.value double 0.001 run scoreboard players get #mm_n zx.meta
function manacore:api/stats/add

scoreboard players set @s zx.as_mm 0
scoreboard players set @s zx.as_mm_e 0

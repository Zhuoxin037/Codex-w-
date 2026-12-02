# ============================================================
# fallendream:equipment/sword/aftersound/mm_up —— 超限·余响: 术阵期间最大魔力 +5%
# ------------------------------------------------------------
# 【谁调用它】cast(第一次召唤之后) / passive(补阵之后, 由 passive 自己判超限)
# 【原文】"召唤一个持续 5 秒的术阵。在此期间自身最大魔力值 +5%。"
# 【★ 为什么用差值账本 ★】api/stats/add 是"加一个 double", 要能原样退回去就必须
#   记住当初加了多少。zx.as_mm 记的就是那份差值(×1000 定点), 退款时取负即可。
# 【★ 已经在生效就只续时长 ★】连续补阵不该叠成 +10%/+15%。
# 【时长】5 秒 = 100 刻(与术阵同寿), 每次召唤把到期刻往后推。
# ============================================================

execute if score @s zx.as_mm matches 1.. run scoreboard players operation @s zx.as_mm_e = #now manacore.meta
execute if score @s zx.as_mm matches 1.. run scoreboard players add @s zx.as_mm_e 100
execute if score @s zx.as_mm matches 1.. run return 0

function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0

data modify storage manacore:in arg set value {uuid:"",key:"max_mana"}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/stats/get

# 5% = ×1000 后除以 20
scoreboard players set #mm_v zx.meta 0
execute store result score #mm_v zx.meta run data get storage manacore:out r.value 1000
scoreboard players set #mm_d zx.meta 0
scoreboard players operation #mm_d zx.meta = #mm_v zx.meta
scoreboard players set #mm_20 zx.meta 20
scoreboard players operation #mm_d zx.meta /= #mm_20 zx.meta
execute if score #mm_d zx.meta matches ..0 run return 0

data modify storage manacore:in arg set value {uuid:"",key:"max_mana",value:0.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
execute store result storage manacore:in arg.value double 0.001 run scoreboard players get #mm_d zx.meta
function manacore:api/stats/add

scoreboard players operation @s zx.as_mm = #mm_d zx.meta
scoreboard players operation @s zx.as_mm_e = #now manacore.meta
scoreboard players add @s zx.as_mm_e 100

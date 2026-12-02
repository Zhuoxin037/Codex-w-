# 清醒与幻觉 强化额外法球: 每个球每秒额外恢复 1.5% 最大魔力值。
# @s = 玩家, 有 zx.li_px 个强化球(由 second 统计)。
function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0
data modify storage manacore:in arg set value {uuid:"",key:"max_mana"}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/stats/get
execute store result score #li_cap zx.meta run data get storage manacore:out r.value 1

scoreboard players operation #li_back zx.meta = #li_cap zx.meta
scoreboard players set #li_15 zx.meta 15
scoreboard players operation #li_back zx.meta *= #li_15 zx.meta
scoreboard players operation #li_back zx.meta *= @s zx.li_px
scoreboard players operation #li_back zx.meta /= #1000 zx.meta
execute if score #li_back zx.meta matches ..0 run return 0

data modify storage manacore:in arg set value {uuid:"",value:0.0}
execute store result storage manacore:in arg.value double 1 run scoreboard players get #li_back zx.meta
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/mana/add

# 拾星 拾取奖励  【执行者】玩家
# 文案: 拾取「星点」时自身魔力值上限 +20 并恢复 20 魔力值，持续 8 秒。
# 上限用差值账本：重复拾取时先把旧的退掉再加，避免叠成 +40。
execute if score @s zx.star_m matches 1.. run function fallendream:equipment/armor/star_pick/mana_back

function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0

data modify storage manacore:in arg set value {uuid:"",key:"max_mana",value:20.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/stats/add
scoreboard players set @s zx.star_m 20

data modify storage manacore:in arg set value {uuid:"",value:20.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/mana/add

scoreboard players operation @s zx.star_e = #now manacore.meta
scoreboard players add @s zx.star_e 160

# 拾星 退还临时魔力上限  【执行者】玩家】 幂等：账本为 0 直接返回
execute unless score @s zx.star_m matches 1.. run return 0
function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run scoreboard players set @s zx.star_m 0
execute unless data storage zx:data self{ok:1b} run return 0

scoreboard players set #sp_bk zx.meta 0
scoreboard players operation #sp_bk zx.meta -= @s zx.star_m
data modify storage manacore:in arg set value {uuid:"",key:"max_mana",value:0.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
execute store result storage manacore:in arg.value double 1 run scoreboard players get #sp_bk zx.meta
function manacore:api/stats/add
scoreboard players set @s zx.star_m 0
scoreboard players set @s zx.star_e 0

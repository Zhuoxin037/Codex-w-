# 让拍 返魔（宏 $(sec)）  【执行者】主人
scoreboard players set #bo_m zx.meta 0
$scoreboard players set #bo_m zx.meta $(sec)
scoreboard players set #bo_10 zx.meta 10
scoreboard players operation #bo_m zx.meta *= #bo_10 zx.meta
execute if score #bo_m zx.meta matches ..0 run return 0
function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0
data modify storage manacore:in arg set value {uuid:"",value:0.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
execute store result storage manacore:in arg.value double 1 run scoreboard players get #bo_m zx.meta
function manacore:api/mana/add
execute at @s run particle minecraft:note ~ ~1 ~ 0.4 0.4 0.4 0.05 10 normal

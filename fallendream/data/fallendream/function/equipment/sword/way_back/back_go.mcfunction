$execute unless entity @e[type=marker,tag=zx.wb_lamp_$(uuid)] run return run function fallendream:equipment/sword/way_back/lost
# ---- 返还量：累计伤害 ×50%，上限 最大生命 ×40% ----
scoreboard players operation #wb_h zx.meta = @s zx.wb_dmg
scoreboard players operation #wb_h zx.meta /= #2 zx.meta

scoreboard players set #wb_mx zx.meta 0
function fallendream:lib/max_health_score
scoreboard players operation #wb_mx zx.meta = #max_hp zx.meta
scoreboard players operation #wb_cap zx.meta = #wb_mx zx.meta
scoreboard players operation #wb_cap zx.meta *= #4 zx.meta
scoreboard players operation #wb_cap zx.meta /= #10 zx.meta

execute if score #wb_h zx.meta > #wb_cap zx.meta run scoreboard players operation #wb_h zx.meta = #wb_cap zx.meta
scoreboard players operation #wb_h zx.meta /= #1000 zx.meta
execute if score #wb_h zx.meta matches 1.. run scoreboard players operation #heal_pt zx.meta = #wb_h zx.meta
execute if score #wb_h zx.meta matches 1.. run function fallendream:lib/heal

# ---- 瞬移（marker 就是放灯时站的位置）----
data modify storage zx:work owner_arg set from storage zx:data self
function fallendream:equipment/sword/way_back/teleport with storage zx:work owner_arg

# ---- 「流火」: 回到灯旁后, 灯 3 格内最近一个带「流火」的 -> 消耗它, 额外恢复 10% 最大生命 ----
#   ★ 此刻 @s 已经在灯的位置(上一行刚瞬移完), 所以"自身 3 格内"就是"灯 3 格内"。
#   ★ 用**第二次** lib/heal 而不是并进上面的返还量: 文案把这一笔写在"回到灯旁之后",
#     并进返还量会让"返还 50% / 上限 40%"那套读起来对不上; 同刻多次治疗本包已支持
#     (2026-10-19 修复, 绯缝+殓丝同击就是两笔)。
#   ★ 判定用 zx.status.liuhuo 标签, 摘标签走 tag/unmark —— 护甲 -20% 的修饰符在那里撤。
tag @e[tag=zx.wb_f] remove zx.wb_f
execute at @s run tag @e[type=!#fallendream:no_damage,tag=zx.status.liuhuo,distance=..3,sort=nearest,limit=1] add zx.wb_f
execute if entity @e[tag=zx.wb_f,limit=1] run function fallendream:lib/max_health_score
execute if entity @e[tag=zx.wb_f,limit=1] run scoreboard players operation #wb_b zx.meta = #max_hp zx.meta
execute if entity @e[tag=zx.wb_f,limit=1] run scoreboard players operation #wb_b zx.meta /= #10 zx.meta
execute if entity @e[tag=zx.wb_f,limit=1] run scoreboard players operation #wb_b zx.meta /= #1000 zx.meta
execute if entity @e[tag=zx.wb_f,limit=1] run scoreboard players operation #heal_pt zx.meta = #wb_b zx.meta
execute if entity @e[tag=zx.wb_f,limit=1] run function fallendream:lib/heal
execute if entity @e[tag=zx.wb_f,limit=1] run function fallendream:tag/unmark {target:"@e[tag=zx.wb_f,limit=1]",mark:"liuhuo"}
tag @e[tag=zx.wb_f] remove zx.wb_f

# ---- 从未低于 50% → 迅捷Ⅱ 3 秒 ----
execute if score @s zx.wb_low matches 0 run effect give @s minecraft:speed 3 1 true

playsound minecraft:entity.enderman.teleport player @a ~ ~ ~ 0.9 1.1
particle minecraft:portal ~ ~1 ~ 0.5 0.8 0.5 0.5 40 normal

function fallendream:equipment/sword/way_back/end

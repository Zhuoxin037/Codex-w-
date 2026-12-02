# 神裁 领域额外伤害判定 —— @s = 领域内的一只生物(由 field_tick 逐个 execute as)。
# 文案: "若其有虚弱、缓慢、发光三种效果中的任意一种，则额外受到一次相当于
#        自身基础攻击力的伤害，最多同时触发两种效果。"
# 1.21.5 实体 NBT 用 active_effects(蛇形命名), 按 id 判存在即可, 不读 amplifier。
scoreboard players set @s zx.vd_ne 0
execute if data entity @s active_effects[{id:"minecraft:weakness"}] run scoreboard players add @s zx.vd_ne 1
execute if data entity @s active_effects[{id:"minecraft:slowness"}] run scoreboard players add @s zx.vd_ne 1
execute if data entity @s active_effects[{id:"minecraft:glowing"}] run scoreboard players add @s zx.vd_ne 1
execute if score @s zx.vd_ne matches 3.. run scoreboard players set @s zx.vd_ne 2
execute if score @s zx.vd_ne matches 1.. run tag @s add zx.vd_extra

$execute unless entity $(vx_uuid) run return 0

# uuid
function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0

# ① 伤害: 当前剩余魔力 ×0.1(原版) / 最大魔力值 ×0.1(超限), 对"被击者 N 格内的全部生物"
data modify storage manacore:in arg set value {uuid:"",other_mul:0.1}
execute if score #td_ol zx.meta matches 1.. run data modify storage manacore:in arg set value {uuid:"",max_mana_mul:0.1}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
data modify storage zx:in arg set value {target:"@e[type=!#fallendream:no_damage,distance=..2]",damage:0.0,uncapped:1b}
execute if score #td_ol zx.meta matches 1.. run data modify storage zx:in arg.target set value "@e[type=!#fallendream:no_damage,distance=..3]"
data modify storage zx:in arg.damage set from storage manacore:out r.damage
data modify storage zx:in arg.s2_b_damage set value {n:0,d:1}
data modify storage zx:in arg.s2_b_damage set from storage manacore:out r.s2_b_damage
$execute at $(vx_uuid) run function fallendream:internal/attack/api_extra

# ② 点燃"未处于燃烧状态"的生物 5 秒(Fire=100 tick); 半径与 ① 同档(原版 2 / 超限 3)
#   ★ 逐实体交给 ignite 判(不能用 {Fire:1..} 过滤器: 会让整个函数加载失败)
$execute unless score #td_ol zx.meta matches 1.. at $(vx_uuid) as @e[type=!#fallendream:no_damage,distance=..2] run function fallendream:equipment/sword/tinder/ignite
$execute if score #td_ol zx.meta matches 1.. at $(vx_uuid) as @e[type=!#fallendream:no_damage,distance=..3] run function fallendream:equipment/sword/tinder/ignite

# ②.5 其中**原本未燃烧**的那批附「流火」(2026-11-27 补: 文案写了、旧代码只点燃没挂标签)
#   ★ 名单靠 ignite 的 zx.td_ign 快照 —— 点着之后 Fire 都是 100, 再判就分不出来了。
$execute at $(vx_uuid) if entity @e[tag=zx.td_ign,distance=0..] run function fallendream:tag/mark {target:"@e[tag=zx.td_ign,distance=0..]",mark:"liuhuo"}
tag @e[tag=zx.td_ign] remove zx.td_ign

# ③ 熄灭该武器(两版共用 —— 见头部 ③; 2026-10-12 用户确认原稿漏写"并熄灭该武器")
#   ★ 2026-12-01: 这一行原来和上面的注释挤在同一行, 整条命令被注释吃掉 ⇒ 武器永远
#     不熄灭、打一发就一直"复燃", 也不会走 dark 的反噬分支。已拆成独立一行。
scoreboard players set @s zx.td_on 0
#   ★ 当刻就换回"熄灭"外观(不等下一秒 second 的兜底): 火灭了, 剑要立刻冷下来
function fallendream:equipment/sword/tinder/visual/sync
#   ★ 熄灭的一声(与 dark 点燃那一下对称; 批 10 重写时漏掉, 2026-10-12 补回)
execute at @s run playsound minecraft:block.fire.extinguish player @a ~ ~ ~ 0.8 1.0

# ④ 超限: 附有「夜火」的生物额外受到一次同样的伤害
$execute if score #td_ol zx.meta matches 1.. at $(vx_uuid) run tag @e[type=!#fallendream:no_damage,distance=..3,tag=zx.status.yehuo] add zx.td_nf
execute if entity @e[tag=zx.td_nf,limit=1] run data modify storage zx:in arg set value {target:"@e[tag=zx.td_nf,distance=0..]",damage:0.0,uncapped:1b}
execute if entity @e[tag=zx.td_nf,limit=1] run data modify storage zx:in arg.damage set from storage manacore:out r.damage
execute if entity @e[tag=zx.td_nf,limit=1] run data modify storage zx:in arg.s2_b_damage set value {n:0,d:1}
execute if entity @e[tag=zx.td_nf,limit=1] run data modify storage zx:in arg.s2_b_damage set from storage manacore:out r.s2_b_damage
execute if entity @e[tag=zx.td_nf,limit=1] run function fallendream:internal/attack/api_extra
tag @e[tag=zx.td_nf,distance=0..] remove zx.td_nf

# 表现: 一圈火焰炸开(熄灭的一声在 ③ 那边 —— 它必须紧跟状态翻转的当刻)
$execute at $(vx_uuid) run particle minecraft:flame ~ ~1 ~ 0.6 0.5 0.6 0.06 24 normal
$execute at $(vx_uuid) run particle minecraft:lava ~ ~1 ~ 0.5 0.4 0.5 0.02 8 normal
$execute at $(vx_uuid) run playsound minecraft:item.firecharge.use player @a ~ ~ ~ 0.9 0.9

# [特效] 以**被击者**为圆心（不是玩家）：范围圈 + 点燃弧
$execute at $(vx_uuid) rotated ~ 0 run function fallendream:equip/fx/tinder/ignite

# 清理 victim
$tag $(vx_uuid) remove zx.victim

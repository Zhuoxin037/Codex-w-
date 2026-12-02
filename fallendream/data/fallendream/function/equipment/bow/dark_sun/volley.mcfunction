# ============================================================
# fallendream:equipment/bow/dark_sun/volley —— 影矢: 向命中位置周围最近的 4 个其他生物
# ------------------------------------------------------------
# 【执行者】射手(玩家), 由 fire ⑥ 调用
# 【入参】zx:work ds {uuid, u0..u3}
# 【文案】向命中位置 6 格内最近的四个其他生物释放一枚影矢。影矢造成一次相当于
#   自身当前魔力值 ×0.08 的伤害, 并使其附加「夜火」。
# 【★ 圆心 = marker 上的"命中位置" ★】不能直接 `at @e[tag=zx.ds_v]` ——
#   受害者可能已被 ④ 那一段打死, 那时它已从世界移除、坐标取不到
#   (所以 fire 在结算**之前**就把坐标落在 zx.ds_pos 上)。
# 【★ 一次选中全部目标 ★】四发影矢的伤害与附加完全相同(同一个公式、同一个射手)
#   ⇒ 算一次、用 `@e[tag=zx.ds_t]` 一次选中四只, with_from 会逐个展开去打,
#     tag/mark 也会对范围内每一只都附着。不需要写四遍循环。
# ============================================================

# ⓪ 命中位置还在吗(极端情况: marker 被别的清理带走)
execute unless entity @e[tag=zx.ds_pos,limit=1] run return 0

# ① 圈"命中位置 6 格内最近的 4 个其他生物"(排除被命中者)
#   ★ 超限(批 K7): 文案改成"范围内**全部**其他生物" ⇒ 去掉 sort/limit。
#     两行必须互斥 —— 都跑的话普通版会先圈 4 只、超限版再往同一批标签上叠加。
tag @e[tag=zx.ds_t,distance=0..] remove zx.ds_t
execute if score @s zx.ds_ol matches 0 at @e[tag=zx.ds_pos,limit=1] run tag @e[type=!#fallendream:no_damage,distance=..6,tag=!zx.ds_v,sort=nearest,limit=4] add zx.ds_t
execute if score @s zx.ds_ol matches 1 at @e[tag=zx.ds_pos,limit=1] run tag @e[type=!#fallendream:no_damage,distance=..6,tag=!zx.ds_v] add zx.ds_t

# 诊断锚 #ds_dbg7 = 这一轮影矢点到几只(0 = 周围没有其他生物, 属正常)
scoreboard players set #ds_dbg7 zx.meta 0
execute as @e[tag=zx.ds_t,distance=0..] run scoreboard players add #ds_dbg7 zx.meta 1

# ② 没有可选目标 -> 收工(影矢落空是合法结果)
execute unless entity @e[tag=zx.ds_t,distance=0..,limit=1] run return 0

# ③ 表现: 每只目标头顶一枚暗紫影矢扎下
execute as @e[tag=zx.ds_t] at @s run particle minecraft:item{item:{id:"minecraft:arrow",count:1}} ~ ~2.5 ~ 0.12 0.9 0.12 0.0 8 normal
execute as @e[tag=zx.ds_t] at @s run particle minecraft:soul_fire_flame ~ ~1 ~ 0.2 0.3 0.2 0.01 6 normal

# ④ 影矢伤害 = 当前魔力值 ×0.08(每只一份, 带射手归属)
#   ★ 超限(批 K7): 基数跟主段一起换成**最大**魔力值(fire ③ 已把它读进 ds.mm)。
data modify storage manacore:in arg set value {uuid:"",other_mul:0.08,other_base:-1.0}
execute if score @s zx.ds_ol matches 1 run data modify storage manacore:in arg.other_base set from storage zx:work ds.mm
data modify storage manacore:in arg.uuid set from storage zx:work ds.uuid
function manacore:api/damage/calc
data modify storage zx:work ds.sdmg set value 0.0
data modify storage zx:work ds.sdmg set from storage manacore:out r.damage
data modify storage zx:work ds.s2_b_sdmg set value {n:0,d:1}
data modify storage zx:work ds.s2_b_sdmg set from storage manacore:out r.s2_b_damage
#   ★ uncapped: 影矢与"这一箭本身"同刻落在同一只身上, 不加会被无敌帧吃掉(只剩夜火)
data modify storage zx:work a set value {target:"@e[tag=zx.ds_t]",damage:0.0,type:"minecraft:player_attack",uncapped:1b,u0:0,u1:0,u2:0,u3:0}
execute if data storage zx:config damage_type run data modify storage zx:work a.type set from storage zx:config damage_type
data modify storage zx:work a.damage set from storage zx:work ds.sdmg
data modify storage zx:work a.s2_b_damage set value {n:0,d:1}
data modify storage zx:work a.s2_b_damage set from storage zx:work ds.s2_b_sdmg
data modify storage zx:work a.u0 set from storage zx:work ds.u0
data modify storage zx:work a.u1 set from storage zx:work ds.u1
data modify storage zx:work a.u2 set from storage zx:work ds.u2
data modify storage zx:work a.u3 set from storage zx:work ds.u3
data modify storage zx:work a.num set from storage zx:work a.damage
data modify storage zx:work a.s2_b_num set value {n:0,d:1}
data modify storage zx:work a.s2_b_num set from storage zx:work a.s2_b_damage
function fallendream:lib/num/plain
function fallendream:internal/attack/submit_extra

# ⑤ 使其附加「夜火」(附着 -> tag/mark; 会跳过已带有/已死亡的)
data modify storage zx:work ic set value {target:"@e[tag=zx.ds_t]",mark:"yehuo"}
function fallendream:tag/mark with storage zx:work ic

# ⑥ 收尾
tag @e[tag=zx.ds_t,distance=0..] remove zx.ds_t

# [特效] 画在**命中位置**(不是射手脚下)
execute at @e[tag=zx.ds_pos,limit=1] rotated ~ 0 run function fallendream:equip/fx/dark_sun/lance

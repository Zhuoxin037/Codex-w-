# ============================================================
# fallendream:equipment/staff/bent_ray/chain —— 折径主动的一段(递归)
# ------------------------------------------------------------
# 【执行者】施法者(玩家)   【入参】#br_n = 当前段号(0 = 首段), zx.br_cur = 当前目标
# 【每一段做五件事】
#   ① 取本段独立乘区 1.2^n
#   ② 本体伤害 = 最大魔力值 ×0.04 × 乘区
#   ③ 加上固定 8 —— **不进乘区**(原文"不包含固定伤害")
#   ④ 打当前目标
#   ⑤ 段号到 6 就收; 否则找下一只(当前目标 5 格内最近的、带「折光」且未过期的、
#      链上没用过的) -> 消耗它的「折光」-> 换目标 -> 段号 +1 -> 递归
# 【★ 固定 8 怎么做到"不进乘区" ★】damage/calc 的公式是 (各项 + 固定 + …) × 乘区,
#   固定项天生在乘区**里**。所以分两次算:
#     第一次: max_mana_mul:0.04, independent_multiplier:1.2^n  -> d1(已含乘区)
#     第二次: other_base:d1, other_mul:1.0, custom_damage:8.0  -> d1 + 8(乘区 1.0)
#   第二次把"上一次的结果"当成 other_base 传进去, 是包内唯一能做 double 加法的路子。
# 【★ 为什么递归 ★】7 段结构完全一样; 展开写会撞 check.py 的「同文件相邻完全重复」。
#   递归深度最多 7, 远低于函数调用上限(同 anchor/ray 的射线递归)。
# 【★ 用过的怎么排除 ★】链上每一只都打 zx.br_used; 选下一只时用 tag=!zx.br_used。
#   这样 A->B->A 的来回不会发生(否则会在两只之间来回跳 6 次)。
# 【超限·折径(2026-10-23 批 K9)】本段的三件东西按档取(都存在**玩家身上**的 zx.br_ol):
#   系数 ×0.04→**×0.05** / 固定值 8→**18** / 连锁半径 5→**8 格** / 段上限 6→**8**;
#   另外"每有一层「折光」都会额外对除主光束锁定的生物以外离其最近的生物射出光束"
#   ⇒ ⑨ 之前先按目标身上的层数(zx.br_gn)发几道**分光束**(见 ol_side / ol_side_n)。
#   ★ 系数与固定值是 **double 字面量**, 塞不进计分项 ⇒ 只能"if 档位各写一条",
#     与"先灌原版、再被覆盖"的口径一致(没超限时读到的就是原版那两个数字)。
# ============================================================

# ① 当前目标必须还在
execute unless entity @e[tag=zx.br_cur,distance=0..,limit=1] run return 0

# ② 本段乘区
function fallendream:equipment/staff/bent_ray/pick_mul

# ③ 本体伤害 = 最大魔力值 ×0.04(超限 ×0.05) × 乘区
data modify storage manacore:in arg set value {uuid:"",max_mana_mul:0.04,independent_multiplier:1.0}
execute if score @s zx.br_ol matches 1 run data modify storage manacore:in arg.max_mana_mul set value 0.05
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
data modify storage manacore:in arg.independent_multiplier set from storage zx:work brm.mul
function manacore:api/damage/calc
data modify storage zx:work br.d1 set from storage manacore:out r.damage
data modify storage zx:work br.s2_b_d1 set value {n:0,d:1}
data modify storage zx:work br.s2_b_d1 set from storage manacore:out r.s2_b_damage

# ④ 固定 8(超限 18)留给命中侧在乘区之后相加；主体只计算一次，避免二次吃通道加成。
data modify storage zx:in arg set value {target:"@e[tag=zx.br_cur,distance=0..,limit=1]",damage:0.0,fixed_add:8.0}
execute if score @s zx.br_ol matches 1 run data modify storage zx:in arg.fixed_add set value 18.0
data modify storage zx:in arg.damage set from storage zx:work br.d1
data modify storage zx:in arg.s2_b_damage set value {n:0,d:1}
data modify storage zx:in arg.s2_b_damage set from storage zx:work br.s2_b_d1
execute at @e[tag=zx.br_cur,distance=0..,limit=1] run function fallendream:internal/attack/api_skill

# ⑥ 表现: 打到的这一下
execute at @e[tag=zx.br_cur,distance=0..,limit=1] run particle minecraft:end_rod ~ ~1 ~ 0.2 0.2 0.2 0.08 16 normal
execute at @e[tag=zx.br_cur,distance=0..,limit=1] run particle minecraft:enchanted_hit ~ ~1 ~ 0.3 0.3 0.3 0.12 12 normal

# ⑦ 首段 + 6 次连锁 = 段号 0..6; 到 6 就收(超限: 首段 + 8 次 ⇒ 到 8 就收)
#   ★ 上限放计分项(#br_max): 两档只差一个数字, 写两条 `matches N..` 会漏改;
#     而且下面 ol_side 的递归也要用"还剩几次才到顶"这个量。
scoreboard players set #br_max zx.meta 6
execute if score @s zx.br_ol matches 1 run scoreboard players set #br_max zx.meta 8
execute if score #br_n zx.meta >= #br_max zx.meta run return 0

# ⑧ 找下一只: 当前目标 **5 格**(超限 8 格)内最近的、带折光、链上没用过
#   ★ 半径是选择器的数字参数, 只能写字面量 ⇒ 按档各写一条(互斥, 不会叠加)。
tag @e[tag=zx.br_next,distance=0..] remove zx.br_next
execute if score @s zx.br_ol matches 0 at @e[tag=zx.br_cur,distance=0..,limit=1] run tag @e[type=!#fallendream:no_damage,distance=0.01..5,tag=zx.br_g,tag=!zx.br_used,sort=nearest,limit=1] add zx.br_next
execute if score @s zx.br_ol matches 1 at @e[tag=zx.br_cur,distance=0..,limit=1] run tag @e[type=!#fallendream:no_damage,distance=0.01..8,tag=zx.br_g,tag=!zx.br_used,sort=nearest,limit=1] add zx.br_next
#   ★ 折光过期(到期刻 <= #now)的不算: 标签可能还留着, 但已经失效
execute as @e[tag=zx.br_next,distance=0..] unless score @s zx.br_gl > #now manacore.meta run tag @s remove zx.br_next
execute unless entity @e[tag=zx.br_next,distance=0..,limit=1] run return 0

# ⑧.5 ★ 超限: "每有一层「折光」都会**额外**对除主光束锁定的生物以外离其最近的
#   生物射出光束(伤害独立计算)" ★
#   ★ 必须在 ⑨ 消除折光**之前**读层数 —— 消除了就数不出来了。
#   ★ "主光束锁定的生物" = ⑧ 刚选出来的 zx.br_next(下一棒), 分光束要**排除**它。
scoreboard players set #br_lay zx.meta 0
execute if score @s zx.br_ol matches 1 store result score #br_lay zx.meta run scoreboard players get @e[tag=zx.br_next,distance=0..,limit=1] zx.br_gn
execute if score #br_lay zx.meta matches 1.. run function fallendream:equipment/staff/bent_ray/ol_side_n

# ⑧.6 ★ 火种传递: 前一目标带「流火」/「夜火」-> 这次跳转命中的也附上同名标签 ★
#   基础: 只认「流火」("若前一目标带有「流火」，则使这次跳转命中的目标也附加「流火」")
#   超限: 流火->流火 / 夜火->夜火("带有「流火」或「夜火」…也附加「流火」或「夜火」")
#   ★ "前一目标" = 本段打中的 zx.br_cur; "跳转命中的目标" = ⑧ 刚选出的 zx.br_next。
#   ★ 必须排在 ⑩ 换目标之前 —— 之后再判 cur 就变成"下一棒"了。
#   ★ 先打临时标签再挂: 挂标记要走 tag/mark(受管词表), 选择器不能直接当它的 target 用。
tag @e[tag=zx.br_fire] remove zx.br_fire
tag @e[tag=zx.br_nfire] remove zx.br_nfire
execute if entity @e[tag=zx.br_cur,distance=0..,limit=1,tag=zx.status.liuhuo] run tag @e[tag=zx.br_next,distance=0..] add zx.br_fire
execute if score @s zx.br_ol matches 1 if entity @e[tag=zx.br_cur,distance=0..,limit=1,tag=zx.status.yehuo] run tag @e[tag=zx.br_next,distance=0..] add zx.br_nfire
execute if entity @e[tag=zx.br_next,distance=0..,limit=1,tag=zx.br_fire] at @e[tag=zx.br_next,distance=0..,limit=1] run function fallendream:tag/mark {target:"@e[tag=zx.br_next,distance=0..,limit=1]",mark:"liuhuo"}
execute if entity @e[tag=zx.br_next,distance=0..,limit=1,tag=zx.br_nfire] at @e[tag=zx.br_next,distance=0..,limit=1] run function fallendream:tag/mark {target:"@e[tag=zx.br_next,distance=0..,limit=1]",mark:"yehuo"}

# ⑨ 消除它的「折光」(原文"并消除其「折光」")
execute as @e[tag=zx.br_next,distance=0..,limit=1] at @s run function fallendream:equipment/staff/bent_ray/take_zg

# ⑩ 换目标、记"已用过"、段号 +1、递归
tag @e[tag=zx.br_cur,distance=0..] remove zx.br_cur
tag @e[tag=zx.br_next,distance=0..] add zx.br_cur
tag @e[tag=zx.br_next,distance=0..] add zx.br_used
tag @e[tag=zx.br_next,distance=0..] remove zx.br_next
scoreboard players add #br_n zx.meta 1
function fallendream:equipment/staff/bent_ray/chain

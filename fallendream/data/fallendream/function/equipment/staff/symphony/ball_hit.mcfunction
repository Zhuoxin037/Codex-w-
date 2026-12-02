# ============================================================
# fallendream:equipment/staff/symphony/ball_hit —— 交响普攻的命中回调
# ------------------------------------------------------------
# 【谁调用它】projectile/ball/hit 第 ⑥ 步(function $(hit) with entity @s data)
#   @s = 法球本体, 位置 = 命中点, 宏参数 = 球自己的 data
#   ⚠️ 此刻 zx.ball_hit 标签还没摘(ball/hit 第 ⑦ 步才清) —— 被命中的生物就用它圈。
# 【技能原文(lore 逐字)】
#   普攻命中生物后额外对其 1 格内的生物造成一次相当于自身最大魔力值 ×0.03 的固定伤害。
#   "其" = 法球命中的那只生物 ⇒ 它是圆心, 打的是它 1 格内的所有生物(含它自己)。
#   精准且连续精准 ≥3 时, 文案另给"范围半径扩大 1 格"(-> 2 格) 且"使命中的生物
#   附加「白昼梦」"。
#
# 【点数哪来的】出手那一刻就算好了(attack ⑤), 存在球上: data.spl。
#   ★ 命中段不做任何 calc —— 不能在这里"再算一遍", @s 是法球不是玩家,
#     要么反查玩家(一次 ≈10ms 的 NBT 序列化), 要么算出来的基数不是释放者的。
# 【★ 顺序: 先挂「白昼梦」, 再打溅射 ★】
#   文字上"附加"和"造成伤害"没有先后; 但溅射可能把目标打死, 死了就挂不上标签。
#   所以先挂。注意球的本体伤害在 ball/hit 第 ④ 步就结算完了 —— 那一发已经打死
#   的目标这里本来就挂不上, 这是全包统一接受的边界(打死了就挂不上)。
# ============================================================

# ① 圈"命中者 1 格内(精准连击 ≥3 时 2 格)的全部生物"
#   ★ 半径只能写字面量 ⇒ 按球上的 wide 标记分两档写互斥命令。
tag @e[tag=zx.sym_spl,distance=0..] remove zx.sym_spl
execute unless data entity @s data.wide as @e[tag=zx.ball_hit,distance=0..] at @s run tag @e[type=!#fallendream:no_damage,distance=..1] add zx.sym_spl
execute if data entity @s data.wide as @e[tag=zx.ball_hit,distance=0..] at @s run tag @e[type=!#fallendream:no_damage,distance=..2] add zx.sym_spl
execute unless entity @e[tag=zx.sym_spl,distance=0..,limit=1] run return 0

# ② 「白昼梦」: 只有一个命中者时才由它的主人施加(多目标时施加者仍是同一个人, 一次就够)
#   ★ 施加者必须是玩家 —— tag/mark 要用 @s 判"是不是玩家"来给「回光」记账,
#     这里 @s 是法球, 所以先按球的 u0..u3 反查回释放者(零 NBT)。
execute if data entity @s data.dream run function fallendream:equipment/staff/symphony/ball_dream with entity @s data

# ③ 结算溅射: 固定伤害 = 球上的 data.spl, 归属 = 球的释放者
data modify storage zx:work a set value {target:"@e[tag=zx.sym_spl]",damage:0.0,type:"minecraft:player_attack",u0:0,u1:0,u2:0,u3:0}
data modify storage zx:work a.attack_kind set value "staff"
data modify storage zx:work a.damage set from entity @s data.spl
data modify storage zx:work a.s2_b_damage set value {n:0,d:1}
data modify storage zx:work a.fixed set value 1b
data modify storage zx:work a.u0 set from entity @s data.u0
data modify storage zx:work a.u1 set from entity @s data.u1
data modify storage zx:work a.u2 set from entity @s data.u2
data modify storage zx:work a.u3 set from entity @s data.u3
data modify storage zx:work a.num set from storage zx:work a.damage
data modify storage zx:work a.s2_b_num set value {n:0,d:1}
function fallendream:lib/num/plain
function fallendream:internal/damage/with_from with storage zx:work a

# ④ 表现: 命中处一圈音符 + 清标记
execute at @s run particle minecraft:note ~ ~0.6 ~ 1.0 0.4 1.0 0.08 12 normal
execute at @s run playsound minecraft:block.note_block.harp player @a ~ ~ ~ 0.5 1.4
tag @e[tag=zx.sym_spl,distance=0..] remove zx.sym_spl

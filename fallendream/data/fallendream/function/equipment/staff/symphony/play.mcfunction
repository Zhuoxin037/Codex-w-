# ============================================================
# fallendream:equipment/staff/symphony/play —— 交响: 演奏判定(普攻算伤害之前跑一次)
# ------------------------------------------------------------
# 【谁调用它】symphony/attack 的 ①.5 —— 必须在**算伤害之前**, 因为判完就要改系数
# 【执行者】玩家 @s
# 【出参】storage zx:work sym
#     k     = 本次普攻按哪个系数算(自身最大魔力值 × k): 0.01 / 0.06 / 0.08 / 0.088
#     v     = 档位(0 未演奏或失败 / 1 良好 / 2 精准) —— 给表现与调试看, 不参与结算
#     wide  = 有 1b 时范围半径 2 格(精准且连击 ≥3); 没这个键 = 1 格
#     dream = 有 1b 时命中者附「白昼梦」; 没这个键 = 不附
#   ★ 每次进来先整份 set value 重置 —— 上一发留下的 wide / dream 不会串过来。
#
# 【技能原文(lore 逐字)】
#   使用后每 2 秒进一拍，技能期间总共进 8 拍。若自身在进拍时使用普攻则视为演奏。
#   ● 精准：演奏误差前后 0.2 秒内，本次普攻伤害提升为相当于自身最大魔力值 ×0.08
#     的伤害且不会消耗技能倍率。
#   ● 良好：演奏误差前后 0.5 秒内，本次普攻伤害提升为相当于自身最大魔力值 ×0.06
#     的固定伤害。
#   ● 失败：演奏误差超过 0.5 秒，本次伤害为原普攻伤害。
#   连续精准达到 3 次后，从第 3 次起，精准普攻伤害倍率提高 10%，范围半径扩大 1 格，
#   且使命中的生物附加「白昼梦」。
#
# 【★ 误差怎么算 ★】
#   不存倒计时, 只存"起手刻" zx.sym_t0, 每次要判的时候拿 #now 减出来:
#     已过刻数 = #now - zx.sym_t0;  相位 = 已过刻数 % 40(一拍 40 刻 = 2 秒)
#     到最近一拍的距离 d = min(相位, 40 - 相位)
#   d ≤ 4 刻(0.2 秒) = 精准;  d ≤ 10 刻(0.5 秒) = 良好;  其余 = 失败。
#   这样"节拍器"完全不需要每刻有人推进 —— 玩家下线、切维度、被时停都不影响拍子,
#   也不会出现"倒计时走歪、越打越偏"的累积误差。
#
# 【★ 连续精准怎么数: 连续 = 相邻两拍 ★】
#   拍号 = (已过刻数 + 20) / 40 —— 把"离哪一拍最近"折成一个整数, 记进 zx.sym_pb。
#   本次拍号 == 上次拍号 + 1 才算"连上", 否则连击从 1 重数。
#   拍号相同 = 这一拍已经演奏过 ⇒ 一拍只认一次演奏(按失败处理)。
#   法杖普攻门控 10 刻, 而精准窗口只有 9 刻宽, 所以同一拍拍不出第二发精准;
#   这条判据是给"良好窗口 21 刻宽"那档兜底的。
#
# 【★ 失败为什么不清连击 ★】
#   "连续精准"数的是**拍**。玩家一直平A的话, 每一拍里必然有好几次落在窗口外 ——
#   若它们也算"断", 连击永远攒不到 3。所以口径定为: 精准 +1 / 良好清零 /
#   窗口外什么都不动。良好是"差一点", 清零合理; 失败是"压根没踩拍子", 与拍无关。
# ============================================================

# ① 默认 = 不在演奏: 原普攻 ×0.01, 半径 1 格, 不附「白昼梦」
data modify storage zx:work sym set value {k:0.01,v:0}
execute unless score @s zx.sym_on matches 1 run return 0

# ①.5 防御: 上一发如果异常中断, 可能把"不消耗技能倍率"的标记留在身上 —— 先摘掉。
#   (正常流程在 attack 末尾也会摘; 这里是"下一发开始前"的第二道保险)
tag @s remove zx.mm_hold

# ② 已过刻数(超过 8 拍说明 tick 还没收尾 —— 按"不在演奏"处理)
scoreboard players operation #sym_el zx.meta = #now manacore.meta
scoreboard players operation #sym_el zx.meta -= @s zx.sym_t0
execute if score #sym_el zx.meta > #sym_len zx.meta run return 0

# ③ 相位(0 = 正落在拍上) + 拍号 + 到最近一拍的距离
scoreboard players operation #sym_ph zx.meta = #sym_el zx.meta
scoreboard players operation #sym_ph zx.meta %= #sym_beat zx.meta
scoreboard players operation #sym_pn zx.meta = #sym_el zx.meta
scoreboard players add #sym_pn zx.meta 20
scoreboard players operation #sym_pn zx.meta /= #sym_beat zx.meta
scoreboard players operation #sym_d zx.meta = #sym_beat zx.meta
scoreboard players operation #sym_d zx.meta -= #sym_ph zx.meta
execute if score #sym_ph zx.meta < #sym_d zx.meta run scoreboard players operation #sym_d zx.meta = #sym_ph zx.meta

# ④ 档位: 0 失败 / 1 良好 / 2 精准
scoreboard players set #sym_g zx.meta 0
execute if score #sym_d zx.meta matches ..10 run scoreboard players set #sym_g zx.meta 1
execute if score #sym_d zx.meta matches ..4 run scoreboard players set #sym_g zx.meta 2
execute if score #sym_g zx.meta matches 0 run return 0

# ⑤ 一拍只认一次演奏(拍号相同 = 这一拍已经算过了)
execute if score @s zx.sym_pb = #sym_pn zx.meta run return 0

# ⑥ 良好: 系数 ×0.06, 连击清零, 本拍记账
#   ★ 文案这一档写的是「**固定伤害**」(精准那条才是「伤害」) —— 所以带 fixed:1b,
#     由 attack 装球时写进 ball.fixed, 命中段走 a.fixed 跳过攻/暴/加算池。
#     fixed 落在球上而不是这里: 本体的结算在 projectile/ball/hit, 那边只认球的数据。
execute if score #sym_g zx.meta matches 1 run scoreboard players set @s zx.sym_pc 0
execute if score #sym_g zx.meta matches 1 run scoreboard players operation @s zx.sym_pb = #sym_pn zx.meta
execute if score #sym_g zx.meta matches 1 run data modify storage zx:work sym set value {k:0.06,v:1,fixed:1b}
execute if score #sym_g zx.meta matches 1 run return 0

# ⑦ 精准: 推进连击(相邻两拍才 +1, 否则从 1 重数)
scoreboard players set #sym_prev zx.meta 0
scoreboard players operation #sym_prev zx.meta = @s zx.sym_pb
scoreboard players add #sym_prev zx.meta 1
execute if score #sym_pn zx.meta = #sym_prev zx.meta run scoreboard players add @s zx.sym_pc 1
execute unless score #sym_pn zx.meta = #sym_prev zx.meta run scoreboard players set @s zx.sym_pc 1
scoreboard players operation @s zx.sym_pb = #sym_pn zx.meta
scoreboard players add @s zx.sym_pt 1

# ⑧ 精准基础档: ×0.08(文案"伤害提升为 ×0.08")
data modify storage zx:work sym set value {k:0.08,v:2}

# ⑨ 连续精准 ≥3: 倍率 +10%(0.08 × 1.1 = 0.088) / 半径 +1 格 / 附「白昼梦」
#   ★ 第 3 次本身就该吃到(文案"从第 3 次起"), 所以判的是 += 之后的层数。
#   ★ 0.088 直接写字面量, 不由 0.08 × 1.1 现算 —— 浮点最后一位会飘,
#     写死才能保证"同一档永远是同一个数", 也让 check / 面板对得上。
execute if score @s zx.sym_pc matches 3.. run data modify storage zx:work sym set value {k:0.088,v:2,wide:1b,dream:1b}
#   ★ 拍号/层数要显示就得先搬进假玩家: 文本组件里的 score.name 只认"玩家名或选择器",
#     写 @s 在部分版本会被当成字面名字(显示成 0 或直接报错), 假玩家是稳的写法。
scoreboard players operation #sym_pc zx.meta = @s zx.sym_pc
execute if score @s zx.sym_pc matches 3.. run title @s actionbar [{"text":"精准 ×","color":"aqua"},{"score":{"name":"#sym_pc","objective":"zx.meta"},"color":"aqua"},{"text":"　倍率 +10% · 范围 +1 格","color":"gray"}]

# ⑩ 「且不会消耗技能倍率」: **每一发精准**都不消耗 zx.mm_add(最大魔力值技能倍率加算池)。
#   做法 = 挂 zx.mm_hold(全包通用约定: 挂着的结算照样**吃到**加成, 但不清零,
#   见 lib/mm_add/hook_calc 与 lib/mm_add/take 的说明)。
#   ★ 挂的是"精准"这一档, 不是"连击 ≥3"那一档 —— 文案把这句话写在精准那一条里。
#   ★ 摘掉在 attack 的收尾段; 万一那一段没跑到, 下一发 play 的第 ①.5 步也会摘。
tag @s add zx.mm_hold

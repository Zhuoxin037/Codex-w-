# ============================================================
# fallendream:equipment/staff/symphony/attack —— 交响: 普攻(普通右键)
# ------------------------------------------------------------
# 【技能原文(lore 逐字)】
#   ✦ 普攻
#   魔力 100   ·   伤害 最大魔力值 ×0.01
#   普攻命中生物后额外对其 1 格内的生物造成一次相当于自身最大魔力值 ×0.03 的固定伤害。
# 【四要素】触发 = 普通右键(非潜行); 目标 = 法球命中的生物 + 其 1 格内; 次数 = 1 发。
# 【伤害口径】两段都走最大魔力值通道(mm): 本体 ×k, 溅射 ×0.03(固定伤害, 不吃攻/暴)。
#
# 【★ 演奏在这里判 ★】第 ①.5 步先跑 symphony/play, 它把"这一发按哪个系数算"写进
#   zx:work sym.k。所以"演奏"判的是**出手那一刻**的误差 —— 与文案"若自身在进拍时
#   使用普攻则视为演奏"一致(使用普攻 = 出手, 不是命中)。
#   精准 0.08 / 连击≥3 时 0.088; 良好 0.06; 失败或没在演奏 = 原普攻 0.01。
#
# 【★ 溅射为什么在出手时就算好 ★】
#   命中那一刻 @s 是法球, 不是玩家 —— 要拿"自身最大魔力值"就得反查释放者。
#   出手时玩家就在眼前, 直接 calc 一遍塞进球里(data.spl), 命中段只管照着这个数打,
#   零反查、零 NBT 序列化(卡顿条目: 反查玩家一次 ≈10ms)。
#   ★ 代价 = 这一发多算一次 calc, 所以加算池(mm_add / 共振 / 彼岸…)会在这一发里
#     被结算两次 —— 与"多段技能每段各 calc 一次"完全同款, 不是新问题。
#
# 【★ zx.mm_hold ★】精准那一发由 play 挂上"不消耗技能倍率"的标记, 这里收尾时必须摘。
#   摘的时机在**两次 calc 之后**(两段都要吃到加成、都不消费), 见 ⑦。
# ============================================================

# ① 拿 uuid
# ★ 法杖普攻间隔 0.5 秒(10 刻): 连点会被这里拦下(不扣魔力、不出球), 且必须排在
#   **扣魔力之前** —— 拦晚了就成了"扣了蓝但没出手"。
function fallendream:equipment/staff/gate
execute if score #st_gate zx.meta matches 0 run return fail
function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return fail

# ①.5 演奏判定 -> zx:work sym{k, v, wide?, dream?}
function fallendream:equipment/staff/symphony/play

# ② 只读检查: 魔力 100(普攻不进冷却)
data modify storage manacore:in arg set value {uuid:"",skill:"fallendream:sym_attack",mana:100.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/skill/check
scoreboard players set #sym_need zx.meta 0
execute store result score #sym_need zx.meta run data get storage manacore:in arg.mana 1
execute if data storage manacore:out r{reason:"mana"} run tellraw @s [{"text":"魔力不足(需要 ","color":"red"},{"score":{"name":"#sym_need","objective":"zx.meta"},"color":"red"},{"text":")","color":"red"}]
execute unless data storage manacore:out r{success:1b} run tag @s remove zx.mm_hold
execute unless data storage manacore:out r{success:1b} run return fail

# ③ 扣魔力 100
data modify storage manacore:in arg set value {uuid:"",value:100.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function fallendream:lib/mana/pay
execute if data storage manacore:out r{success:0b} run tag @s remove zx.mm_hold
execute if data storage manacore:out r{success:0b} run tellraw @s [{"text":"魔力不足(需要 ","color":"red"},{"score":{"name":"#sym_need","objective":"zx.meta"},"color":"red"},{"text":")","color":"red"}]
execute if data storage manacore:out r{success:0b} run return fail

# ④ 本体伤害: 最大魔力值 × k(k 由演奏档位决定)
data modify storage manacore:in arg set value {uuid:"",max_mana_mul:0.01}
data modify storage manacore:in arg.max_mana_mul set from storage zx:work sym.k
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
data modify storage zx:work sym_dmg set from storage manacore:out r.damage
#   ★ s2_b(第二段乘区分量)必须在这里就抄走 —— 下面 ⑤ 又会跑一次 calc, manacore:out
#     会被整份覆盖; 等到装球时再读, 读到的是溅射那一次的 s2_b。
data modify storage zx:work sym_s2b set from storage manacore:out r.s2_b_damage

# ⑤ 溅射伤害: 最大魔力值 ×0.03(固定伤害)
#   ★ 固定伤害 = 不吃攻击力/暴击/倍率加成的那个"点数", 由 a.fixed 在命中段标记;
#     这里只负责把点数算出来(它仍然是"相当于自身最大魔力值 ×0.03")。
data modify storage manacore:in arg set value {uuid:"",max_mana_mul:0.03}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
data modify storage zx:work sym_spl set from storage manacore:out r.damage

# ⑥ 装球: 本体 + 溅射点数 + 两个可选的"品质标记"
#   ★ 一律 set value 整份替换 —— 上一发的 wide / dream 绝不能串到这一发。
data modify storage zx:work ball set value {dmg:0.0,style:"symphony",hit:"fallendream:equipment/staff/symphony/ball_hit"}
data modify storage zx:work ball.dmg set from storage zx:work sym_dmg
data modify storage zx:work ball.s2_b_dmg set value {n:0,d:1}
data modify storage zx:work ball.s2_b_dmg set from storage zx:work sym_s2b
data modify storage zx:work ball.spl set from storage zx:work sym_spl
execute if data storage zx:work sym.wide run data modify storage zx:work ball.wide set value 1b
execute if data storage zx:work sym.dream run data modify storage zx:work ball.dream set value 1b
#   ★ 良好这一档文案写的是「固定伤害」⇒ play 在 sym 上带 fixed:1b, 转写到球上,
#     命中段会据此给 a.fixed, 让本体跳过攻/暴/加算池(溅射本来就是固定伤害)。
execute if data storage zx:work sym.fixed run data modify storage zx:work ball.fixed set value 1b

# ⑦ 收尾: 摘掉"不消耗技能倍率"的标记 + 清临时数, 再射出去
tag @s remove zx.mm_hold
data remove storage zx:work sym_dmg
data remove storage zx:work sym_spl
data remove storage zx:work sym_s2b
function fallendream:equipment/staff/attack

# ⑧ 表现: 精准 / 良好给一层可见反馈(失败什么都不出)
execute if data storage zx:work sym{v:2} at @s run particle minecraft:note ~ ~1.4 ~ 0.5 0.5 0.5 0.05 12 normal
execute if data storage zx:work sym{v:1} at @s run particle minecraft:crit ~ ~1.4 ~ 0.4 0.4 0.4 0.02 6 normal

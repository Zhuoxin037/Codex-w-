# ============================================================
# fallendream:equipment/staff/symphony/skill —— 交响: 主动技能(潜行右键)
# ------------------------------------------------------------
# 【技能原文(lore 逐字)】
#   ✦ 主动技能
#   魔力 350   ·   冷却 80 秒
#   使用后每 2 秒进一拍，技能期间总共进 8 拍。若自身在进拍时使用普攻则视为演奏。
#   (三档判定与连击规则见 symphony/play 的头部)
#
# 【这里只做三件事】扣费起冷却 -> 把"起手刻"记下来 -> 表现。
#   ★ 拍子**不用任何计时器推进**: 只存 zx.sym_t0(#now 那一刻), 之后谁要判都拿
#     #now 减它。core/tick 里的 symphony/tick 只负责"进拍那一瞬的音效/报拍号"
#     与"8 拍走完收尾", 玩家下线、切维度、被时停都不会把拍子带歪。
#   ★ 五个计分项(全部登记在 core/load, 重置清单见 event/player_reset):
#     zx.sym_on 1 = 演奏中            zx.sym_t0 = 起手刻(#now)
#     zx.sym_pb = 上一次认的拍号      zx.sym_pc = 连续精准层数
#     zx.sym_pt = 本次精准总次数(≥6 换下一次最大魔力值技能 +20%)
# ============================================================

# ① 拿 uuid
function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return fail

# ② 只读检查: 冷却 + 魔力 350
data modify storage manacore:in arg set value {uuid:"",skill:"fallendream:symphony",mana:350.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/skill/check
execute if data storage manacore:out r{reason:"cooldown"} run tellraw @s [{"text":"交响冷却中，还剩 ","color":"red"},{"nbt":"r.remaining","storage":"manacore:out"},{"text":" tick","color":"red"}]
execute if data storage manacore:out r{reason:"mana"} run tellraw @s [{"text":"魔力不足(需要 350)","color":"red"}]
execute unless data storage manacore:out r{success:1b} run return fail

# ③ 扣魔力 350
data modify storage manacore:in arg set value {uuid:"",value:350.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function fallendream:lib/mana/pay
execute if data storage manacore:out r{success:0b} run tellraw @s [{"text":"魔力不足(需要 350)","color":"red"}]
execute if data storage manacore:out r{success:0b} run return fail

# ④ 起冷却 80 秒
data modify storage manacore:in arg set value {uuid:"",skill:"fallendream:symphony",cooldown_seconds:80.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/cooldown/start

# ⑤ 起拍: 起手刻 + 五个计数器复位
#   ★ sym_pb 置 -1: 第 1 拍的拍号是 1, 而 -1 + 1 = 0 ≠ 1 ⇒ 第一拍按"非连续"从 1 数,
#     符合"连续精准 3 次起"的口径(第 1 次不可能是第 2 次连击)。
scoreboard players operation @s zx.sym_t0 = #now manacore.meta
scoreboard players set @s zx.sym_on 1
scoreboard players set @s zx.sym_pb -1
scoreboard players set @s zx.sym_pc 0
scoreboard players set @s zx.sym_pt 0

# ⑥ 表现: 起手三连音 + 报第一句
playsound minecraft:block.note_block.chime player @a ~ ~ ~ 0.8 1.0
playsound minecraft:block.note_block.bell player @a ~ ~ ~ 0.6 1.4
execute at @s run particle minecraft:note ~ ~1.2 ~ 1.0 0.6 1.0 0.1 20 normal
title @s actionbar [{"text":"演奏开始　共 8 拍（每 2 秒一拍）","color":"light_purple"}]

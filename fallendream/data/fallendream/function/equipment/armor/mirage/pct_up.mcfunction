# ============================================================
# fallendream:equipment/armor/mirage/pct_up —— 幻昼: 基础攻击力 +2%，持续 8 秒
# ------------------------------------------------------------
# 【执行者】玩家(施加者, 由 dream_roll ⑤ 反查出来)
# 【文案(逐字)】"当附带「白昼梦」的生物受到伤害后则时停 1 秒，之后自身基础攻击力 +2%，
#   持续 8 秒。"
# 【★ 刷新式, 不叠层 ★】文案没写"可叠加"（套装那两条才写了），所以每次触发只是
#   把 +2% 重新按当前面板算一遍并把到期刻推到 8 秒后。
# 【★ 为什么要先退再读 ★】"2%" 的基准若是含自己这一份的面板, 反复触发会滚雪球。
#   先把上一次的账退掉 -> 读干净面板 -> 再按 2% 加上, 永远不会自我引用。
# 【账本】zx.mr_pct = 已经加在面板 base_attack 上的量(×1000 定点);
#   zx.mr_pend = 到期刻(绝对 tick)。
# 【口径】走 manacore api/stats/add 的 base_attack —— 和技能公式同源(涤火/止战同款)。
# ============================================================

# ① 先退掉上一次的 +2%
execute if score @s zx.mr_pct matches 1.. run function fallendream:equipment/armor/mirage/pct_back

# ② 读干净的面板基础攻击力(×1000)
function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0
data modify storage manacore:in arg set value {uuid:"",key:"base_attack"}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/stats/get
scoreboard players set @s zx.mr_b0 0
execute store result score @s zx.mr_b0 run data get storage manacore:out r.value 1000

# ③ 目标量 = b0 × 2 ÷ 100（b0 已经是 ×1000 定点, 直接除 100 即得"2%"的定点值）
scoreboard players set #mr_p zx.meta 2
scoreboard players operation #mr_w zx.meta = @s zx.mr_b0
#   ★ 上界: b0 是 ×1000 定点, 乘 2 之前先夹到 INT32_MAX / 2
scoreboard players set #mr_cap zx.meta 1073741823
execute if score #mr_w zx.meta > #mr_cap zx.meta run scoreboard players operation #mr_w zx.meta = #mr_cap zx.meta
scoreboard players operation #mr_w zx.meta *= #mr_p zx.meta
scoreboard players set #mr_100 zx.meta 100
scoreboard players operation #mr_w zx.meta /= #mr_100 zx.meta
execute if score #mr_w zx.meta matches ..0 run return 0

# ④ 加到面板
data modify storage manacore:in arg set value {uuid:"",key:"base_attack",value:0.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
execute store result storage manacore:in arg.value double 0.001 run scoreboard players get #mr_w zx.meta
function manacore:api/stats/add
scoreboard players operation @s zx.mr_pct = #mr_w zx.meta

# ⑤ 到期刻 = 现在 + 160 刻(8 秒)
scoreboard players operation @s zx.mr_pend = #now manacore.meta
scoreboard players add @s zx.mr_pend 160

# ⑥ 表现
execute at @s run particle minecraft:end_rod ~ ~1 ~ 0.3 0.4 0.3 0.02 8 normal

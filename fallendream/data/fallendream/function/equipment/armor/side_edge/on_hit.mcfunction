# ============================================================
# fallendream:equipment/armor/side_edge/on_hit —— 背后一刀: 真伤 + 击退 2 格 + 打断
# ------------------------------------------------------------
# 【谁调用它】internal/attack/dispatch_melee（普通近战每次命中）  【执行者】玩家
# 【宏参数】zx:combat events[-1].event —— $(vx_uuid) 是刚被打中的那只
# 【文案】"若自身在其背后攻击被记录的生物，则使其受到一次相当于自身基础攻击力 ×3 的
#   真实伤害，之后被击退 2 格并打断其当前的动作或蓄力。"
# 【★ "背后"怎么判 ★】比较**朝向**: 玩家站在生物身后时, 两人的朝向大致相同
#   ⇒ |玩家 yaw − 生物 yaw| < 90° 就算背后。用 yaw 而不用坐标点积, 是因为点积要
#   平方距离, 坐标大了会溢出 INT32; yaw 只在 (−180,180], 取模后算差非常安全。
# 【★ 打断 ★】原版没有"打断动作"的 API, 这里用 lib/timestop 定格 4 刻(0.2 秒)
#   —— 蓄力/动作会被这一下直接截断, 而且会自动还原 NoAI, 不是永久定住。
# ============================================================

# ① 穿了吗
tag @a[tag=zx.sde_src] remove zx.sde_src
execute unless items entity @s armor.legs *[custom_data~{zx:["side_edge"]}] run return 0

# ② 打的是不是"被记录的那一只"，且还在 4 秒窗口里
$execute as $(vx_uuid) unless entity @s[tag=zx.sde_rec] run return 0
$execute unless score $(vx_uuid) zx.sde_e > #now manacore.meta run return 0

# ③ 背后判定: 两边 yaw ×100 比差, 绕回 (−18000,18000] 后取绝对值
execute store result score #se_py zx.meta run data get entity @s Rotation[0] 100
$execute store result score #se_cy zx.meta run data get entity $(vx_uuid) Rotation[0] 100
scoreboard players operation #se_d zx.meta = #se_py zx.meta
scoreboard players operation #se_d zx.meta -= #se_cy zx.meta
scoreboard players add #se_d zx.meta 18000
scoreboard players set #se_360 zx.meta 36000
scoreboard players operation #se_d zx.meta %= #se_360 zx.meta
scoreboard players remove #se_d zx.meta 18000
execute if score #se_d zx.meta matches ..-1 run scoreboard players operation #se_d zx.meta *= #-1 zx.meta
execute if score #se_d zx.meta matches 9000.. run return 0

# ④ 数值: 基础攻击力 ×3 真实伤害（面板口径, 读不到就退回原版攻击力）
function fallendream:lib/in_bak
function fallendream:lib/uuid
data modify storage manacore:in arg set value {uuid:"",key:"base_attack"}
execute if data storage zx:data self{ok:1b} run data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
execute if data storage zx:data self{ok:1b} run function manacore:api/stats/get
scoreboard players set #se_atk zx.meta 0
execute if data storage zx:data self{ok:1b} run execute store result score #se_atk zx.meta run data get storage manacore:out r.value
execute if score #se_atk zx.meta matches ..0 run execute store result score #se_atk zx.meta run attribute @s minecraft:attack_damage get 1
execute if score #se_atk zx.meta matches ..0 run scoreboard players set #se_atk zx.meta 1
scoreboard players operation #se_atk zx.meta *= #3 zx.meta
data modify storage zx:work se set value {num:0.0,u0:0,u1:0,u2:0,u3:0}
execute store result storage zx:work se.num double 1 run scoreboard players get #se_atk zx.meta
execute store result storage zx:work se.u0 int 1 run scoreboard players get @s manacore.u0
execute store result storage zx:work se.u1 int 1 run scoreboard players get @s manacore.u1
execute store result storage zx:work se.u2 int 1 run scoreboard players get @s manacore.u2
execute store result storage zx:work se.u3 int 1 run scoreboard players get @s manacore.u3
function fallendream:lib/in_restore

# 标出"这一刀是谁砍的": 击退要知道背离谁(此刻 @s 还是玩家, 切过去就找不回来了)
tag @s add zx.sde_src
$execute as $(vx_uuid) run function fallendream:equipment/armor/side_edge/strike

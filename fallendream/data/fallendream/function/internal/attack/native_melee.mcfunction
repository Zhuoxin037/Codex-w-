advancement revoke @s only fallendream:internal/attack_melee
execute if data storage zx:work hit_success_stack[-1] run return 0
execute if data storage zx:combat events[-1].event run return 0
function fallendream:lib/atk_charge
function fallendream:lib/victim
execute unless data storage zx:victim context.vx_uuid run return 0
data modify storage zx:combat input set value {kind:"melee",actual:0,vx_uuid:"",u0:0,u1:0,u2:0,u3:0,chain:0}
data modify storage zx:combat input.vx_uuid set from storage zx:victim context.vx_uuid
execute store result storage zx:combat input.u0 int 1 run scoreboard players get @s manacore.u0
execute store result storage zx:combat input.u1 int 1 run scoreboard players get @s manacore.u1
execute store result storage zx:combat input.u2 int 1 run scoreboard players get @s manacore.u2
execute store result storage zx:combat input.u3 int 1 run scoreboard players get @s manacore.u3
function fallendream:internal/attack/native_amount with storage zx:combat input
execute unless data storage zx:combat input{valid:1b} run return 0
function fallendream:internal/attack/open
function fallendream:internal/native/start {melee:1}
execute if data storage zx:combat events[-1].event.was{borrow_fire:1b} if score @s zx.atk_ok matches 1 run function fallendream:equipment/armor/borrow_fire/basic_attack with storage zx:combat events[-1].event
function fallendream:equipment/staff/fate_thread/on_damage with storage zx:combat events[-1].event
# ---- 连点护栏(2026-12-01): 同一玩家 3 刻内第二次平A, 只算伤害与飘字, 不再跑装备命中链 ----
#   【为什么需要】平A 现在也绕过原版受伤冷却(bypasses_cooldown) ⇒ 连点器不再被无敌帧吃掉。
#     伤害那一头有原版攻击冷却的 0.2 倍下限托着(手动连点 4~6 次/秒反而**低于**正常节奏),
#     但"状态 / 层数 / 特效"是按**命中次数**走的 ⇒ 20 次/秒会把粒子和临时量刷爆。
#   【阈值 3 刻, 不是 8】攻速能被「陨星」×2 与「神经衰弱石」叠到 ≈4.8 次/秒,
#     正常满蓄力的最小间隔约 4 刻; 取 8 刻会把正常攻速流一起拦掉。3 刻 ≈ 6.7 次/秒,
#     只有连点器会撞到。
#   【只跳 dispatch】上面的 lib/atk_charge、native_amount(飘字采样)、事件登记照常跑,
#     伤害数值与飘字完全不受影响, 被跳过的只是几十个装备命中钩子。
scoreboard players operation #pa_n zx.meta = #now manacore.meta
scoreboard players remove #pa_n zx.meta 2
execute unless score @s zx.pa_lt >= #pa_n zx.meta run function fallendream:internal/attack/dispatch_melee
function fallendream:internal/attack/close

# 幻象 主动结算(单个路径目标) —— @s = 路径上的一只生物。
# 【用户 2026-12-02 定稿】路径目标有「本质」时消耗全部层数，
#   时停相当于其本质层数的时间（最高 3 秒），之后造成基础攻击力 ×2 真实伤害；
#   若有生物处于侵蚀丢失仇恨状态，则以上伤害额外再提高 30%（独立乘区）。
# 【入参】zx:work il.u0..u3 = 施法者 UUID 四 int（由 path_stops 写好）。

# ① 时停秒数 = min(本质层数, 3)
scoreboard players operation #il_sec zx.meta = @s zx.j_ess
execute if score #il_sec zx.meta matches 4.. run scoreboard players set #il_sec zx.meta 3
scoreboard players set #il_tk zx.meta 20
scoreboard players operation #il_tk zx.meta *= #il_sec zx.meta
data modify storage zx:work ilts set value {target:"@s",ticks:20}
execute store result storage zx:work ilts.ticks int 1 run scoreboard players get #il_tk zx.meta
function fallendream:lib/timestop with storage zx:work ilts

# ② 消耗全部本质
scoreboard players set @s zx.j_ess 0

# ③ 伤害: 基础攻击力 ×2 真实伤害；侵蚀目标独立乘区 ×1.3
data modify storage manacore:in arg set value {uuid:"",attack_mul:2.0,independent_multiplier:1.0}
data modify storage manacore:in arg.uuid set from storage zx:work il.uuid
execute if entity @s[tag=zx.j_eroded] run data modify storage manacore:in arg.independent_multiplier set value 1.3
function manacore:api/damage/calc
data modify storage zx:work a set value {target:"@s",type:"fallendream:true_damage",uncapped:1b,u0:0,u1:0,u2:0,u3:0,num:0.0}
data modify storage zx:work a.u0 set from storage zx:work il.u0
data modify storage zx:work a.u1 set from storage zx:work il.u1
data modify storage zx:work a.u2 set from storage zx:work il.u2
data modify storage zx:work a.u3 set from storage zx:work il.u3
data modify storage zx:work a.num set from storage manacore:out r.damage
function fallendream:lib/num/plain
function fallendream:internal/damage/with_from with storage zx:work a

# ④ 表现
particle minecraft:portal ~ ~1 ~ 0.3 0.5 0.3 0.02 8 normal

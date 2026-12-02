# ============================================================
# fallendream:equipment/armor/star_pick/spawn —— 法球满后又拿到法球: 换一个「星点」
# ------------------------------------------------------------
# 【谁调用它】profession/mage/add_orb（法球已满那一支）   【执行者】玩家
# 【流程】① 记下主人 UUID 四整型 ② 算好"自毁伤害"(最大魔力 ×0.02) ③ 旧星点自毁
#         ④ 在自己 4 格内随机位置召唤新星点
# 【★ 位置为什么用宏 ★】`positioned ^ ^ ^N` 的 N 必须是字面量，而随机半径是
#   算出来的 —— 只能把 yaw/dist 写进 storage，交给 spot 宏展开（RULES 宏条）。
# ============================================================

# ① 主人 UUID 四整型
data modify storage zx:work sp set value {u0:0,u1:0,u2:0,u3:0}
execute store result storage zx:work sp.u0 int 1 run scoreboard players get @s manacore.u0
execute store result storage zx:work sp.u1 int 1 run scoreboard players get @s manacore.u1
execute store result storage zx:work sp.u2 int 1 run scoreboard players get @s manacore.u2
execute store result storage zx:work sp.u3 int 1 run scoreboard players get @s manacore.u3

# ② 自毁伤害: 最大魔力 ×0.02 -> 纯数字字符串(连 UUID 一起打包给 pop)
data modify storage manacore:in arg set value {uuid:"",max_mana_mul:0.02}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
data modify storage zx:work spd set value {num:0.0,u0:0,u1:0,u2:0,u3:0}
data modify storage zx:work spd.num set from storage manacore:out r.damage
data modify storage zx:work spd.u0 set from storage zx:work sp.u0
data modify storage zx:work spd.u1 set from storage zx:work sp.u1
data modify storage zx:work spd.u2 set from storage zx:work sp.u2
data modify storage zx:work spd.u3 set from storage zx:work sp.u3

# ③ 旧星点自毁（有才炸）
function fallendream:equipment/armor/star_pick/pop with storage zx:work spd

# ④ 新星点: 8 个方向(45°) × 2~4 格
function fallendream:lib/rnd
scoreboard players operation #sp_a zx.meta = #rnd zx.meta
scoreboard players operation #sp_a zx.meta %= #8 zx.meta
scoreboard players set #sp_45 zx.meta 45
scoreboard players operation #sp_a zx.meta *= #sp_45 zx.meta
function fallendream:lib/rnd
scoreboard players operation #sp_r zx.meta = #rnd zx.meta
scoreboard players operation #sp_r zx.meta %= #3 zx.meta
scoreboard players add #sp_r zx.meta 2

data modify storage zx:work sp2 set value {yaw:0,dist:0}
execute store result storage zx:work sp2.yaw int 1 run scoreboard players get #sp_a zx.meta
execute store result storage zx:work sp2.dist int 1 run scoreboard players get #sp_r zx.meta
function fallendream:equipment/armor/star_pick/spot with storage zx:work sp2

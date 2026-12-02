# ============================================================
# fallendream:equipment/armor/star_pick/second —— 拾星每秒入口
# ------------------------------------------------------------
# 【谁调用它】#manacore:event/second（对全部玩家跑：临时上限到期要能退回去）
# 【两件事】① 站在自己名下的「星点」1.6 格内就拾取 ② 8 秒到点把 +20 上限退回
# ============================================================
function fallendream:lib/in_bak

# ① 拾取：把玩家 UUID 四整型写进 storage，交给宏去匹配星点上的同一组数
data modify storage zx:work sp set value {u0:0,u1:0,u2:0,u3:0}
execute store result storage zx:work sp.u0 int 1 run scoreboard players get @s manacore.u0
execute store result storage zx:work sp.u1 int 1 run scoreboard players get @s manacore.u1
execute store result storage zx:work sp.u2 int 1 run scoreboard players get @s manacore.u2
execute store result storage zx:work sp.u3 int 1 run scoreboard players get @s manacore.u3
function fallendream:equipment/armor/star_pick/pick with storage zx:work sp

# ② 临时上限到期（账本 zx.star_m 记"已经加了多少"）
execute if score @s zx.star_m matches 1.. unless score @s zx.star_e > #now manacore.meta run function fallendream:equipment/armor/star_pick/mana_back

function fallendream:lib/in_restore

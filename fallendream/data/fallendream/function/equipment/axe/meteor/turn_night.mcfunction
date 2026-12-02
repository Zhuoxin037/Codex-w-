# ============================================================
# fallendream:equipment/axe/meteor/turn_night —— 熔星: 「流火」转「夜火」(每次技能 1 次)
# ------------------------------------------------------------
# 【谁调用它】meteor/fall ③.5(陨石结算之后、挂流火之前)
# 【执行者】动手的玩家   【位置】他身上
# 【文案】"期间陨石命中附有「流火」的生物时，将其「流火」转换为「夜火」，每次技能仅限 1 次。"
# 【★ 只认"砸中之前就带着流火"的 ★】调用点在 ③.7 挂流火之前 —— 此刻还带
#   zx.status.liuhuo 的就是命中前已附着的, 刚被本颗陨石挂上的不会误转。
# 【★ 每次技能仅 1 次 ★】zx.mt_nf 由 cast 清零; 用掉一次置 1, 本次形态内不再转。
#   (注意: 超限「大陨石」那条不受这里限制 —— 它的文案没有"每次技能仅限 1 次"。)
# 【★ 转换 = 先 unmark 再 mark ★】只 mark 夜火不 unmark 流火的话, 流火那条
#   -20% 护甲的 attribute modifier 会永远留在生物身上(撤销只写在 tag/unmark_one)。
# 【★ 先打临时标签 ★】unmark 之后那只身上就没有 zx.status.liuhuo 了, 第二个
#   选择器会当场选不到它 —— 必须先按"转换前"的条件圈出来。
# ============================================================

# ① 本次技能已经转过 -> 收工
execute if score @s zx.mt_nf matches 1.. run return 0

# ② 圈一只: 本次陨石受击者里最近的一个、且带「流火」
execute unless entity @e[tag=zx.mt_hit,tag=zx.status.liuhuo,distance=0..,limit=1] run return 0
execute at @s run tag @e[tag=zx.mt_hit,tag=zx.status.liuhuo,distance=0..,sort=nearest,limit=1] add zx.mt_nf_t
execute unless entity @e[tag=zx.mt_nf_t,distance=0..,limit=1] run return 0

# ③ 记账 + 转换
scoreboard players set @s zx.mt_nf 1
execute at @s run function fallendream:tag/unmark {target:"@e[tag=zx.mt_nf_t,distance=0..]",mark:"liuhuo"}
execute at @s run function fallendream:tag/mark {target:"@e[tag=zx.mt_nf_t,distance=0..]",mark:"yehuo"}

# ④ 表现 + 清临时标签
execute at @e[tag=zx.mt_nf_t,distance=0..] run particle minecraft:soul_fire_flame ~ ~1 ~ 0.3 0.4 0.3 0.02 12 normal
execute at @e[tag=zx.mt_nf_t,distance=0..] run playsound minecraft:block.fire.extinguish player @a ~ ~ ~ 0.7 1.4
tag @e[tag=zx.mt_nf_t,distance=0..] remove zx.mt_nf_t

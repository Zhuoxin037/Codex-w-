# ============================================================
# fallendream:equipment/sword/empty_seat/dmg —— 前方单目标：固定伤害 + 虚弱Ⅱ
# ------------------------------------------------------------
# @s = 目标。伤害 = #es_d（cast 里算好的 6×占位数），绕开 api/damage/calc。
# ============================================================
data modify storage zx:work a set value {fixed:1b,target:"@s",type:"minecraft:player_attack"}
data modify storage zx:work a.num set value 0.0
execute store result storage zx:work a.num double 1.0 run scoreboard players get #es_d zx.meta
function fallendream:lib/num/plain
execute if data storage zx:config damage_type run data modify storage zx:work a.type set from storage zx:config damage_type
data modify storage zx:work a.u0 set from storage zx:work es.u0
data modify storage zx:work a.u1 set from storage zx:work es.u1
data modify storage zx:work a.u2 set from storage zx:work es.u2
data modify storage zx:work a.u3 set from storage zx:work es.u3
function fallendream:internal/attack/submit_skill

# 虚弱Ⅱ: 原版 5 秒 / 超限 6 秒; 目标附有「白昼梦」时各 +2 秒(2026-11-27 合稿)
#   ★ /effect 的秒数只能是字面量(不能代变量) ⇒ 四档各写一条互斥命令。
#   ★ 判据读结算**之后**的标签: 这一发固定伤害不吃白昼梦的乘区(它挂的是施法者自己),
#     而白昼梦本身是别处贴上去的, 这一刻读到的就是"打它之前有没有"。
#   ★ #es_ol 由 cast 开窗那一刻写好, 本函数在目标上下文跑, 判的是同一个 zx.meta 假名。
execute if score #es_ol zx.meta matches 0 unless entity @s[tag=zx.status.dream] run effect give @s minecraft:weakness 5 1 true
execute if score #es_ol zx.meta matches 0 if entity @s[tag=zx.status.dream] run effect give @s minecraft:weakness 7 1 true
execute if score #es_ol zx.meta matches 1 unless entity @s[tag=zx.status.dream] run effect give @s minecraft:weakness 6 1 true
execute if score #es_ol zx.meta matches 1 if entity @s[tag=zx.status.dream] run effect give @s minecraft:weakness 8 1 true

execute at @s run particle minecraft:enchant ~ ~1 ~ 0.4 0.5 0.4 0.4 12 normal
execute at @s run particle minecraft:dust{color:[0.55,0.55,0.62],scale:1.2} ~ ~1 ~ 0.4 0.5 0.4 0.02 10 normal

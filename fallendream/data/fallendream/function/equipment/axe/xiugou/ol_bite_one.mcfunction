# ============================================================
# fallendream:equipment/axe/xiugou/ol_bite_one —— 超限·锈犬对单个目标的一口(宏)
# ------------------------------------------------------------
# 【执行者】被咬的目标
# 【宏参数】fallendream:work xg {dmg,bd,burst,u0..u3}
#   dmg   = 每口伤害(cast 时已经乘过 2 = 基础攻击力 ×2)
#   bd    = 连击满 5 次补的那一下(基础攻击力 ×5)
#   burst = 1 表示这一口之后要补
# 【sm:1b 是什么】投递参数里的"本次伤害来自召唤物"标记。锈犬的 +30% 承伤
#   (zx.svul)只认带这个标记的伤害 —— 判据在 internal/damage/one 的钩子里,
#   所以**每一条召唤物的伤害都要自己打这个标记**才有那份加成。
# ============================================================
# 【噬心(2026-11-27 文案, 修订版)】同 bite_one: same(同一只犬再次咬中同一只猎物)且
#   仍带「噬心」才改真伤; 首次咬中的猎物咬完补挂「噬心」。
scoreboard players set #xg_sh zx.meta 0
$scoreboard players set #xg_sm zx.meta $(same)
execute if score #xg_sm zx.meta matches 1 if entity @s[tag=zx.status.shixin] run scoreboard players set #xg_sh zx.meta 1

data modify storage zx:work a set value {target:"@s",type:"minecraft:player_attack",sm:1b}
$data modify storage zx:work a.num set value $(dmg)
$data modify storage zx:work a.s2_b_num set value $(s2_b_dmg)
function fallendream:lib/num/plain
execute if data storage zx:config damage_type run data modify storage zx:work a.type set from storage zx:config damage_type
execute if score #xg_sh zx.meta matches 1 run data modify storage zx:work a.type set value "fallendream:true_damage"
$data modify storage zx:work a.u0 set value $(u0)
$data modify storage zx:work a.u1 set value $(u1)
$data modify storage zx:work a.u2 set value $(u2)
$data modify storage zx:work a.u3 set value $(u3)
function fallendream:internal/attack/submit_extra
execute if score #xg_sh zx.meta matches 0 run function fallendream:tag/mark {target:"@s",mark:"shixin"}
particle minecraft:enchanted_hit ~ ~0.6 ~ 0.3 0.3 0.3 0.1 6 normal

execute if data storage zx:work xg{burst:1} run function fallendream:equipment/axe/xiugou/ol_burst with storage zx:work xg

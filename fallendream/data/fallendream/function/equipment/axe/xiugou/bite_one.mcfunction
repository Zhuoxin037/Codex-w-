# ============================================================
# fallendream:equipment/axe/xiugou/bite_one —— 对单个目标结算一口（宏）
# ------------------------------------------------------------
# 【执行者】被咬的目标
# 【宏参数】fallendream:work xg {dmg,u0,u1,u2,u3}
# 【投递】走 a.num → lib/num/plain → internal/damage/with_from，带攻击者归属
# 【sm:1b】"本次伤害来自召唤物" —— 超限·锈犬挂的 10 秒「被召唤物攻击 +30%」
#   只认带这个标记的伤害(判据在 internal/damage/one -> vuln_summon)。
# ============================================================
# 【噬心(2026-11-27 文案, 修订版)】
#   每只犬**首次咬中**的猎物附加「噬心」；之后**再次咬中这一只**、且它仍带「噬心」，
#   这一口才改真实伤害。
#   ★ 判据 = same(这一口和上一口是同一个生物, 指纹记在犬自己身上, 见 bite) **且** 带噬心。
#     之前写成"只要目标带噬心就真伤"是错的: 别人挂的噬心 / 第一口就带噬心的目标都会白拿真伤。
#   ★ 咬完若目标没有噬心就补挂 —— 噬心被别的武器消耗掉之后, 下一口能重新赚回来。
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

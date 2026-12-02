# 「再次使用主动 = 提前引爆」—— 先给核心打 zx.burial_early, explode 才分得清早爆 / 到期爆
#   ★ 文案: 只有**提前引爆**时才"使受到这次真实伤害的生物附加「噬心」";
#     到点自动引爆、目标死亡引爆都不给。标签由 explode 读走后立刻摘。
$execute as @e[tag=zx.burial_core,nbt={data:{owner:"$(owner)"}},distance=0..,limit=1] run tag @s add zx.burial_early
$execute as @e[tag=zx.burial_core,nbt={data:{owner:"$(owner)"}},distance=0..,limit=1] at @s run function fallendream:equipment/staff/star_burial/explode

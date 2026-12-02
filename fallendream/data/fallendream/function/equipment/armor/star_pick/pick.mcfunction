# 拾星 拾取（宏 $(u0..u3) = 玩家 UUID）  【执行者】玩家
# ★ 只认"自己名下"的星点：靠 marker data.u0..u3 与玩家完全相等。
# ★ 先给玩家打 zx.star_me 标签，再让星点(执行者变成 marker)按标签找回玩家 ——
#   marker 上写不了"谁在捡我"，只能用标签这条桥。
$execute as @e[tag=zx.star_p,nbt={data:{u0:$(u0),u1:$(u1),u2:$(u2),u3:$(u3)}},distance=..1.6,limit=1] at @s run function fallendream:equipment/armor/star_pick/pick_star

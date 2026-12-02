execute unless entity @s[tag=zx.status.yehuo] run data remove storage zx:work shot_hit
execute unless data storage zx:work shot_hit{id:"night_bind",paid:1b} run return 0
tag @e[type=#fallendream:cc_arrow,tag=zx.nb_arrow,distance=0..,limit=1] add zx.review_proc
data modify storage zx:work shot_stack append from storage zx:work shot_hit
data remove storage zx:work shot_hit
function fallendream:equipment/bow/night_bind/hit
data remove storage zx:work shot_stack[-1]
tag @e[tag=zx.nb_arrow,distance=0..] remove zx.nb_arrow
# 本箭碰过的生物（第一只 + 每次弹射）的标记也要收 —— 不收会一直挂在怪身上
tag @e[tag=zx.nb_seen,distance=0..24] remove zx.nb_seen

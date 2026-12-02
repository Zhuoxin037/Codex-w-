# 让拍 续命（宏 $(life)/(u0..u3)）  【执行者】被收回的追随者
$execute as @e[tag=zx.j_follower,tag=!zx.bon_self,nbt={data:{u0:$(u0),u1:$(u1),u2:$(u2),u3:$(u3)}},sort=random,limit=1] run tag @s add zx.bon_pick
# 选中那只 + 它 2 格内的衍生物（同主人）；选中那只 distance=0，一起吃到，不会重复加
$execute at @e[tag=zx.bon_pick,limit=1] as @e[tag=zx.j_follower,tag=!zx.bon_self,nbt={data:{u0:$(u0),u1:$(u1),u2:$(u2),u3:$(u3)}},distance=..2] run scoreboard players add @s zx.j_life $(life)
tag @e[tag=zx.bon_pick] remove zx.bon_pick

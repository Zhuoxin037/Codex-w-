# 拾星 旧星点自毁（宏 $(u0..u3) 主人 UUID, $(num) 伤害字符串）  【执行者】玩家
$execute as @e[tag=zx.star_p,nbt={data:{u0:$(u0),u1:$(u1),u2:$(u2),u3:$(u3)}}] at @s run function fallendream:equipment/armor/star_pick/pop_go

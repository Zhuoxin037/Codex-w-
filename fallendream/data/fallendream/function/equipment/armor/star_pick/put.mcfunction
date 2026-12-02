# 拾星 落一个「星点」(宏 $(u0..u3) 主人 UUID)  【执行者】玩家, 执行位置 = 落点
$summon minecraft:marker ~ ~ ~ {Tags:["zx.star_p"],data:{u0:$(u0),u1:$(u1),u2:$(u2),u3:$(u3)}}
# ★ 2026-12-02: marker 本身完全不可见（原来只放 6 个粒子就没了，玩家根本找不到）。
#   再挂一个 item_display 当"星体"——静态渲染，不依赖 tick；billboard:center 始终正面朝玩家。
summon minecraft:item_display ~ ~0.45 ~ {Tags:["zx.star_v"],Glowing:1b,billboard:"center",item:{id:"minecraft:nether_star",count:1},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f]}}
execute at @s run particle minecraft:end_rod ~ ~1 ~ 0.3 0.3 0.3 0.02 8 normal

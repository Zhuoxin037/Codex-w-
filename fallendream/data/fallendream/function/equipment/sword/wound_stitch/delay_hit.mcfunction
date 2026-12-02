$execute unless entity @e[type=!minecraft:player,distance=0..,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},limit=1] run return 0
data modify storage zx:work a set from entity @s data
$data modify storage zx:work a.target set value "@e[type=!minecraft:player,distance=0..,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},limit=1]"
function fallendream:lib/num/plain
# 施放时不高于半血: 这一段真伤里"最先命中的"那只附「噬心」
#   ★ 排在 submit_extra **之前** —— 真伤可能当场打死, 死了 tag/mark 就挂不上了。
$execute if data entity @s data{shixin:1b} run function fallendream:tag/mark {target:"@e[type=!minecraft:player,distance=0..,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},limit=1]",mark:"shixin"}
function fallendream:internal/attack/submit_extra

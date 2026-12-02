$execute unless entity @e[type=!#fallendream:no_damage,distance=0..,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},limit=1] run return 0
data modify storage zx:work a set from entity @s data
$data modify storage zx:work a.target set value "@e[type=!#fallendream:no_damage,distance=0..,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},limit=1]"
function fallendream:lib/num/plain
function fallendream:internal/attack/submit_extra

# 超限·裂契第二段: 打完补一层「侵蚀」
$execute if data entity @s data{cr2:1b} as @e[type=!#fallendream:no_damage,distance=0..,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},limit=1] at @s run function fallendream:profession/twin/erode

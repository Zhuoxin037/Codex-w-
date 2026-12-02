# 注册吸收上限和原版效果时长。
$attribute @s minecraft:max_absorption modifier add fallendream:thp_cap $(mod) add_value
$effect give @s minecraft:absorption $(seconds) $(amp) true
tag @s add zx.thp_on

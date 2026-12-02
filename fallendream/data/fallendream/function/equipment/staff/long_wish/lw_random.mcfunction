# 长愿 主动追加: 给"另一个仍带该标签的生物"随机附一个通用标签。
# @s = 选中的 zx.lw_have 生物。随机源用 #now manacore.meta 对 5 取模
# (触发时刻在变, 等价随机; 不在宏里拼标签名, 避免整函数作废)。
scoreboard players operation #lw_rnd zx.meta = #now manacore.meta
scoreboard players operation #lw_rnd zx.meta %= #5 zx.meta
execute if score #lw_rnd zx.meta matches 0 run function fallendream:tag/mark_one {mark:"yuanhai"}
execute if score #lw_rnd zx.meta matches 1 run function fallendream:tag/mark_one {mark:"liuhuo"}
execute if score #lw_rnd zx.meta matches 2 run function fallendream:tag/mark_one {mark:"yehuo"}
execute if score #lw_rnd zx.meta matches 3 run function fallendream:tag/mark_one {mark:"shixin"}
execute if score #lw_rnd zx.meta matches 4 run function fallendream:tag/mark_one {mark:"dream"}

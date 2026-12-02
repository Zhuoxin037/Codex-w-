execute unless score @s zx.job matches 1 run return 0
function fallendream:profession/mage/tally
function fallendream:equipment/armor/eagle_hat/orb_before
execute if score #jorbs zx.meta < #jcap zx.meta run scoreboard players add @s zx.j_orb 1
function fallendream:equipment/armor/eagle_hat/orb_after

# 拾星(2026-12-02): 法球已经满了还继续获得 -> 换一个「星点」。
#   ★ 判的是 tally 之后的 #jorbs（加球之前的值）—— 正好是"满后再获得"那一支。
execute if score #jorbs zx.meta >= #jcap zx.meta if items entity @s armor.feet *[custom_data~{zx:["star_pick"]}] run function fallendream:equipment/armor/star_pick/spawn

execute if score @s zx.job matches 1 if items entity @s armor.chest *[custom_data~{zx:["empty_case"]}] run execute if score @s zx.j_orb matches 1.. if score @s zx.b22_empty matches 1 run function fallendream:batch22/empty_case/exit

# 把刚被消耗的标签附着到选中的目标(同一标签本次消耗只转移一次)。
# zx.lw_dest 由 on_consume 选好; mark 从 mc 读, 不靠宏参数, 避免重复展开。
data modify storage zx:work ic set value {target:"@e[tag=zx.lw_dest,limit=1]",mark:""}
data modify storage zx:work ic.mark set from storage zx:work mc.mark
function fallendream:tag/mark with storage zx:work ic
# 用户 2026-12-02 定稿: 普攻命中标记的优先目标承接标签时, 领域主人恢复 2% 最大生命。
execute if entity @e[tag=zx.lw_dest,limit=1,tag=zx.lw_prio] run function fallendream:equipment/staff/long_wish/lw_heal

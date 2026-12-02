# 神裁 领域额外伤害第二下: 只给同时带两种效果的 zx.vd_extra 目标。
# @s = 领域 marker(由 field_tick 调用), zx:work a 已装好 extra 伤害字符串。
data modify storage zx:work a.target set value "@e[tag=zx.vd_extra,scores={zx.vd_ne=2},distance=..3]"
function fallendream:internal/attack/submit_dot

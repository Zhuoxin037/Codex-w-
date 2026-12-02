# 幻象 主动: 「有生物处于侵蚀丢失仇恨状态」-> 本技能持续时间延长 1 秒
# 【用户 2026-12-02 定稿】每次施放只延长一次。路径伤害是逐刻结算的，
#   若按刻触发会无限续期，故用标签做一次性闸门。
execute if entity @s[tag=zx.il_ext] run return 0
tag @s add zx.il_ext
scoreboard players add @s zx.j_il_t 20
scoreboard players add @s zx.j_il_end 20

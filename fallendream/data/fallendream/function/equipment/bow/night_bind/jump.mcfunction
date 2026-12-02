# Exact previously settled extra-skill amount × 60%; no fresh attack-stat calculation.
# 执行者 = 被弹到的那一只（hit 第 12 行 `as @e[…]` 切过来的）
function fallendream:internal/bow/payload
data modify storage zx:work a.fixed set value 1b
function fallendream:internal/attack/submit_extra
execute at @s run particle minecraft:soul ~ ~1 ~ 0.3 0.4 0.3 0.01 6 normal

# ---------------------------------------------------------------------------
# 【夜火 · 二段弹射】（2026-11-27 联动稿）
#   原文："若弹射命中的生物也附有「夜火」，且其 6 格内还有**本箭未命中**的敌对生物，
#          则消耗它的「夜火」，使箭矢再弹向其中最近的一个，伤害与第一次弹射相同。"
#   ★ "本箭未命中"靠 zx.nb_seen：hit 给第一只挂、这里给每一只被弹到的挂，
#     选择器一律 `tag=!zx.nb_seen` —— 否则箭会在 A↔B 之间来回弹到递归上限。
#   ★ 伤害与第一次弹射相同 = 不重算，栈顶 shot_stack[-1].damage 就是那个 60%，
#     所以直接递归调本函数（jump 的数是从栈里读的，不是重新算的）。
#   ★ 先判"6 格内还有人"再消耗夜火 —— 文案把"且其 6 格内还有…"写在消耗前面。
#   ★ 每弹一次消耗一个夜火，深度受夜火数量限制（正常 1~3 层），不会爆栈。
# ---------------------------------------------------------------------------
tag @s add zx.nb_seen
execute unless entity @s[tag=zx.status.yehuo] run return 0
execute unless entity @e[type=#fallendream:hostile,tag=!zx.nb_seen,distance=0.1..6] run return 0
function fallendream:tag/unmark {target:"@s",mark:"yehuo"}
execute at @s as @e[type=#fallendream:hostile,tag=!zx.nb_seen,distance=0.1..6,sort=nearest,limit=1] run function fallendream:equipment/bow/night_bind/jump

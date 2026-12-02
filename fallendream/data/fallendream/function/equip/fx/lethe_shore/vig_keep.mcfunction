# ============================================================
# fallendream:equip/fx/lethe_shore/vig_keep —— 每刻把屏罩贴回眼前
# ------------------------------------------------------------
# 【谁调用它】core/tick: execute as @a[tag=zx.lethe] at @s anchored eyes run ...
# 【为什么每刻要挪】屏罩是世界里的实体, 不跟人走; 朝向由 billboard:"center" 每帧
#   自动对着镜头, 这里只负责把"位置"钉在眼睛前方 0.5 格。
# 【★ 为什么拆成两条 tp ★】
#   ② 用本地坐标 `^ ^ ^0.5` 推出去, 而 `/tp` 的 `^` 到底按"执行者"还是"被传送者"
#   的朝向算, 两版行为说不清(本包 tag/icon 是 spawn 时定死朝向, 没有先例)。
#   屏罩是每刻都在跑的: 一旦按"被传送者"算, 玩家一转头它就斜着飘走。
#   ⇒ ① 先把朝向和位置一起同步到眼睛(此时执行者与被传送者朝向完全一致),
#     ② 再推 0.5 格 —— 无论哪种解释, 结果都一样。多一条 tp 的开销可以忽略。
# 【丢了就补】reload / 被清掉 / 换维度后实体不在了 ⇒ 现补一个, 别让残念期间空着。
# ============================================================

# ① 位置 = 眼睛, 朝向 = 玩家视线
tp @e[type=minecraft:text_display,tag=zx.lt_vig,distance=..2,sort=nearest,limit=1] ~ ~ ~ ~ ~

# ② 沿视线推到眼前 0.5 格
tp @e[type=minecraft:text_display,tag=zx.lt_vig,distance=..2,sort=nearest,limit=1] ^ ^ ^0.5

# ③ 不在 -> 补一个
execute unless entity @e[type=minecraft:text_display,tag=zx.lt_vig,distance=..2] run function fallendream:equip/fx/lethe_shore/vig_on

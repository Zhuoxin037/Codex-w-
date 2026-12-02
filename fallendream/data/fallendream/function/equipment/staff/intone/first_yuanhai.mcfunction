# ============================================================
# fallendream:equipment/staff/intone/first_yuanhai —— 引声(原版档)：本轮最先受伤的那只附加「渊海」
# ------------------------------------------------------------
# 【执行者】施法者(玩家)
# 【文案(2026-11-27)】"使自身所有「追随者」触发一次被动，并使本轮最先受到其伤害的生物附加「渊海」。"
# 【"最先"怎么定】pulse 是逐个追随者跑的, 第一次跑的时候把"那只追随者打到的最近一个"
#   打上 zx.in_first_v 并把施法者的 zx.in_first 置 1 —— 之后所有 pulse 都不再抢。
#   这就是"本轮第一个被追随者打到"的可实现口径(不记录精确时序, 只认第一只被点名的)。
# ============================================================

execute unless entity @e[tag=zx.in_first_v,distance=0..,limit=1] run return 0
data modify storage zx:work ic set value {target:"@e[tag=zx.in_first_v,distance=0..]",mark:"yuanhai"}
function fallendream:tag/mark with storage zx:work ic
tag @e[tag=zx.in_first_v,distance=0..] remove zx.in_first_v

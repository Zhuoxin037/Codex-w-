# ============================================================
# fallendream:equipment/sword/aftersound/second_form1 —— 超限·余响: 窗口内每 2 秒补一个 1 秒阵
# ------------------------------------------------------------
# 【节拍】zx.as_f2 = 下一次允许补阵的绝对刻(now + 40)。second 每秒跑一次,
#   所以实际节拍是"每 2 秒一次"的离散近似 —— 与原文"每 2 秒"一致。
# ============================================================

function fallendream:equipment/sword/aftersound/form1
scoreboard players operation @s zx.as_f2 = #now manacore.meta
scoreboard players add @s zx.as_f2 40

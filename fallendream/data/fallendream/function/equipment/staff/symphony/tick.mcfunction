# ============================================================
# fallendream:equipment/staff/symphony/tick —— 交响: 8 拍的节拍器(每刻)
# ------------------------------------------------------------
# 【谁调用它】core/tick 的一行: `execute as @a[scores={zx.sym_on=1}] at @s run …`
#   只有正在演奏的玩家才会进这个函数, 其他人零开销。
# 【它只做两件事】
#   ① 进拍的那一瞬(相位 = 0): 报拍号 + 一声敲击 —— 这是玩家对时的**唯一依据**,
#      没有它就只能凭感觉踩 2 秒的拍子;
#   ② 8 拍走完(已过刻数 > 320): 交给 symphony/finish 收尾。
#   ★ 判定不在这里 —— 命中/出手那一下自己拿 #now 算相位(见 symphony/play),
#     所以本文件晚一拍、被时停、玩家切维度都不影响判定结果。
# 【为什么不存倒计时】存"起手刻 + #now 减"是零维护的: 没有每刻 -1 要维护,
#   也不会因为某刻没跑到而整体偏移(RULES: 倒计时式计时器一漏就永久歪)。
# ============================================================

# ① 已过刻数
scoreboard players operation #sym_el zx.meta = #now manacore.meta
scoreboard players operation #sym_el zx.meta -= @s zx.sym_t0

# ①.5 起手那一 tick(已过 0 刻)什么都不做 —— 否则会冒出一个"第 0 拍"
execute if score #sym_el zx.meta matches ..0 run return 0

# ② 8 拍走完 -> 收尾。★ 判 `<` 之后留 1 刻: 第 8 拍正好落在 320 刻,
#   收尾放到 321 刻才不会把第 8 拍的报拍/音效吞掉。
execute if score #sym_el zx.meta > #sym_len zx.meta run function fallendream:equipment/staff/symphony/finish
execute if score #sym_el zx.meta > #sym_len zx.meta run return 0

# ③ 只在这一拍的**第一刻**动手(相位 0); 其余 39 刻直接返回
scoreboard players operation #sym_ph zx.meta = #sym_el zx.meta
scoreboard players operation #sym_ph zx.meta %= #sym_beat zx.meta
execute unless score #sym_ph zx.meta matches 0 run return 0

# ④ 拍号 = 已过刻数 / 40(第 1 拍 = 40 刻 = 2 秒, 第 8 拍 = 320 刻 = 16 秒)
scoreboard players operation #sym_bn zx.meta = #sym_el zx.meta
scoreboard players operation #sym_bn zx.meta /= #sym_beat zx.meta

# ⑤ 报拍号 + 敲一下
title @s actionbar [{"text":"第 ","color":"gold"},{"score":{"name":"#sym_bn","objective":"zx.meta"},"color":"gold"},{"text":" 拍　/ 8","color":"gold"}]
playsound minecraft:block.note_block.hat player @s ~ ~ ~ 0.7 1.6
execute at @s run particle minecraft:note ~ ~1.5 ~ 0.3 0.3 0.3 0.05 5 normal

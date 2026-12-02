# ============================================================
# fallendream:equipment/axe/grave_tablet/fan_push —— 把目标推向裂口中点 1 格
# ------------------------------------------------------------
# 【执行者】被扇形打中的那只生物。中点 = zx.gt_mid marker（施法者视线正前方 2 格）。
# 【为什么用 tp 不用 Motion】Motion 只能写死数值，写不出"朝向某一点"。
# 【★ 撞墙就不推 ★】目标点不是可替换方块时整条不执行，免得把生物塞进方块。
# ============================================================
execute if entity @e[tag=zx.gt_mid,limit=1] run execute at @s facing entity @e[tag=zx.gt_mid,limit=1] feet positioned ^ ^ ^1 if block ~ ~ ~ #minecraft:replaceable run tp @s ~ ~ ~

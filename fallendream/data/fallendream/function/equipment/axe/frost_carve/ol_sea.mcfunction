# ============================================================
# fallendream:equipment/axe/frost_carve/ol_sea —— 剜霜: 给"未冻的那拨"附「渊海」
# ------------------------------------------------------------
# 【谁调用它】apply ④.5(仅当本次**同时**命中已冻与未冻两拨)
# 【执行者】施法者   【位置】他身上
# 【文案(基础)】"若同时命中已冰冻和未冰冻的生物，则使最近的未冰冻受击者附加「渊海」。"
# 【文案(超限)】"若同时命中已冰冻和未冰冻的生物，则使未冰冻受击者附加「渊海」。"
# 【★ 分档读 zx:work frc.ol ★】apply 中间会调 api/damage, 那条链的 hook 会动
#   # 字头假玩家, 所以超限标记只认 cast ⑦.5 写进 storage 的那份。
# 【★ 只碰 zx.frc_cold ★】"未冰冻受击者"就是这一拨; 已冻的那拨马上要被解冻,
#   不给它们挂(否则"解冻 + 渊海"同时在身, 文案没这个意思)。
# ============================================================

execute unless data storage zx:work frc{ol:1} at @s run function fallendream:tag/mark {target:"@e[tag=zx.frc_cold,distance=0..,sort=nearest,limit=1]",mark:"yuanhai"}
execute if data storage zx:work frc{ol:1} at @s run function fallendream:tag/mark {target:"@e[tag=zx.frc_cold,distance=0..]",mark:"yuanhai"}

execute at @e[tag=zx.frc_cold,distance=0..] run particle minecraft:nautilus ~ ~1 ~ 0.4 0.5 0.4 0.02 10 normal

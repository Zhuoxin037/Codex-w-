# 【连接】单个生物过线结算。执行者 = 被连线碰到的生物（苦力怕等）。
# ------------------------------------------------------------
# ★ 2026-12-02 重写 ★ 旧版把 UUID 四个整数用宏拼进
#   `data modify storage ... append value {id:[I;$(u0),...]}`,
#   探针证明 contact 跑了 676 次, 本函数 s1~s6 一个锚点都没写进去 ——
#   第一行宏一执行就整函数静默中止, 所以"能看到粒子但一点伤害没有"。
#   现在去掉这条宏链: 冷却记在生物自己的计分项上(绝对到期刻, 不需要每刻递减),
#   "上一刻碰过"用实体标签, 伤害与回魔都走前置包已验证的 UUID 接口。
# ============================================================
scoreboard players set #lnk_s122 zx.meta 1

# 同一生物贴着线不走时, 只在第一次碰线结算一次（下一拍由 ray 重打标签）
execute if entity @s[tag=zx.b22_prev] run return 0
scoreboard players set #lnk_s222 zx.meta 1

# 每个生物 2 秒 = 40 刻冷却。存绝对到期刻, 不写每刻递减, 省掉 tick 驱动。
execute if score @s zx.b22_cd > #now manacore.meta run return 0
scoreboard players set #lnk_s322 zx.meta 1
scoreboard players operation #b22_until zx.meta = #now manacore.meta
scoreboard players add #b22_until zx.meta 40
scoreboard players operation @s zx.b22_cd = #b22_until zx.meta
scoreboard players set #lnk_s422 zx.meta 1

# 伤害 = 施法者最大魔力 ×0.02。from 由 uuid 自动定位玩家, 击杀归属正常。
data modify storage manacore:in arg set value {uuid:"",target:"@s",type:"fallendream:skill",max_mana_mul:0.02}
data modify storage manacore:in arg.uuid set from storage zx:b22 beam.owner
scoreboard players set #lnk_s522 zx.meta 1
function manacore:api/damage/deal
scoreboard players set #lnk_s622 zx.meta 1

# 自身恢复 8 魔力（同样按 uuid 记账, 不依赖当前执行者）
data modify storage manacore:in arg set value {uuid:"",value:8.0}
data modify storage manacore:in arg.uuid set from storage zx:b22 beam.owner
function manacore:api/mana/add
scoreboard players add #lnk_hit22 zx.meta 1

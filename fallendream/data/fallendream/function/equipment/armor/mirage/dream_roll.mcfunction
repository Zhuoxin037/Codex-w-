# ============================================================
# fallendream:equipment/armor/mirage/dream_roll —— 25% 附加白昼梦 + 无条件时停连锁
# ------------------------------------------------------------
# 【执行者】刚刚被打的那只生物
# 【用户 2026-12-02 定稿】"自身攻击生物后有 25% 的概率会对其附加「白昼梦」效果。
#   当附带「白昼梦」的生物受到伤害后则时停 1 秒，之后自身基础攻击力 +2%，持续 8 秒。"
#   ⇒ ① 附加概率 20% → **25%**（%=4）
#     ② 时停**不再掷概率**（旧版是第二个 20%，现在无条件）
#     ③ 时停之后给施加者挂「基础攻击力 +2%，8 秒」（刷新式，不叠层）
# 【随机源】lib/rnd（全局 LCG），和坐标/攻击节奏脱钩。
# 【时停之后】由 #fallendream:event/timestop_end 接住打真伤，见 ts_end。
# ============================================================

# ① 掷一次: 0..3 —— 25% 附加「白昼梦」
function fallendream:lib/rnd
scoreboard players operation #mr_r zx.meta = #rnd zx.meta
scoreboard players operation #mr_r zx.meta %= #4 zx.meta

# ② 命中 0 -> 附加「白昼梦」(五状态图标系统的 "dream", 公共接口)
$execute if score #mr_r zx.meta matches 0 run data modify storage zx:work ic set value {target:"@s",mark:"dream",u0:$(u0),u1:$(u1),u2:$(u2),u3:$(u3)}
execute if score #mr_r zx.meta matches 0 run function fallendream:tag/mark_owned with storage zx:work ic

# ③ 没带白昼梦（这一下没中、以前也没有）-> 到此为止
execute unless entity @s[tag=zx.status.dream] run return 0

# ④ 无条件时停 1 秒
data modify storage zx:work fz set value {target:"@s",ticks:20}
function fallendream:lib/timestop with storage zx:work fz

# ⑤ "之后自身基础攻击力 +2%，持续 8 秒" —— 施加者是 $(u0..u3) 那位玩家
$data modify storage zx:work fb set value {u0:$(u0),u1:$(u1),u2:$(u2),u3:$(u3)}
function fallendream:lib/find_by with storage zx:work fb
execute as @a[tag=zx.mc_by,limit=1] run function fallendream:equipment/armor/mirage/pct_up
tag @a remove zx.mc_by

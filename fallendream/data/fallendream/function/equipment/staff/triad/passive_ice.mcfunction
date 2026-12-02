# ============================================================
# fallendream:equipment/staff/triad/passive_ice —— 冰斧被动: 概率冰冻 1 秒
# ------------------------------------------------------------
# 【文案】「很冰的斧」每次攻击生物后都有 20% 的概率使其冰冻 1 秒;
#   强化中概率提升至 60%。
# 【概率】lib/rnd → %= #100: 普通取 ..19(20%), 强化取 ..59(60%)。
#   一次只掷一次骰 —— "先掷普通再看强化"会掷两次, 概率就变成条件概率了。
# 【冰冻】走现成的 lib/freeze(宏 {target, ticks}); 1 秒 = 20 tick。
#   它会自己续冻、到点自己解, 本文件不管生命周期。
# ============================================================

function fallendream:lib/rnd
scoreboard players operation #tri_r zx.meta = #rnd zx.meta
scoreboard players operation #tri_r zx.meta %= #100 zx.meta

# 普通 20%
execute if data storage zx:work tri{strong:0b} if score #tri_r zx.meta matches ..19 run data modify storage zx:work fz set value {target:"@e[tag=zx.ball_hit]",ticks:20}
execute if data storage zx:work tri{strong:0b} if score #tri_r zx.meta matches ..19 run function fallendream:lib/freeze with storage zx:work fz

# 强化 60%: 先按"此刻有没有渊海"定冰冻时长, 再冻, 最后才挂渊海
#   ★ 顺序死规矩: 若先挂渊海再判时长, 自己挂的那层会被当成"已有" ⇒ 永远 2 秒。
#   ★ 文案(2026-11-27): "冰冻时也将使对应生物附加「渊海」。若其已有「渊海」则冰冻时间提升至 2 秒。"
execute if data storage zx:work tri{strong:1b} if score #tri_r zx.meta matches ..59 run data modify storage zx:work fz set value {target:"@e[tag=zx.ball_hit]",ticks:20}
execute if data storage zx:work tri{strong:1b} if score #tri_r zx.meta matches ..59 if entity @e[tag=zx.ball_hit,tag=zx.status.yuanhai] run data modify storage zx:work fz.ticks set value 40
execute if data storage zx:work tri{strong:1b} if score #tri_r zx.meta matches ..59 run function fallendream:lib/freeze with storage zx:work fz
execute if data storage zx:work tri{strong:1b} if score #tri_r zx.meta matches ..59 run function fallendream:tag/mark {target:"@e[tag=zx.ball_hit]",mark:"yuanhai"}

# 命中表现: 结霜
execute as @e[tag=zx.ball_hit] at @s run particle minecraft:snowflake ~ ~1 ~ 0.3 0.5 0.3 0.02 8 normal

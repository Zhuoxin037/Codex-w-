# ============================================================
# fallendream:profession/twin/reflect —— 共感：本我者受伤后的反击（3/5 只）
# ------------------------------------------------------------
# 【谁调用它】twin/hurt（本我者直接挨打）、twin/body_tick（同生体挨打传导）
# 【执行者】本我者玩家; #jem_got = 本次所受伤害（毫点）
# 【★ 名单要先冻结(2026-11-27) ★】共感新条款"反击命中附有「噬心」的生物则回血"
#   要求"判的这批"就是"打的这批"。带 limit 的选择器若现挑两次, 语义会跑偏
#   （`@e[…,tag=zx.status.shixin,limit=3]` = 最近 3 个带噬心的, 不是"最近 3 个里有人带"）。
#   所以先按同一套条件圈进 zx.j_ref, reflect3/5 改成打这个标签。
# ============================================================

function fallendream:lib/uuid
function fallendream:equipment/sword/empathy/is_ol

scoreboard players operation #jem_dealt zx.meta = #jem_got zx.meta
scoreboard players operation #jem_dealt zx.meta /= #j2 zx.meta
# 窗口内: 原版 250%(= ×5/2) / 超限 280%(= ×28/10)
execute if score @s zx.j_empath matches 1.. if score #em_ol zx.meta matches 0 run scoreboard players operation #jem_dealt zx.meta = #jem_got zx.meta
execute if score @s zx.j_empath matches 1.. if score #em_ol zx.meta matches 0 run scoreboard players operation #jem_dealt zx.meta *= #j5 zx.meta
execute if score @s zx.j_empath matches 1.. if score #em_ol zx.meta matches 0 run scoreboard players operation #jem_dealt zx.meta /= #j2 zx.meta
execute if score @s zx.j_empath matches 1.. if score #em_ol zx.meta matches 1 run scoreboard players operation #jem_dealt zx.meta = #jem_got zx.meta
execute if score @s zx.j_empath matches 1.. if score #em_ol zx.meta matches 1 run scoreboard players operation #jem_dealt zx.meta *= #j28 zx.meta
execute if score @s zx.j_empath matches 1.. if score #em_ol zx.meta matches 1 run scoreboard players operation #jem_dealt zx.meta /= #j10 zx.meta
execute store result storage manacore:out r.damage double .001 run scoreboard players get #jem_dealt zx.meta

# ① 冻结本轮反击的受害名单（与 reflect3/5 的 limit 同档：常态 3 只 / 主动窗口 5 只）
tag @e[tag=zx.j_ref,distance=0..] remove zx.j_ref
# 半径: 原版 5 格 / 超限 6 格; 目标: 窗口内 原版 5 只 / 超限 8 只
execute if score @s zx.j_empath matches 1.. if score #em_ol zx.meta matches 0 at @s run tag @e[type=!#fallendream:no_damage,tag=!zx.j_anchor,tag=!zx.j_shadow,distance=..5,sort=nearest,limit=5] add zx.j_ref
execute if score @s zx.j_empath matches 1.. if score #em_ol zx.meta matches 1 at @s run tag @e[type=!#fallendream:no_damage,tag=!zx.j_anchor,tag=!zx.j_shadow,distance=..6,sort=nearest,limit=8] add zx.j_ref
execute unless score @s zx.j_empath matches 1.. if score #em_ol zx.meta matches 0 at @s run tag @e[type=!#fallendream:no_damage,tag=!zx.j_anchor,tag=!zx.j_shadow,distance=..5,sort=nearest,limit=3] add zx.j_ref
execute unless score @s zx.j_empath matches 1.. if score #em_ol zx.meta matches 1 at @s run tag @e[type=!#fallendream:no_damage,tag=!zx.j_anchor,tag=!zx.j_shadow,distance=..6,sort=nearest,limit=3] add zx.j_ref

# 超限: 被这一轮反击打到的都附 10 秒「感官」
execute if score #em_ol zx.meta matches 1 run function fallendream:equipment/sword/empathy/sense/apply
execute unless score @s zx.j_empath matches 1.. run function fallendream:profession/twin/reflect3
execute if score @s zx.j_empath matches 1.. run function fallendream:profession/twin/reflect5

# ② 共感：这批里只要有带「噬心」的，就为本我者恢复本次所受伤害的 10%
#    ★ 判据用冻结标签, 不看"打完之后谁还活着" —— 反击伤害本身可能把噬心消掉。
execute if entity @e[tag=zx.j_ref,tag=zx.status.shixin,distance=0..,limit=1] if score #jem_got zx.meta matches 1.. run function fallendream:profession/twin/empathy_heal
tag @e[tag=zx.j_ref,distance=0..] remove zx.j_ref

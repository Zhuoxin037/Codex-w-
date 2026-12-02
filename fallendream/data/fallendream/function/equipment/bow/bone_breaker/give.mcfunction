# ============================================================
# fallendream:equipment/bow/bone_breaker/give —— 给一件「碎骨」（罕见 · 弩）
# ------------------------------------------------------------
# 【custom_data】"bone_breaker" -> 装备 id; 判定一律写 custom_data~{zx:["bone_breaker"]}
# 【触发】"每次射击" ⇒ 走射击类进度（弩无右键主动，本包口径）。
#   ★ 本件**只出 give，未接技能**：shot / 实体 / 伤害都还没做。
# 【★ 实装时必读的两个坑 ★】
#   ① 「刀刃每刻碰到生物造成伤害」= 每刻一次判定 × 3 把刀 × 8 秒(160 刻) = 480 次机会，
#      而原版 /damage 会被**无敌帧**吞掉绝大部分 ⇒ 必须改成"每 N 刻结算一次"
#      （包内既有口径：同一目标连击错开 10 tick，见引雷针 K9），否则伤害几乎全丢。
#   ② "跟着准星移动" ⇒ 每刻重刷 `at @s` + 朝向走 facing/^ 坐标，别读 Pos（卡顿坑 1）。
# 【外观】2026-10-27 已接入：item_model="fallendream:crossbow_bone_breaker"（6 态）。
# ============================================================
give @s crossbow[item_model="fallendream:crossbow_bone_breaker",item_name={text:"碎骨",bold:true,color:white},lore=[{"text":"异器 · 弩 · 通用","color":"gray","bold":true,"italic":false},{"text":" ","italic":false},{"text":"✦ 主动技能","color":"gold","bold":true,"italic":false},{"text":"","italic":false,"extra":[{"text":"魔力 ","color":"gray"},{"text":"60","color":"aqua"}]},{"text":" ","italic":false},{"text":"每次射击若场上没有“碎刀”，则召唤“","color":"gray","italic":false},{"text":"碎刀”。","color":"gray","italic":false},{"text":" ","italic":false},{"text":"✦ 碎刀","color":"gold","bold":true,"italic":false},{"text":"“碎刀”由 3 把旋转的刀刃组成，跟随自","color":"gray","italic":false},{"text":"身准星移动，持续 8 秒。刀刃每刻碰到生","color":"gray","italic":false},{"text":"物时造成自身基础攻击力 ×0.3 的伤害。","color":"gray","italic":false},{"text":"每次召唤中，首次连续命中同一生物 3 次","color":"gray","italic":false},{"text":"时，使其附加「噬心」。","color":"gray","italic":false}],unbreakable={},custom_data={zx:["bone_breaker","bow"],rarity:"t2",tags:["summon","base_atk","cur_mana"]},tooltip_display={hidden_components:["unbreakable"]}]

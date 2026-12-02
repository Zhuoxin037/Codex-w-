# ============================================================
# fallendream:equipment/staff/bent_ray/give —— 给一件「折径」（史诗 · 法杖）
# ------------------------------------------------------------
# 【custom_data】
#   "bent_ray" -> 装备 id, 进度 / 被动判定靠它认人
#   ★ 判定一律写成 custom_data~{zx:["bent_ray"]}(部分匹配 + 独有标记)
#   ★ 语义标签 = custom_data.tags(批 A; 词表/逐件表见 .workbuddy/_tags_data.py)
# 【描述构成】✦ 普攻 ｜ ✦ 折光 ｜ ✦ 主动技能
# 【底材】recovery_compass（史诗 = diamond）
#
# 【这个文件是生成的】改描述请改 .workbuddy/_new42_lore.py、改标签请改
#   .workbuddy/_tags_data.py，然后重跑本生成器 + `python .workbuddy/lore_fmt.py --write`。
# 【外观】批 16（2026-10-18）补齐：item_model 指向 fallendream:bent_ray
#   （贴图源 _gen_late_icons.py，接线 _gen_late_rp.py）。
# ============================================================
give @s recovery_compass[max_stack_size=1,item_name={text:"折径",bold:true,color:light_purple},lore=[{"text":"精器 · 法杖 · 通用","color":"aqua","bold":true,"italic":false},{"text":" ","italic":false},{"text":"✦ 普攻","color":"gold","bold":true,"italic":false},{"text":"","italic":false,"extra":[{"text":"魔力 ","color":"gray"},{"text":"60","color":"aqua"},{"text":"   ·   ","color":"dark_gray"},{"text":"伤害 ","color":"gray"},{"text":"8","color":"yellow"}]},{"text":" ","italic":false},{"text":"✦ 折光","color":"gold","bold":true,"italic":false},{"text":"每次普攻命中后使其附加「折光」。","color":"gray","italic":false},{"text":" ","italic":false},{"text":"✦ 主动技能","color":"gold","bold":true,"italic":false},{"text":"","italic":false,"extra":[{"text":"魔力 ","color":"gray"},{"text":"250","color":"aqua"},{"text":"   ·   ","color":"dark_gray"},{"text":"冷却 ","color":"gray"},{"text":"30 秒","color":"yellow"}]},{"text":" ","italic":false},{"text":"向自身 8 格内最近的生物射出光束，造成","color":"gray","italic":false},{"text":"自身最大魔力值 ×0.04 + 8 点伤害。若受","color":"gray","italic":false},{"text":"击者 5 格内有附有「折光」的生物，光束","color":"gray","italic":false},{"text":"会继续射向其中最近的一个，并消除新目","color":"gray","italic":false},{"text":"标的「折光」。若前一目标带有「流火」，","color":"gray","italic":false},{"text":"则使这次跳转命中的目标也附加「流火」。","color":"gray","italic":false},{"text":"每次跳转使伤害提高 20%（独立乘区，不","color":"gray","italic":false},{"text":"包含固定伤害），最多重复 6 次。","color":"gray","italic":false}],unbreakable={},custom_data={zx:["bent_ray","staff","itemreplace"],rarity:"t3",skill:"fallendream:bent_ray",tags:["max_mana","flat","indep_mul","apply","consume"]},consumable={animation:"none",consume_seconds:0,has_consume_particles:false,sound:"block.bamboo_wood_button.click_off"},tooltip_display={hidden_components:["unbreakable"]},item_model="fallendream:bent_ray"]

# ============================================================
# fallendream:equipment/staff/polarized_light/give —— 给一件「偏振光」（法杖）
# ------------------------------------------------------------
# 【custom_data】
#   "polarized_light" -> 装备 id, 进度 / 被动判定靠它认人
#   ★ 判定一律写成 custom_data~{zx:["polarized_light"]}(部分匹配 + 独有标记)
#   ★ 语义标签 = custom_data.tags(批 A; 词表/逐件表见 .workbuddy/_tags_data.py)
# 【数值要和 cast 对上】普攻 魔力 10 / 伤害 6; 技能 魔力 80 / 冷却 20 秒 / 持续 5 秒。
# 【"持续发射一道光线"】是表现层(粒子/端点连线), 伤害走每秒一次的检测。
# 【模型】2026-10-10 用户批准独立16×16法杖贴图，绑定完整版资源包。
#
# 【这个文件是生成的】改描述/数值请改 .workbuddy/_gen_batch5.py 再重跑,
#   然后跑 `python .workbuddy/lore_fmt.py --write` 让规范器重新折行。
# ============================================================
give @s recovery_compass[item_model="fallendream:polarized_light",max_stack_size=1,item_name={text:"偏振光",bold:true,color:white},lore=[{"text":"异器 · 法杖 · 通用","color":"gray","bold":true,"italic":false},{"text":" ","italic":false},{"text":"✦ 普攻","color":"gold","bold":true,"italic":false},{"text":"","italic":false,"extra":[{"text":"魔力 ","color":"gray"},{"text":"10","color":"aqua"},{"text":"   ·   ","color":"dark_gray"},{"text":"伤害 ","color":"gray"},{"text":"6","color":"yellow"}]},{"text":" ","italic":false},{"text":"✦ 主动技能","color":"gold","bold":true,"italic":false},{"text":"","italic":false,"extra":[{"text":"魔力 ","color":"gray"},{"text":"80","color":"aqua"},{"text":"   ·   ","color":"dark_gray"},{"text":"冷却 ","color":"gray"},{"text":"20 秒","color":"yellow"}]},{"text":" ","italic":false},{"text":"召唤一个术阵并发射一道持续 5 秒的光束。","color":"gray","italic":false},{"text":"光束每秒对自身 10 格内最近的生物造成","color":"gray","italic":false},{"text":"自身当前魔力值 ×0.05 的伤害，并使其获","color":"gray","italic":false},{"text":"得缓慢Ⅱ。连续照射同一生物至少 1 秒后，","color":"gray","italic":false},{"text":"下一次光束命中使它附加「流火」。切换","color":"gray","italic":false},{"text":"目标时重新计时，每次施放对同一生物最","color":"gray","italic":false},{"text":"多附加一次。","color":"gray","italic":false}],unbreakable={},custom_data={zx:["polarized_light","staff","itemreplace"],rarity:"t2",skill:"fallendream:polarized_light",tags:["cur_mana","formation","slow","debuff"]},consumable={animation:"none",consume_seconds:0,has_consume_particles:false,sound:"block.bamboo_wood_button.click_off"},tooltip_display={hidden_components:["unbreakable"]}]

# ============================================================
# fallendream:lib/rearm —— 把"自撤销型"进度整体归零(安全网)
# ------------------------------------------------------------
# 【谁调用它】fallendream:core/tick 的**第一行**(即每游戏刻一次)。
#   ★ 不要改挂 lib/second(每秒) ★ —— 那次真实事故恰恰就发生在"每秒"这一拍
#     没轮到的 tick 上; 每刻跑才能真正兜住。多出来的开销可忽略(见下)。
#
# 【为什么要它】包里的技术类进度(打到/打死/使用物品/射箭/tick)都是**一次性**的:
#   奖励函数第一行 `advancement revoke @a only <自己>` 撤销自己, 下次才能再触发。
#   但这条链有个致命弱点 —— **奖励函数没跑起来, 撤销就不会发生**:
#     · 该刻命令预算打满(日志: "Command execution stopped due to limit
#       (executed 65536 commands)") → 奖励函数被整段跳过;
#     · 或者函数在第 N 行 return 了, 而 revoke 写在第 N+1 行(顺序错)。
#   进度一旦"卡住已授予", 那个触发条件**永远**不会再授予 → 对应效果永久失效,
#   而且一个字都不报(真实事故: 2026-10-04 04:08:55 一次命令爆量, 把
#   upgrade/attack 卡住 → 魔力增殖 α/β/Ω 的攻击回魔从此全死, 玩家以为"升级失效了")。
#
# 【怎么做】每刻对所有玩家撤销一遍这 178 条。
#   · 正常情况: 进度早被奖励函数自己撤掉了, 这里全是**空操作**(撤销一条未授予的
#     进度什么都不发生), 所以本文件在健康状态下不产生任何行为变化;
#   · 只有"奖励函数被跳过"这个死角里, 它才是唯一的救兵 —— 下一 tick 事件
#     就能重新授予, 效果恢复(最多晚 1 tick, 玩家察觉不到)。
#   · 成本: 178 条 revoke / tick, 相对预算 65536 可忽略。
#
# 【★ 新增自撤销型进度时, 必须同步加到这里 ★】
#   判据 = "奖励函数的第一个非注释行是 advancement revoke @a only 自己"
#   (也就是 check.py 规则 5 认的那一类)。忘了加 → 那个进度迟早会卡死,
#   而且是静默的。check.py 规则 27 专门盯这件事 + 盯 revoke 有没有排在 return 后面。
#
# 【★ 审查报告 O01 的核对结论(2026-10-10): 一条都不能删 ★】
#   报告说"很多奖励函数本身已经先撤销自己的进度, 这类每 tick 兜底冗余" ——
#   但按本包契约, **全部 178 条**的奖励函数都自撤销(规则 5 强制), 所以"自撤销"
#   不构成删减依据: 这个文件的职责恰恰是兜住"自撤销没跑成"的那次(预算爆量 /
#   排序错), 删了 = 复现 2026-10-04 的事故类别。
#   · 真能省的只有"频率/位置"(每 2 tick 交替两半 / 改每秒), 但那是在拿
#     "卡死后的恢复延迟"(1 tick -> 2 tick / 1 秒)换开销 —— 属于安全网改造,
#     必须先有 profiler 数据(O02)证明它真是热点, 再经用户点头。
#   · 按武器/状态过滤 @a 同样否决: 选择器判假(状态晚一拍)⇒ 那条进度永久卡死,
#     正是本文件要防的事。
# ============================================================

advancement revoke @a only fallendream:equipment/armor/brain_leech_attack
advancement revoke @a only fallendream:equipment/armor/dionysus_helmet
advancement revoke @a only fallendream:equipment/armor/dusk_dawn_kill
advancement revoke @a only fallendream:equipment/armor/dusk_dawn_kill_mark_dream
advancement revoke @a only fallendream:equipment/armor/dusk_dawn_kill_mark_liuhuo
advancement revoke @a only fallendream:equipment/armor/dusk_dawn_kill_mark_shixin
advancement revoke @a only fallendream:equipment/armor/dusk_dawn_kill_mark_yehuo
advancement revoke @a only fallendream:equipment/armor/dusk_dawn_kill_mark_yuanhai
advancement revoke @a only fallendream:equipment/armor/furnace_core_hit
advancement revoke @a only fallendream:equipment/armor/immolate_hurt
advancement revoke @a only fallendream:equipment/armor/iridescent_hurt
advancement revoke @a only fallendream:equipment/armor/mirage_attack
advancement revoke @a only fallendream:equipment/armor/mirage_hit_dream
advancement revoke @a only fallendream:equipment/armor/mirage_hurt
advancement revoke @a only fallendream:equipment/armor/spine_symbiote_kill
advancement revoke @a only fallendream:equipment/armor/stellar_elegy
advancement revoke @a only fallendream:equipment/armor/styx_walk_hit
advancement revoke @a only fallendream:equipment/armor/lethe_shore_hit
advancement revoke @a only fallendream:equipment/axe/agony
advancement revoke @a only fallendream:equipment/axe/agony_hit
advancement revoke @a only fallendream:equipment/axe/charge
advancement revoke @a only fallendream:equipment/axe/charge_hit
advancement revoke @a only fallendream:equipment/axe/angel_core
advancement revoke @a only fallendream:equipment/axe/angel_core_hit
advancement revoke @a only fallendream:equipment/axe/anion
advancement revoke @a only fallendream:equipment/axe/chenyuan
advancement revoke @a only fallendream:equipment/axe/chenyuan_hit
advancement revoke @a only fallendream:equipment/axe/meteor
advancement revoke @a only fallendream:equipment/axe/meteor_hit
advancement revoke @a only fallendream:equipment/axe/skyvault
advancement revoke @a only fallendream:equipment/axe/skyvault_hit
advancement revoke @a only fallendream:equipment/bow/cold_crow
advancement revoke @a only fallendream:equipment/bow/bone_erode
advancement revoke @a only fallendream:equipment/bow/sculk_echo
advancement revoke @a only fallendream:equipment/bow/lucid_dream
advancement revoke @a only fallendream:equipment/bow/rainbow
#   (电弧 equipment/bow/arc 补于 2026-10-12: 原先只有附魔回调、没有射击进度,
#    这次补上 shot 才成为"自撤销型", 按契约必须登记到这里。)
advancement revoke @a only fallendream:equipment/bow/arc
#   (弩三件 2026-10-12: 龙舌/云迹/爆裂黎明 与其余 6 把弩同款 —— 射击进度 + shot
#    扣蓝, shot 首行自撤销, 按契约必须登记到这里。)
advancement revoke @a only fallendream:equipment/bow/dragon_tongue
advancement revoke @a only fallendream:equipment/bow/cloudtrail
advancement revoke @a only fallendream:equipment/bow/burst_dawn
#   (批 13 2026-10-13: 退弦(弩·射击) / 引雷针(法杖·右键) / 冰鉴(副手·受击)
#    三条进度同样是"自撤销型", 按契约登记到这里。)
advancement revoke @a only fallendream:equipment/bow/backstring
#   (批 14 2026-10-25: 碎骨(弩) —— 射击进度 + shot 首行自撤销, 同契约。)
advancement revoke @a only fallendream:equipment/bow/bone_breaker
#   (批 15-1 2026-10-15: 眠羽/烬弦/逆弦/黯日 四把弩接上命中结算 —— 各自新增
#    "射击进度 + shot 扣蓝", shot 首行 `advancement revoke @a only <自己>`,
#    属自撤销型, 按契约登记到这里。)
advancement revoke @a only fallendream:equipment/bow/feather_sleep
advancement revoke @a only fallendream:equipment/bow/ember_string
advancement revoke @a only fallendream:equipment/bow/reverse_string
advancement revoke @a only fallendream:equipment/bow/dark_sun
#   (批 15-2 2026-10-15: 归息(胸甲·近战命中) / 殓丝(副手·受击) 两条新进度同样是
#    "自撤销型", 按契约登记到这里。)
advancement revoke @a only fallendream:equipment/armor/last_breath_hit
advancement revoke @a only fallendream:equipment/tool/coffin_silk_hurt
#   (批 15-3 2026-10-15: 刺纹(近战命中) / 沸痕(受火伤) / 轻枕·渡梦(受近战) 四条新进度
#    同样是"自撤销型", 按契约登记到这里。)
advancement revoke @a only fallendream:equipment/armor/thorn_vein_hit
advancement revoke @a only fallendream:equipment/armor/boil_trace_hurt
advancement revoke @a only fallendream:equipment/armor/light_pillow_hurt
advancement revoke @a only fallendream:equipment/armor/cross_dream_hurt
advancement revoke @a only fallendream:equipment/staff/thunderrod
advancement revoke @a only fallendream:equipment/tool/frostmirror_hurt
advancement revoke @a only fallendream:equipment/staff/apocalypse
advancement revoke @a only fallendream:equipment/staff/delusion
advancement revoke @a only fallendream:equipment/staff/fallen_dream
advancement revoke @a only fallendream:equipment/staff/final_revelation
advancement revoke @a only fallendream:equipment/staff/polarized_light
advancement revoke @a only fallendream:equipment/staff/wind_ontheground
# ---- 批3 · 法杖(2026-10-07) ----
advancement revoke @a only fallendream:equipment/staff/chime
advancement revoke @a only fallendream:equipment/staff/palette
advancement revoke @a only fallendream:equipment/staff/begonia
advancement revoke @a only fallendream:equipment/staff/gu_poison
advancement revoke @a only fallendream:equipment/staff/twilight
advancement revoke @a only fallendream:equipment/staff/sail
# ---- 批3 · 盔甲(2026-10-07) ----
advancement revoke @a only fallendream:equipment/armor/flesh_mill_hurt
advancement revoke @a only fallendream:equipment/armor/blaze_armor_hurt
# 超限·焱的"下一次普通近战"（2026-11-22）—— 同一个安全网，别让进度卡在完成态
advancement revoke @a only fallendream:equipment/armor/blaze_armor_ol_hit
# 超限·绯缝的"下一次普通近战追加真伤"（2026-11-22）
advancement revoke @a only fallendream:equipment/armor/crimson_seam_ol_hit
# 超限·空营的"满层平A 加攻"（2026-11-22）
advancement revoke @a only fallendream:equipment/armor/empty_camp_ol_hit
advancement revoke @a only fallendream:equipment/sword/deepsea_echo
advancement revoke @a only fallendream:equipment/sword/everfrost
advancement revoke @a only fallendream:equipment/sword/flame_brokenbody
advancement revoke @a only fallendream:equipment/sword/hengdao
advancement revoke @a only fallendream:equipment/sword/hush
advancement revoke @a only fallendream:equipment/sword/rebound
advancement revoke @a only fallendream:equipment/sword/rebound_hit
advancement revoke @a only fallendream:equipment/sword/rogue_star
advancement revoke @a only fallendream:equipment/sword/liaoyuan
advancement revoke @a only fallendream:equipment/sword/liuguang
advancement revoke @a only fallendream:equipment/sword/sickle_dreams
advancement revoke @a only fallendream:equipment/sword/aurora_dream
advancement revoke @a only fallendream:equipment/sword/myriad
advancement revoke @a only fallendream:equipment/sword/myriad_hit
advancement revoke @a only fallendream:equipment/sword/qiansan
advancement revoke @a only fallendream:equipment/sword/remelt
advancement revoke @a only fallendream:equipment/sword/remelt_hit
advancement revoke @a only fallendream:equipment/sword/shadow_blade
advancement revoke @a only fallendream:equipment/sword/shadow_blade_kill
advancement revoke @a only fallendream:equipment/sword/tinder_hit
advancement revoke @a only fallendream:equipment/sword/verdict
advancement revoke @a only fallendream:equipment/sword/verdict_hit
# ---- 批2 · 斧(2026-10-07) ----
#   ★ 判据 = 奖励函数第一个非注释行是 `advancement revoke @a only 自己`。
#   崩裂 / 释梦 / 饮鸩 / 葬火 / 歌谣 / 威霆 / 红莲 / 苍蓝星 —— 共 13 条。
advancement revoke @a only fallendream:equipment/axe/fissure
advancement revoke @a only fallendream:equipment/axe/dream_reader
advancement revoke @a only fallendream:equipment/axe/dream_reader_hit
advancement revoke @a only fallendream:equipment/axe/draught
advancement revoke @a only fallendream:equipment/axe/draught_hit
advancement revoke @a only fallendream:equipment/axe/pyre
advancement revoke @a only fallendream:equipment/axe/pyre_hit
advancement revoke @a only fallendream:equipment/axe/ballad
advancement revoke @a only fallendream:equipment/axe/ballad_hit
advancement revoke @a only fallendream:equipment/axe/ballad_kill
advancement revoke @a only fallendream:equipment/axe/thunderclap_hit
advancement revoke @a only fallendream:equipment/axe/red_lotus
advancement revoke @a only fallendream:equipment/axe/azure_star
advancement revoke @a only fallendream:equipment/axe/azure_star_hit
advancement revoke @a only fallendream:equipment/tool/blaze_plume_hit
advancement revoke @a only fallendream:equipment/tool/look
advancement revoke @a only fallendream:itembackup/consume
#   (itembackup/mainhand 与 itembackup/summon 两条每刻进度循环已随 O03 改造删除:
#    备份改走 storage 快照 + effect_1 精确时机 + lib/second 每秒安全网, 见
#    internal/itembackup/backup.mcfunction 头注释。)
advancement revoke @a only fallendream:overlimit/brain_leech
advancement revoke @a only fallendream:overlimit/liuguang
advancement revoke @a only fallendream:overlimit/spine_symbiote
advancement revoke @a only fallendream:upgrade/attack
advancement revoke @a only fallendream:upgrade/coolant_a
advancement revoke @a only fallendream:upgrade/coolant_b
advancement revoke @a only fallendream:upgrade/coolant_o
advancement revoke @a only fallendream:upgrade/harden_a
advancement revoke @a only fallendream:upgrade/harden_b
advancement revoke @a only fallendream:upgrade/harden_o
advancement revoke @a only fallendream:upgrade/mana_gain_a
advancement revoke @a only fallendream:upgrade/mana_gain_b
advancement revoke @a only fallendream:upgrade/mana_gain_o
advancement revoke @a only fallendream:upgrade/mana_surge_a
advancement revoke @a only fallendream:upgrade/mana_surge_b
advancement revoke @a only fallendream:upgrade/mana_surge_o
advancement revoke @a only fallendream:upgrade/mana_up_a
advancement revoke @a only fallendream:upgrade/mana_up_b
advancement revoke @a only fallendream:upgrade/mana_up_o
advancement revoke @a only fallendream:upgrade/vision_a
advancement revoke @a only fallendream:upgrade/vision_b
advancement revoke @a only fallendream:upgrade/vision_o
advancement revoke @a only fallendream:upgrade/uncolor
advancement revoke @a only fallendream:upgrade/torch
advancement revoke @a only fallendream:upgrade/boil
advancement revoke @a only fallendream:upgrade/night_vision
advancement revoke @a only fallendream:upgrade/life_up_a
advancement revoke @a only fallendream:upgrade/life_up_b
advancement revoke @a only fallendream:upgrade/life_up_o
# ---- 批 9 · 神经衰弱(2026-10-12) ----
advancement revoke @a only fallendream:upgrade/neuro_a
advancement revoke @a only fallendream:upgrade/neuro_b
advancement revoke @a only fallendream:upgrade/neuro_o
advancement revoke @a only fallendream:overlimit/stellar_elegy
advancement revoke @a only fallendream:overlimit/dusk_dawn
advancement revoke @a only fallendream:overlimit/myriad
# ---- 批 E1 · 超限·剑(2026-10-08) ----
advancement revoke @a only fallendream:overlimit/rogue_star
advancement revoke @a only fallendream:overlimit/shadow_blade
advancement revoke @a only fallendream:overlimit/deepsea_echo
advancement revoke @a only fallendream:overlimit/everfrost
advancement revoke @a only fallendream:overlimit/flame_brokenbody
advancement revoke @a only fallendream:overlimit/sickle_dreams
advancement revoke @a only fallendream:overlimit/hengdao
advancement revoke @a only fallendream:overlimit/red_lotus
advancement revoke @a only fallendream:overlimit/charge
advancement revoke @a only fallendream:overlimit/anion
# ---- 批 F2 · 超限·斧弩(2026-10-10) ----
advancement revoke @a only fallendream:overlimit/cold_crow
advancement revoke @a only fallendream:overlimit/bone_erode
advancement revoke @a only fallendream:overlimit/sculk_echo
advancement revoke @a only fallendream:overlimit/dream_reader
# ---- 批 G/H · 超限·法杖/盔甲(2026-10-10) ----
advancement revoke @a only fallendream:overlimit/begonia
advancement revoke @a only fallendream:overlimit/polarized_light
advancement revoke @a only fallendream:overlimit/dionysus_helmet
advancement revoke @a only fallendream:overlimit/furnace_core
# ---- 批 I1 · 超限·电弧/火种/崩裂/共鸣(2026-10-12) ----
advancement revoke @a only fallendream:overlimit/arc
advancement revoke @a only fallendream:overlimit/tinder
advancement revoke @a only fallendream:overlimit/fissure
advancement revoke @a only fallendream:overlimit/chime
# ---- 批 J4 · 超限·剑 9 / 斧 10 / 弩 4 / 法杖 9(2026-10-23) ----
advancement revoke @a only fallendream:overlimit/yebu
advancement revoke @a only fallendream:overlimit/rebound
advancement revoke @a only fallendream:overlimit/tidemark
advancement revoke @a only fallendream:overlimit/grayscale
advancement revoke @a only fallendream:overlimit/backflow_tide
advancement revoke @a only fallendream:overlimit/profane
advancement revoke @a only fallendream:overlimit/way_back
advancement revoke @a only fallendream:overlimit/gousi
advancement revoke @a only fallendream:overlimit/thunder_wedge
advancement revoke @a only fallendream:overlimit/xiugou
advancement revoke @a only fallendream:overlimit/draught
advancement revoke @a only fallendream:overlimit/skyvault
advancement revoke @a only fallendream:overlimit/frost_carve
advancement revoke @a only fallendream:overlimit/ballad
advancement revoke @a only fallendream:overlimit/chenyuan
advancement revoke @a only fallendream:overlimit/anchor
advancement revoke @a only fallendream:overlimit/scorch_bone
advancement revoke @a only fallendream:overlimit/deep_brine
advancement revoke @a only fallendream:overlimit/meteor
advancement revoke @a only fallendream:overlimit/backstring
advancement revoke @a only fallendream:overlimit/reverse_string
advancement revoke @a only fallendream:overlimit/dark_sun
advancement revoke @a only fallendream:overlimit/dragon_tongue
advancement revoke @a only fallendream:overlimit/five_curses
advancement revoke @a only fallendream:overlimit/pour_sack
advancement revoke @a only fallendream:overlimit/burst_bank
advancement revoke @a only fallendream:overlimit/apocalypse
advancement revoke @a only fallendream:overlimit/fate_thread
advancement revoke @a only fallendream:overlimit/cage_day
advancement revoke @a only fallendream:overlimit/fallen_dream
advancement revoke @a only fallendream:overlimit/thunderrod
advancement revoke @a only fallendream:overlimit/bent_ray
advancement revoke @a only fallendream:equipment/armor/dionysus_helmet_hit
# ---- 批 11 · 剑(2026-10-12): 潮痕 / 灰度 / 缺月(主动 + 被动) ----
advancement revoke @a only fallendream:equipment/sword/tidemark
advancement revoke @a only fallendream:equipment/sword/grayscale
advancement revoke @a only fallendream:equipment/sword/crescent
advancement revoke @a only fallendream:equipment/sword/crescent_hit
# ---- 批 11 · 斧(2026-10-12): 圣骸(主动 + 击杀/命中两条被动) / 沉锚(主动 + 命中被动) / 焦骨 ----
advancement revoke @a only fallendream:equipment/axe/sacred_relic
advancement revoke @a only fallendream:equipment/axe/sacred_relic_hit
advancement revoke @a only fallendream:equipment/axe/sacred_relic_kill
advancement revoke @a only fallendream:equipment/axe/anchor
advancement revoke @a only fallendream:equipment/axe/anchor_hit
advancement revoke @a only fallendream:equipment/axe/scorch_bone
# ---- 批 12 · 法杖(2026-10-13): 五世恶咒 / 很冰的斧 ----
advancement revoke @a only fallendream:equipment/staff/five_curses
advancement revoke @a only fallendream:equipment/staff/triad
#   (批 15-4 2026-10-16: 燧行/缝心/浅梦 三套里的四条"近战命中"进度同样是自撤销型 ——
#    燧帽 点火 / 烟履 收割 / 针眠 点噬心 / 镜寐 每 3 次计数, 均按契约登记到这里。
#    ★ 本批其余六件(候潮/焦衣/绯缝 的单件与三套的套装段)走的是 **damage 钩子**
#      (internal/damage/one), 不是进度, 因此**不进**这个清单。)
advancement revoke @a only fallendream:equipment/armor/flint_hat_hit
advancement revoke @a only fallendream:equipment/armor/smoke_step_hit
advancement revoke @a only fallendream:equipment/armor/needle_sleep_hit
advancement revoke @a only fallendream:equipment/armor/mirror_sleep_hit
# ---- 批 15-5 · 术阵/领域/召唤物(2026-10-16): 重溟(主动 + 平A命中被动) / 长夜(右键分派) ----
advancement revoke @a only fallendream:equipment/axe/deep_brine
advancement revoke @a only fallendream:equipment/axe/deep_brine_hit
advancement revoke @a only fallendream:equipment/staff/long_night
#   凝壳(胸甲)的"受伤"进度同样是自撤销型(entity_hurt_player -> on_hurt 首行 revoke),
#   按契约登记到这里, 否则 /reload 后玩家的受伤进度会卡在已完成状态、再也不触发。
advancement revoke @a only fallendream:equipment/armor/condensed_shell_hurt
#   迟庭(法杖)走的是右键分派(consume_item -> cast 首行 revoke), 同契约登记。
advancement revoke @a only fallendream:equipment/staff/late_court
#   雷楔(剑)两条都登记: 右键主动(consume_item) + 平A命中被动(player_hurt_entity)。
advancement revoke @a only fallendream:equipment/sword/thunder_wedge
advancement revoke @a only fallendream:equipment/sword/thunder_wedge_hit
# ---- 批 15-6 · 范围主动 + 连锁(2026-10-17) ----
#   退汐(剑)右键主动(consume_item -> cast 首行 revoke), 同契约登记。
advancement revoke @a only fallendream:equipment/sword/backflow_tide
#   盲烛(剑)两条都登记: 右键主动(consume_item) + 平A命中(player_hurt_entity)。
advancement revoke @a only fallendream:equipment/sword/blind_candle
advancement revoke @a only fallendream:equipment/sword/blind_candle_hit
#   极光与幻梦(剑)平A命中(player_hurt_entity) -> hit 计数(超限B类)
#   丧铃(斧)右键主动(consume_item -> cast 首行 revoke), 同契约登记。
advancement revoke @a only fallendream:equipment/axe/death_bell
#   剜霜(斧)右键主动(consume_item -> cast 首行 revoke), 同契约登记。
advancement revoke @a only fallendream:equipment/axe/frost_carve
advancement revoke @a only fallendream:equipment/axe/frost_carve_hurt
#   醒梦钟(法杖)右键分派(consume_item -> cast 首行 revoke)。
advancement revoke @a only fallendream:equipment/staff/wake_bell
#   折径(法杖)右键分派(consume_item -> cast 首行 revoke)。
advancement revoke @a only fallendream:equipment/staff/bent_ray
#   命缕(法杖)右键分派(consume_item -> cast 首行 revoke)。
#   ★ 原来的 fate_thread_hit(player_hurt_entity) 已删(2026-10-17): 连丝反伤改走
#     core/tick 每刻血量轮询, 覆盖"全部伤害来源", 不再需要事件进度。
advancement revoke @a only fallendream:equipment/staff/fate_thread
# ---- 批 15-7 · 连接/转化/资源(2026-10-17) ----
#   彼岸(法杖)右键分派(consume_item -> cast 首行 revoke)。
advancement revoke @a only fallendream:equipment/staff/other_shore
#   失血(剑)两条都登记: 右键主动(consume_item) + 平A命中(player_hurt_entity)。
advancement revoke @a only fallendream:equipment/sword/blood_loss
advancement revoke @a only fallendream:equipment/sword/blood_loss_hit
#   杂纹(护腿)的"下一次攻击时停"靠一个全包共用的 player_hurt_entity 进度
#   (不认武器), 同样是自撤销型 -> 必须登记, 否则 /reload 后永远不触发。
advancement revoke @a only fallendream:equipment/armor/mottle_vein_hit
# ---- 批 14 补技能(2026-10-17): 断页 / 续火 ----
#   两件都是自撤销型进度(consume_item -> cast 首行 revoke) => 必须登记,
#   否则 /reload 之后永远不再触发。
advancement revoke @a only fallendream:equipment/axe/broken_page
advancement revoke @a only fallendream:equipment/staff/renew_fire
# ---- 批 14 补技能(2026-10-17): 返照 / 回旋 ----
#   两件都是**全包共用**的 player_hurt_entity 进度(不认武器) => 自撤销型, 必须登记,
#   否则 /reload 之后"近战命中"永远不再触发它们。
advancement revoke @a only fallendream:equipment/armor/backlight_hit
advancement revoke @a only fallendream:equipment/armor/gyre_hit
# ---- 批 14 补技能(2026-10-17): 空枕的近战命中 ----
#   空枕的「造成伤害」原本只挂 internal/damage/deal（技能/法球/弩），
#   原版近战普攻不走 deal ⇒ 平A 永远不附「白昼梦」。补这条 player_hurt_entity。
#   自撤销型进度(首行 revoke) => 必须登记，否则 /reload 后平A 不再触发。
advancement revoke @a only fallendream:equipment/armor/empty_pillow_hit

# ---- 批一 10 件补技能(2026-10-20): 七个自撤销型进度 ----
#   全部是"每命中/每受伤触发一次"的技术类进度，奖励函数首行 revoke 自己 ⇒ 必须登记，
#   否则某次命令预算爆量把奖励函数跳过一次，这些被动就永久静默失效
#   （见本文件开头 2026-10-04 那次事故）。
#   ★ 履霜 / 冻土 走的是每刻状态机，没有进度，所以不在这个名单里。
advancement revoke @a only fallendream:equipment/sword/yebu_hit
advancement revoke @a only fallendream:equipment/sword/chengxing_hit
advancement revoke @a only fallendream:equipment/armor/zhuzu_hurt
advancement revoke @a only fallendream:equipment/axe/xiugou
advancement revoke @a only fallendream:equipment/sword/gousi

# ---- 批二 14 件补技能(2026-10-20): 十九个自撤销型进度 ----
#   与批一同一契约: 奖励函数首行 `advancement revoke @a only …` 撤自己 ⇒
#   某次命令预算爆量跳过奖励函数时, 进度会永远停在"已完成", 这之后该被动
#   永久静默(零日志)。这里在 /reload 时统一撤销一遍, 给它一次重来的机会。
#   ★ 饮霜(sip_frost) 走的是 lib/heal 的治疗量钩子, 没有进度, 不在名单里。
#   ★ 息土 / 归途 另有每刻状态机, 但那两件**同时**挂着受击进度, 要登记。
#   剑: 剖心 / 虚位 / 归途
advancement revoke @a only fallendream:equipment/sword/profane
advancement revoke @a only fallendream:equipment/sword/profane_hit
advancement revoke @a only fallendream:equipment/sword/empty_seat
advancement revoke @a only fallendream:equipment/sword/empty_seat_hit
advancement revoke @a only fallendream:equipment/sword/way_back
#   斧: 断碑 / 沉砣 / 缚烬
advancement revoke @a only fallendream:equipment/axe/grave_tablet
advancement revoke @a only fallendream:equipment/axe/sunken_weight
advancement revoke @a only fallendream:equipment/axe/sunken_weight_hit
advancement revoke @a only fallendream:equipment/axe/sunken_weight_hurt
advancement revoke @a only fallendream:equipment/axe/bind_ember
#   弩: 夜缚(只有命中那一条)
#   法杖: 囚昼 / 停针 / 倾囊 / 决堤
advancement revoke @a only fallendream:equipment/staff/cage_day
advancement revoke @a only fallendream:equipment/staff/stop_needle
advancement revoke @a only fallendream:equipment/staff/pour_sack
advancement revoke @a only fallendream:equipment/staff/burst_bank
#   盔甲 / 副手: 息土(受击) / 反照(受击)
advancement revoke @a only fallendream:equipment/armor/breathing_soil_hurt
advancement revoke @a only fallendream:internal/hurt
advancement revoke @a only fallendream:equipment/bow/lianshi
advancement revoke @a only fallendream:equipment/bow/tiejili
advancement revoke @a only fallendream:equipment/bow/night_bind
#   (批 14 2026-10-25: 借火(胸甲) —— 平A 命中进度, 首行自撤销, 同契约。)
advancement revoke @a only fallendream:equipment/armor/borrow_fire_hit
advancement revoke @a only fallendream:equipment/armor/profile_hit

advancement revoke @a only fallendream:internal/native_hit

advancement revoke @a only fallendream:equipment/staff/foresight
advancement revoke @a only fallendream:equipment/staff/indwell
advancement revoke @a only fallendream:equipment/staff/mana_crystal
advancement revoke @a only fallendream:equipment/staff/self_mind
advancement revoke @a only fallendream:equipment/sword/empathy
advancement revoke @a only fallendream:equipment/sword/illusion
advancement revoke @a only fallendream:equipment/sword/mana_imbue
advancement revoke @a only fallendream:equipment/tool/dream_waker
advancement revoke @a only fallendream:profession/hurt
advancement revoke @a only fallendream:profession/melee
advancement revoke @a only fallendream:profession/shot
advancement revoke @a only fallendream:profession/twin_saved

# ---- 批 20（2026-10-27）胜利誓约 + 踏空 ----
advancement revoke @a only fallendream:equipment/armor/air_step_land
advancement revoke @a only fallendream:equipment/sword/oath_victory
advancement revoke @a only fallendream:equipment/sword/oath_victory_hit

# 新增通用武器与职业武器：右键、命中和受击进度的每刻兜底。
advancement revoke @a only fallendream:equipment/axe/grace_axe
advancement revoke @a only fallendream:equipment/axe/grace_axe_hit
advancement revoke @a only fallendream:equipment/axe/no_return
advancement revoke @a only fallendream:equipment/axe/no_return_hit
advancement revoke @a only fallendream:equipment/staff/chorus
advancement revoke @a only fallendream:equipment/staff/eight_tail
advancement revoke @a only fallendream:equipment/staff/exalted
advancement revoke @a only fallendream:equipment/staff/firefly_staff
advancement revoke @a only fallendream:equipment/staff/star_burial
advancement revoke @a only fallendream:equipment/staff/star_burial_hit
advancement revoke @a only fallendream:equipment/staff/star_weave
advancement revoke @a only fallendream:equipment/staff/symphony
advancement revoke @a only fallendream:equipment/staff/world_parting
advancement revoke @a only fallendream:equipment/sword/contract_rift
advancement revoke @a only fallendream:equipment/sword/contract_rift_hit
advancement revoke @a only fallendream:equipment/sword/contract_rift_hurt
advancement revoke @a only fallendream:equipment/sword/wound_stitch
advancement revoke @a only fallendream:equipment/batch21_hurt
advancement revoke @a only fallendream:equipment/armor/cease_war_hit
advancement revoke @a only fallendream:equipment/axe/chase_deer
advancement revoke @a only fallendream:equipment/sword/mirrored_scene
advancement revoke @a only fallendream:equipment/staff/magic_theory
# ---- 2026-11-01 职业装备：右键 / 受击 / 平A 自撤销型进度 ----
advancement revoke @a only fallendream:equipment/armor/bulwark_hurt
advancement revoke @a only fallendream:equipment/sword/sacrifice
advancement revoke @a only fallendream:equipment/axe/detach
advancement revoke @a only fallendream:equipment/axe/detach_hit
advancement revoke @a only fallendream:equipment/axe/throe_hit
advancement revoke @a only fallendream:equipment/staff/intone
# ---- 2026-11-01 第二批：余响 / 清醒与幻觉 / 潮涌，潮枯 的右键与平A进度 ----
advancement revoke @a only fallendream:equipment/sword/aftersound
advancement revoke @a only fallendream:equipment/sword/aftersound_hit
advancement revoke @a only fallendream:equipment/staff/lucid_illusion
advancement revoke @a only fallendream:equipment/staff/surge_ebb
advancement revoke @a only fallendream:upgrade/breach_a
advancement revoke @a only fallendream:upgrade/breach_b
advancement revoke @a only fallendream:upgrade/breach_o

# [batch22] ---- 2026-11-07 批 22：自撤销型进度 ----
advancement revoke @a only fallendream:equipment/bow/ablation
advancement revoke @a only fallendream:equipment/bow/pierce
advancement revoke @a only fallendream:equipment/sword/gather_energy
advancement revoke @a only fallendream:equipment/staff/skyfire
advancement revoke @a only fallendream:equipment/staff/long_wish
advancement revoke @a only fallendream:equipment/sword/wound_stack
advancement revoke @a only fallendream:equipment/sword/stance
advancement revoke @a only fallendream:equipment/sword/refrain
# [overlimit-153] ---- 2026-11-19 批量 153 件超限石自撤销进度 ----
# [overlimit-153] ---- 2026-11-19 批量 153 件超限石自撤销进度 ----
advancement revoke @a only fallendream:overlimit/overflow
advancement revoke @a only fallendream:overlimit/intent
advancement revoke @a only fallendream:overlimit/air_step
advancement revoke @a only fallendream:overlimit/breath_hold
advancement revoke @a only fallendream:overlimit/spirit_sight
advancement revoke @a only fallendream:overlimit/fade
advancement revoke @a only fallendream:overlimit/resonance
advancement revoke @a only fallendream:overlimit/beach_vein
advancement revoke @a only fallendream:overlimit/bind_ember
advancement revoke @a only fallendream:overlimit/ember_string
advancement revoke @a only fallendream:overlimit/flint_hat
advancement revoke @a only fallendream:overlimit/light_pillow
advancement revoke @a only fallendream:overlimit/mirror_sleep
advancement revoke @a only fallendream:overlimit/smoke_step
advancement revoke @a only fallendream:overlimit/tide_watch
advancement revoke @a only fallendream:overlimit/tread_ash
advancement revoke @a only fallendream:overlimit/boil_trace
advancement revoke @a only fallendream:overlimit/bone_breaker
advancement revoke @a only fallendream:overlimit/cross_dream
advancement revoke @a only fallendream:overlimit/death_bell
advancement revoke @a only fallendream:overlimit/detach
advancement revoke @a only fallendream:overlimit/external_power
advancement revoke @a only fallendream:overlimit/feather_sleep
advancement revoke @a only fallendream:overlimit/firefly_staff
advancement revoke @a only fallendream:overlimit/flesh_mill
advancement revoke @a only fallendream:overlimit/gather_energy
advancement revoke @a only fallendream:overlimit/intone
advancement revoke @a only fallendream:overlimit/last_breath
advancement revoke @a only fallendream:overlimit/magic_theory
advancement revoke @a only fallendream:overlimit/mana_imbue
advancement revoke @a only fallendream:overlimit/pierce
advancement revoke @a only fallendream:overlimit/rain_trace
advancement revoke @a only fallendream:overlimit/rebirth_veil
advancement revoke @a only fallendream:overlimit/still_sky
advancement revoke @a only fallendream:overlimit/thorn_vein
advancement revoke @a only fallendream:overlimit/bearing
advancement revoke @a only fallendream:overlimit/pivot
advancement revoke @a only fallendream:overlimit/purge_fire
advancement revoke @a only fallendream:overlimit/blaze_armor
advancement revoke @a only fallendream:overlimit/breathing_soil
advancement revoke @a only fallendream:overlimit/cease_war
advancement revoke @a only fallendream:overlimit/char_coat
advancement revoke @a only fallendream:overlimit/condensed_shell
advancement revoke @a only fallendream:overlimit/crimson_seam
advancement revoke @a only fallendream:overlimit/needle_sleep
advancement revoke @a only fallendream:overlimit/eagle_hat
advancement revoke @a only fallendream:overlimit/empty_camp
advancement revoke @a only fallendream:overlimit/empty_cicada
advancement revoke @a only fallendream:overlimit/intravenous_pump
advancement revoke @a only fallendream:overlimit/lvshuang
advancement revoke @a only fallendream:overlimit/mottle_vein
advancement revoke @a only fallendream:overlimit/agony
advancement revoke @a only fallendream:overlimit/angel_core
advancement revoke @a only fallendream:overlimit/chengxing

advancement revoke @a only fallendream:internal/attack_melee
advancement revoke @a only fallendream:internal/attack_arrow

advancement revoke @a only fallendream:equipment/batch22_hurt

# ---- 八剑超限石(2026-12-02) ----
advancement revoke @a only fallendream:overlimit/aftersound
advancement revoke @a only fallendream:overlimit/aurora_dream
advancement revoke @a only fallendream:overlimit/blind_candle
advancement revoke @a only fallendream:overlimit/blood_loss
advancement revoke @a only fallendream:overlimit/contract_rift
advancement revoke @a only fallendream:overlimit/crescent
advancement revoke @a only fallendream:overlimit/empathy
advancement revoke @a only fallendream:overlimit/empty_seat

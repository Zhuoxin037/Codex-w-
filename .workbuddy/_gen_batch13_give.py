# -*- coding: utf-8 -*-
"""
批 13（2026-10-25）：白昼梦系列 8 件传说盔甲 + 1 件罕见弩「碎骨」的 give 生成器

【只出 give，不接技能】本批先把物品定义（名字/描述/标签/custom_data）落地，
机制实装（cast / tick / 进度 / 附魔）另做。外观（item_model + 贴图层）待画。

【lore 折行】不手工折 —— 全部交给 lore_fmt.rebuild（默认 37 半角宽），
生成完再跑 `python lore_fmt.py`（干跑）必须 0 变化。

用法：
    python .workbuddy/_gen_batch13_give.py            # 干跑，只打印
    python .workbuddy/_gen_batch13_give.py --write    # 写文件
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lore_fmt import rebuild, json_to_snbt  # noqa: E402

ROOT = r"D:\数据包\fallendream\data\fallendream\function\equipment"
# ★ _chk_gen_drift.py 会把 BASE 改到临时目录来重跑本生成器（判「生成器 ↔ 磁盘」漂移）。
#   所以 main() 里一律用 BASE, 别直接用 ROOT。
BASE = ROOT

# 盔甲穿戴组件（与 _gen_armor_visual.py 同一张表，改一处必须改两处）
EQ_SLOT = {"helmet": "head", "chestplate": "chest", "leggings": "legs", "boots": "feet"}
ARMOR_SOUND = {"iron": "minecraft:item.armor.equip_iron",
               "diamond": "minecraft:item.armor.equip_diamond",
               "netherite": "minecraft:item.armor.equip_netherite"}


def H(t):
    return {"text": t, "color": "gold", "bold": True, "italic": False}


def B(t):
    return {"text": t, "color": "gray", "italic": False}


def SP():
    return {"text": " ", "italic": False}


def COST(mana):
    return {"text": "", "italic": False, "extra": [
        {"text": "魔力 ", "color": "gray"},
        {"text": str(mana), "color": "aqua"},
    ]}


def _is_head(e):
    return bool(e.get("bold")) and str(e.get("text", "")).startswith("✦")


def _is_space(e):
    return "extra" not in e and str(e.get("text", "")).strip() == ""


def pad_sections(lore):
    """★ 段与段之间空一行（首个 ✦ 段除外）。

    包内既有口径（backlight / beach_vein 等）都是「✦ 标题前留一个空行」，
    段内正文分段也用同一个空行元素。上一行已经是空行就不重复补，
    否则会出现两个连续空行（借火那种段内已分段的就会撞上）。
    """
    out = []
    for e in lore:
        if _is_head(e) and out and not _is_space(out[-1]):
            out.append(SP())
        out.append(e)
    return out


# ============================================================
# 碎骨｜罕见｜弩
# ============================================================
SUIGU_NOTE = """# ============================================================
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
# ============================================================"""

SUIGU_LORE = [
    H("✦ 主动技能"),
    COST(60),
    SP(),
    B("每次射击若场上没有“碎刀”，则召唤“碎刀”。"),
    H("✦ 碎刀"),
    B('“碎刀”由 3 把旋转的刀刃组成，跟随自身准星移动，持续 8 秒。刀刃每刻碰到生物时造成自身基础攻击力 ×0.3 的伤害。每次召唤中，首次连续命中同一生物 3 次时，使其附加「噬心」。'),
]

# ============================================================
# 明烛｜传说｜头盔
# ============================================================
MINGZHU_NOTE = """# ============================================================
# fallendream:equipment/armor/bright_candle/give —— 给一件「明烛」（传说 · 头盔）
# ------------------------------------------------------------
# 【custom_data】"bright_candle" -> 装备 id; 判定写 custom_data~{zx:["bright_candle"]}
# 【机制】对带「流火」的生物造成伤害 ⇒ 在其位置留 10 秒“烛火”；烛火**内圈 3 格攒 3 秒 /
#   外环 3-5 格攒 5 秒**把「流火」升级为「夜火」；自身在 5 格内每秒回 0.5% 最大魔力。
#   每 8 秒才能召唤一次。
# 【★ 实装必读 ★】
#   ① 流火 → 夜火是**替换不是叠加**（余烬 burned_out 的教训：叠加会变成刷魔力漏洞）。
#   ② 本件是"造夜火"，与**烛跬**（消费夜火/流火回蓝）天然上下游，不冲突。
#   ③ 回魔类一律每 20 刻结算一次，别每刻跑。
# 【外观】2026-10-27 已接入：item_model + equippable -> fallendream:armor_<id>（16×16 图标 / 64×32 穿戴层）；贴图由 build_vanilla_armor.py 生成，打包走 _sync_armor_rp.py（五份文件缺一即紫黑块，坑195）。
# ============================================================"""

MINGZHU_LORE = [
    H("✦ 被动技能"),
    B("自身魔力值上限 +180，自身获得常态的夜视效果。自身对附有「流火」的生物造成伤害后在其位置召唤一个持续 10 秒的“烛火”。"),
    H("✦ 烛火"),
    B("在“烛火” 3 格内附有「流火」的生物累计停留 3 秒后则「流火」转化为「夜火」，在“烛火” 3-5 格内附有「流火」的生物累计停留 5 秒后则「流火」转化为「夜火」。自身在“烛火” 5 格内时每秒额外恢复相当于自身最大魔力值 0.5% 的魔力值。“烛火”每 8 秒才能召唤一次。"),
    H("✦ 套装效果"),
    B("● 明烛"),
    B("● 借火"),
    SP(),
    B("若借火效果是在“烛火”范围内触发的，则护甲和护甲韧性削减额外 -20%，且自身额外获得 100 魔力值上限并恢复自身 2% 魔力值。"),
]

# ============================================================
# 借火｜传说｜胸甲
# ============================================================
JIEHUO_NOTE = """# ============================================================
# fallendream:equipment/armor/borrow_fire/give —— 给一件「借火」（传说 · 胸甲）
# ------------------------------------------------------------
# 【custom_data】"borrow_fire" -> 装备 id; 判定写 custom_data~{zx:["borrow_fire"]}
# 【机制】打燃烧中的生物 ⇒ 记一次"可借火"；下一次普攻命中未带流火者 ⇒ 附加流火 →
#   立即结束其燃烧 → 剩余燃烧秒数 ×5 真伤；有护甲则削 30% 护甲 / 50% 韧性并转到自己身上 5 秒。
# 【★ 实装必读：字面量禁区 ★】
#   `attribute ... modifier add` 的**数值不能吃计分项** ⇒ "削减 30% 并转移等量"这种
#   动态数值**写不出来**，必须分档查表（护甲 1-4 / 5-9 / …每档一条，成对 add/remove）。
#   转移给自己的数值同样只能按档给 —— lore 与实现对不上时以**分档**为准（已与设计稿同步）。
# 【★ 两个顺序 ★】先附加流火 → 再结束燃烧 → 再结算真伤（反过来判定会塌）；
#   剩余燃烧时间读目标 Fire(刻)/20，不足 1 秒按 1 秒保底。
# 【外观】2026-10-27 已接入：item_model + equippable -> fallendream:armor_<id>（16×16 图标 / 64×32 穿戴层）；贴图由 build_vanilla_armor.py 生成，打包走 _sync_armor_rp.py（五份文件缺一即紫黑块，坑195）。
# ============================================================"""

JIEHUO_LORE = [
    H("✦ 被动技能"),
    B("自身魔力值上限 +200。自身对在燃烧的生物造成伤害后则下一次普通攻击未附有「流火」的生物时将使其附加「流火」，之后使其燃烧状态立即结束且使其受到相当于剩余燃烧时间 ×5 的真实伤害。"),
    SP(),
    B("若其有护甲值则使其 -30% 的护甲值及 -50% 的护甲韧性，之后使削减的数值加到自己身上，持续 5 秒。"),
    H("✦ 套装效果"),
    B("● 明烛"),
    B("● 借火"),
    SP(),
    B("若借火效果是在“烛火”范围内触发的，则护甲和护甲韧性削减额外 -20%，且自身额外获得 100 魔力值上限并恢复自身 2% 魔力值。"),
]

# ============================================================
# 心脉｜传说｜胸甲
# ============================================================
XINMAI_NOTE = """# ============================================================
# fallendream:equipment/armor/heart_vein/give —— 给一件「心脉」（传说 · 胸甲）
# ------------------------------------------------------------
# 【custom_data】"heart_vein" -> 装备 id; 判定写 custom_data~{zx:["heart_vein"]}
# 【机制】受生物伤害 ⇒ 来源附加「噬心」+3 秒缓慢Ⅱ；自身消耗噬心 ⇒ 给它 5 秒「泵动」（最多 12 秒）；
#   「泵动」每移动一格 ⇒ 最大生命 ×0.05 伤害 + 1 秒缓慢Ⅳ；泵动期间再被消耗噬心 ⇒ 时长叠加
#   + 立即最大生命 ×0.08 伤害 + 自身回 1% 最大魔力；自身恢复上述伤害等量的生命值。
# 【★ 实装必读 ★】
#   ① 「泵动」是**私有资源**，不进标签词表（状态只有五个，_chk_tags 守着）。
#   ② "每移动一格"复用 lib/step 的位移判据（雨迹/踏灰在用），**必须加 0.5 秒闸门** ——
#      否则被击退/高速冲撞的怪一秒触发十几次，按最大生命比例会直接打穿 Boss。
#   ③ 吸血建议封顶（设计稿建议每次 6 点），Boss 高血量下不封顶等于一跳回满。
#   ④ 泵动伤害必须有玩家归属，否则不进账本、不吃乘区、也不触发吸血。
# 【外观】2026-10-27 已接入：item_model + equippable -> fallendream:armor_<id>（16×16 图标 / 64×32 穿戴层）；贴图由 build_vanilla_armor.py 生成，打包走 _sync_armor_rp.py（五份文件缺一即紫黑块，坑195）。
# ============================================================"""

XINMAI_LORE = [
    H("✦ 被动技能"),
    B("自身魔力值上限 +200。自身受到生物的伤害后使伤害来源附加「噬心」，之后使其获得 3 秒缓慢Ⅱ效果。若自身消耗了「噬心」效果则使其附加持续 5 秒的「泵动」（最多 12 秒）。"),
    H("✦ 泵动"),
    B("附有「泵动」的生物每移动一格都会使其受到一次相当于其最大生命值 ×0.05 的伤害，之后使其获得 1 秒缓慢Ⅳ效果。在此期间若其再次被消耗「噬心」则使「泵动」持续时间叠加且使其立即受到一次相当于其最大生命值 ×0.08 的伤害并使自身恢复相当于自身最大魔力值 1% 的魔力值。自身会恢复上述相当于对其造成的伤害的生命值。"),
    H("✦ 套装效果"),
    B("● 心脉"),
    B("● 剖面"),
    SP(),
    B("自身对同时附加了「噬心」和「泵动」的生物造成伤害时立即触发一次剖面的全部效果，且其「泵动」和「噬心」持续时间 +1 秒。每个生物 10 秒只能触发一次。"),
]

# ============================================================
# 剖面｜传说｜护腿
# ============================================================
POUMIAN_NOTE = """# ============================================================
# fallendream:equipment/armor/profile/give —— 给一件「剖面」（传说 · 护腿）
# ------------------------------------------------------------
# 【custom_data】"profile" -> 装备 id; 判定写 custom_data~{zx:["profile"]}
# 【机制】累计消耗 100 魔力 ⇒ 5 格内当前生命 >50% 的生物附加「噬心」，之后下一次其他技能伤害（当前魔力、生命值等倍率）+20%；
#   对带「噬心」的生物造成 3 次伤害 ⇒ 回 50 魔力 + 立即给 5 格内生命 <50% 的生物附加「噬心」+ 回 10% 生命。
# 【★ 撞名提醒 ★】10-25《终端盔甲重设计》里也有一个「剖面」（头盔，剥离心核）。
#   本件按用户 10-25 新稿写（护腿 / 消耗魔力换噬心），两套并存时需用户裁定改名。
# 【★ 实装必读 ★】
#   ① "每消耗 100 魔力"是**累计制**（免费施放和返还不算，被动真实扣费计入），不是"单次 ≥100"。
#   ② "下一次其他技能伤害 +20%"仅写oth通道加算，触发前持续保留；其他通道不消耗。
#   ③ "3 次伤害"按**每只生物分别计数**，全场合计会被一发 AOE 白嫖；回血要节流。
#   ④ 与绯缝（真伤命中噬心目标回血）同触发面，靠兑现方式错开（计数流 vs 真伤流）。
# 【外观】2026-10-27 已接入：item_model + equippable -> fallendream:armor_<id>（16×16 图标 / 64×32 穿戴层）；贴图由 build_vanilla_armor.py 生成，打包走 _sync_armor_rp.py（五份文件缺一即紫黑块，坑195）。
# ============================================================"""

POUMIAN_LORE = [
    H("✦ 被动技能"),
    B("自身魔力值上限 +180，最大生命值 +6。自身每消耗 100 魔力值则自身对自身 5 格内当前生命值高于 50% 的生物附加「噬心」，之后自身下一次其他技能伤害（当前魔力、生命值等倍率）+20%。自身每对附加了「噬心」的生物造成 3 次伤害后则自身恢复 50 魔力值，之后立即对自身 5 格内当前生命值低于 50% 的生物附加「噬心」，且自身恢复 10% 生命值。"),
    H("✦ 套装效果"),
    B("● 心脉"),
    B("● 剖面"),
    SP(),
    B("自身对同时附加了「噬心」和「泵动」的生物造成伤害时立即触发一次剖面的全部效果，且其「泵动」和「噬心」持续时间 +1 秒。每个生物 10 秒只能触发一次。"),
]

# ============================================================
# 折潮｜传说｜头盔
# ============================================================
ZHECHAO_NOTE = """# ============================================================
# fallendream:equipment/armor/tide_fold/give —— 给一件「折潮」（传说 · 头盔）
# ------------------------------------------------------------
# 【custom_data】"tide_fold" -> 装备 id; 判定写 custom_data~{zx:["tide_fold"]}
# 【机制】消耗「渊海」或累计消耗 150 魔力 ⇒ 在自身位置生成一面长 8 格（垂直于视线）、
#   持续 10 秒的水墙，同时最多 4 个；生物穿过 ⇒ 附加「渊海」+3 秒缓慢Ⅱ；自己穿过 ⇒ 3 秒迅捷Ⅱ
#   + 每 2 秒可回 1% 最大魔力；自身法术穿过墙并造成伤害 ⇒ 额外附加最大魔力 ×0.02 固定伤害 +「渊海」。
# 【★ 实装必读 ★】
#   ① 朝向必须定死（本稿 = 生成时垂直于视线的一道横墙，高 5 格），否则无从下手。
#   ② "穿过"用逐刻位置前后差与墙面线段相交判定（轨迹逐刻就地采样，别写死检测窗口）；
#      同一刻同一面墙只结算一次穿越；每2秒回魔的门控独立。
#   ③ "法术"口径要窄（本稿 = 法杖普攻法球 + 法杖主动法球），不含箭矢/斩击/光束/爆炸。
#   ④ 水墙**不是领域**，不占术阵位；它是私有资源，不进标签词表。
# 【外观】2026-10-27 已接入：item_model + equippable -> fallendream:armor_<id>（16×16 图标 / 64×32 穿戴层）；贴图由 build_vanilla_armor.py 生成，打包走 _sync_armor_rp.py（五份文件缺一即紫黑块，坑195）。
# ============================================================"""

ZHECHAO_LORE = [
    H("✦ 被动技能"),
    B("自身魔力值上限 +180。自身在消耗「渊海」或累计消耗 150 魔力值后，在自身位置生成一面长 8 格、高 5 格、持续 10 秒的水墙，同时最多存在 4 面。每次实际消耗魔力最多生成 1 面水墙，超额消耗仅保留不足 150 魔力值的零头，不会连续补出水墙。"),
    H("✦ 水墙"),
    B("穿过水墙的生物会被附加「渊海」并获得 3 秒缓慢Ⅱ，自身穿过水墙时获得 3 秒迅捷Ⅱ，且每 2 秒穿过时可以恢复自身相当于自身最大魔力值 1% 的魔力值。自身释放的法术若穿过了水墙并对生物造成伤害后则额外对受到伤害的生物附加相当于自身最大魔力值 ×0.02 的固定伤害并使其附加「渊海」。"),
    H("✦ 套装效果"),
    B("● 折潮"),
    B("● 返汐"),
    SP(),
    B("自身获得迅捷Ⅰ效果。自身在海浪上时每秒恢复 20 魔力值。若水墙在海浪上，则海浪扩张至水墙所在的位置，且持续至水墙结束。在这片海浪上的自身移速改为每秒 +2%，生物每秒 -2%。"),
]

# ============================================================
# 返汐｜传说｜靴子
# ============================================================
FANXI_NOTE = """# ============================================================
# fallendream:equipment/armor/backflow/give —— 给一件「返汐」（传说 · 靴子）
# ------------------------------------------------------------
# 【custom_data】"ebb_tide" -> 装备 id; 判定写 custom_data~{zx:["ebb_tide"]}
#   ★ 别写成 backflow —— 包里已有一把剑叫 backflow_tide（回潮），名字太近容易看串。
# 【机制】8 格内有带「渊海」的生物 ⇒ 在其移动后的位置留 5 秒海浪；自己在浪上移速每秒 +1%（最多 +20%），
#   生物每秒 -1%（最多 -30%）；离开急速衰减；自身"最大魔力相关技能伤害"按自身移速增量增加
#   （每快 10% ⇒ +5%），生物受到的伤害按其减速量增加（每慢 10% ⇒ +3%）。
# 【★ 实装必读：字面量禁区 ★】
#   移速百分比同样**不能吃计分项** ⇒ +1%..+20% 需要 20 条、-1%..-30% 需要 30 条
#   attribute modifier（切换时先 remove 上一档）。表必须一次写全 —— 漏一档就会"到顶后掉回初值"
#   （折径 pick_mul 少了 m7/m8 就是这个毛病）。
# 【★ 其余 ★】海浪每 0.5 秒采样一次（位移 >0.8 格才补片），每只渊海生物各留一片、最多 6 片；
#   衰减量化为每秒回落 10 个百分点（不是立刻清零，否则拉扯进出没手感）。
# 【外观】2026-10-27 已接入：item_model + equippable -> fallendream:armor_<id>（16×16 图标 / 64×32 穿戴层）；贴图由 build_vanilla_armor.py 生成，打包走 _sync_armor_rp.py（五份文件缺一即紫黑块，坑195）。
# ============================================================"""

FANXI_LORE = [
    H("✦ 被动技能"),
    B("自身魔力值上限 +180，移动速度 +10%。自身 8 格内若有附加了「渊海」的生物则使其在移动后的位置留下持续 5 秒的海浪。"),
    H("✦ 海浪"),
    B("自身在海浪上移速将每秒增加 1%，最多增加 20%，生物在海浪上移速将每秒减少 1%，最多减少 30%。离开海浪后增益或减益将极速衰减。且自身最大魔力值相关的技能伤害将根据在海浪上的移速来增加，每比初始数值快 10% 则伤害 +5%。生物受到的伤害也将根据在海浪上的移速来增加，每比初始数值慢 10% 则其受到的伤害 +3%。"),
    H("✦ 套装效果"),
    B("● 折潮"),
    B("● 返汐"),
    SP(),
    B("自身获得迅捷Ⅰ效果。自身在海浪上时每秒恢复 20 魔力值。若水墙在海浪上，则海浪扩张至水墙所在的位置，且持续至水墙结束。在这片海浪上的自身移速改为每秒 +2%，生物每秒 -2%。"),
]

# ============================================================
# 浮光｜传说｜头盔
# ============================================================
FUGUANG_NOTE = """# ============================================================
# fallendream:equipment/armor/glimmer/give —— 给一件「浮光」（传说 · 头盔）
# ------------------------------------------------------------
# 【custom_data】"glimmer" -> 装备 id; 判定写 custom_data~{zx:["glimmer"]}
# 【机制·★ 以用户 2026-10-25 16:53 原稿为准 ★】红/绿/黄三色随机 + 集齐转白:
#   ① 8 秒未受伤 ⇒ **随机**获得一种光效(红/绿/黄, 等概率, 重复不叠);
#   ② 红: 技能伤害 +20%; 绿: 每秒 1% 最大生命 + 0.5% 最大魔力; 黄: 移速 +20%, 最近 3 个生物 -40%;
#   ③ 三色集齐 ⇒ 全部转白: 技能伤害 +30%(独立乘区), 每秒 3% 生命 + 0.8% 魔力, 移速 +30%,
#      最近 5 个生物 -45%, 每 3 秒对 5 格内随机 4 个生物附加「白昼梦」并时停 1 秒;
#   ④ 自身生命值减少 ⇒ **失去全部光效**(不是碎一道)。
# 【★ 实装必读 ★】
#   ① 「光效」「回光」是**私有资源**，不进标签词表（状态只有五个）。
#   ② 上上版(碎光/合光/暗期)与上版(优先补缺色)都是我自编的，已全部作废 —— 别再复活。
# 【外观】2026-10-27 已接入：item_model + equippable -> fallendream:armor_<id>（16×16 图标 / 64×32 穿戴层）；贴图由 build_vanilla_armor.py 生成，打包走 _sync_armor_rp.py（五份文件缺一即紫黑块，坑195）。
# ============================================================"""

FUGUANG_LORE = [
    H("✦ 被动技能"),
    B("自身魔力值上限 +180。自身若 8 秒内没有受到伤害则自身随机获得一种光效。"),
    H("✦ 光效"),
    B("● 红：自身技能伤害 +20%。"),
    B("● 绿：自身每秒恢复 1% 最大生命值与 0.5% 最大魔力值。"),
    B("● 黄：自身移动速度 +20%，离自身最近的 3 个生物移速 -40%。"),
    H("✦ 白光"),
    B("当全部光效集齐后则全部转变为白，持续 12 秒后清除全部光效：自身技能伤害 +30%（独立乘区），自身每秒恢复 3% 最大生命值与 0.8% 最大魔力值，自身移动速度 +30%，离自身最近的 5 个生物移速 -45%，白光触发 3 秒后，每秒对自身 5 格内的随机 4 个生物附加「白昼梦」并使其时停 1 秒。自身生命值减少后则失去全部光效。"),
    H("✦ 套装效果"),
    B("● 浮光"),
    B("● 迟暮"),
    SP(),
    B("自身魔力值上限 +50。自身消耗「回光」后使立即获得一种光效。"),
]

# ============================================================
# 迟暮｜传说｜护腿
# ============================================================
CHIMU_NOTE = """# ============================================================
# fallendream:equipment/armor/late_dusk/give —— 给一件「迟暮」（传说 · 护腿）
# ------------------------------------------------------------
# 【custom_data】"late_dusk" -> 装备 id; 判定写 custom_data~{zx:["late_dusk"]}
# 【机制·★ 以用户 2026-10-25 16:53 原稿为准 ★】「回光」记账 + 时停 + 伤害记录结算:
#   ① 自身给其他生物附加「白昼梦」⇒ 获得一层 8 秒「回光」（最多 3 层，各层独立8秒）;
#   ② 对附有「白昼梦」的生物造成伤害 ⇒ 消耗 1 层「回光」: 使其时停 2 秒,
#      并开始记录**接下来 5 秒**它受到的伤害;
#   ③ 5 秒后结算: 造成记录量的 30%; 若它此刻仍有「白昼梦」⇒ 消耗白昼梦 + 时停 1 秒,
#      本次伤害提升为 50%;
#   ④ 累计消耗 3 层「回光」⇒ 获得 15 秒抗性提升Ⅴ, **受到伤害立即清除**。
#   ⑤ 套装(与浮光): 魔力上限 +50; 每次消耗「回光」⇒ 立即获得一种光效(走浮光的光效池)。
# 【★ 实装必读 ★】
#   ① 「回光」是**私有资源**，不进标签词表。
#   ② 上上版(暮账/暮痕/背水)与上版(同)都是我自编的，已全部作废 —— 别再复活。
#   ③ 时停走包内既有 `zx.stop` 口径，别另造一套。
#   ④ 生命值百分比读 criterion 的 zx.hp_c（免费），**不要** `data get entity Health`。
# 【外观】2026-10-27 已接入：item_model + equippable -> fallendream:armor_<id>（16×16 图标 / 64×32 穿戴层）；贴图由 build_vanilla_armor.py 生成，打包走 _sync_armor_rp.py（五份文件缺一即紫黑块，坑195）。
# ============================================================"""

CHIMU_LORE = [
    H("✦ 被动技能"),
    B("自身魔力值上限 +200。自身给其他生物附加「白昼梦」时获得一层持续 8 秒的「回光」，最多持有 3 层，各层持续时间独立计算。"),
    H("✦ 回光"),
    B("自身对附有「白昼梦」的生物造成伤害时消耗一层「回光」，之后使其时停 2 秒并记录接下来 5 秒其受到的伤害。结束后对其造成记录伤害的 30% 的伤害，若其有「白昼梦」则消耗白昼梦并使其时停 1 秒，之后使本次伤害提升为 50%。累计消耗 3 层「回光」后获得 15 秒抗性提升Ⅴ，若受到伤害则立即清除抗性提升。"),
    H("✦ 套装效果"),
    B("● 浮光"),
    B("● 迟暮"),
    SP(),
    B("自身魔力值上限 +50。自身消耗「回光」后使立即获得一种光效。"),
]


ITEMS = [
    dict(key="bow/bone_breaker", eid="bone_breaker", cn="碎骨", base="crossbow",
         color="white", cat="bow", slot=None, vis="crossbow_bone_breaker",
         tags=["summon", "base_atk", "cur_mana"], note=SUIGU_NOTE, lore=SUIGU_LORE),
    dict(key="armor/bright_candle", eid="bright_candle", cn="明烛", base="netherite_helmet",
         color="gold", cat="armor", slot="helmet",
         tags=["liuhuo", "yehuo", "max_mana", "cur_mana", "summon", "apply", "consume", "buff"],
         note=MINGZHU_NOTE, lore=MINGZHU_LORE),
    dict(key="armor/borrow_fire", eid="borrow_fire", cn="借火", base="netherite_chestplate",
         color="red", cat="armor", slot="chestplate",
         tags=["liuhuo", "max_mana", "true_dmg", "debuff", "apply"],
         note=JIEHUO_NOTE, lore=JIEHUO_LORE),
    dict(key="armor/heart_vein", eid="heart_vein", cn="心脉", base="netherite_chestplate",
         color="dark_red", cat="armor", slot="chestplate",
         tags=["shixin", "max_mana", "slow", "debuff", "apply", "heal"],
         ench="heart_vein", note=XINMAI_NOTE, lore=XINMAI_LORE),
    dict(key="armor/profile", eid="profile", cn="剖面", base="netherite_leggings",
         color="dark_aqua", cat="armor", slot="leggings",
         tags=["shixin", "max_mana", "max_hp", "cur_mana", "indep_mul", "apply", "heal"],
         note=POUMIAN_NOTE, lore=POUMIAN_LORE),
    dict(key="armor/tide_fold", eid="tide_fold", cn="折潮", base="netherite_helmet",
         color="blue", cat="armor", slot="helmet",
         tags=["yuanhai", "max_mana", "cur_mana", "summon", "apply", "slow", "debuff", "buff", "flat"],
         note=ZHECHAO_NOTE, lore=ZHECHAO_LORE),
    dict(key="armor/ebb_tide", eid="ebb_tide", cn="返汐", base="netherite_boots",
         color="aqua", cat="armor", slot="boots",
         tags=["yuanhai", "max_mana", "summon", "slow", "debuff", "buff", "indep_mul"],
         note=FANXI_NOTE, lore=FANXI_LORE),
    dict(key="armor/glimmer", eid="glimmer", cn="浮光", base="netherite_helmet",
         color="yellow", cat="armor", slot="helmet",
         tags=["dream", "max_mana", "cur_mana", "indep_mul", "heal", "buff", "debuff"],
         note=FUGUANG_NOTE, lore=FUGUANG_LORE),
    dict(key="armor/late_dusk", eid="late_dusk", cn="迟暮", base="netherite_leggings",
         color="dark_purple", cat="armor", slot="leggings",
         tags=["dream", "max_mana", "buff"],
         note=CHIMU_NOTE, lore=CHIMU_LORE),
]


def build(it):
    lore = rebuild(pad_sections(it["lore"]))
    zx = ['"%s"' % it["eid"]]
    if it["cat"] == "armor":
        zx.append('"%s"' % it["slot"])
        zx.append('"armor"')
    else:
        zx.append('"bow"')
    comps = []
    # 弩的 item_model 在包内惯例是**第一位**（见 bow/arc 等批 5 出品），盔甲在最后
    #   （见 _gen_armor_visual.py），两边顺序不能互换，否则漂移守门会误报。
    if it.get("vis"):
        comps.append('item_model="fallendream:%s"' % it["vis"])
    comps.append('item_name={text:"%s",bold:true,color:%s}' % (it["cn"], it["color"]))
    comps.append("lore=%s" % json_to_snbt(lore))
    comps.append("unbreakable={}")
    comps.append("custom_data={zx:[%s],tags:%s}" % (",".join(zx), json_to_snbt(it["tags"])))
    if it.get("ench"):
        # 依附魔回调的装备必须带上四件套（坑 140）: enchantments + glint 关闭
        #   + tooltip 隐藏 enchantments。少任何一件都会"静默失效"或说明多一行。
        comps.append('enchantments={"fallendream:%s":1}' % it["ench"])
        comps.append("enchantment_glint_override=false")
        comps.append('tooltip_display={hidden_components:["unbreakable","enchantments"]}')
    else:
        comps.append('tooltip_display={hidden_components:["unbreakable"]}')
    # ★ 外观（2026-10-27）：盔甲必须挂 item_model + equippable。
    #   组件顺序与 _gen_armor_visual.py 的 comps() **逐字一致**，否则 _chk_gen_drift 会判漂移。
    #   equippable 是整体替换 ⇒ slot / asset_id / equip_sound 三件必须给全（坑：少一件 = 穿不上/无音效）。
    if it["cat"] == "armor":
        mat = it["base"].split("_")[0]
        comps.append('item_model="fallendream:armor_%s"' % it["eid"])
        comps.append('equippable={slot:"%s",asset_id:"fallendream:armor_%s",equip_sound:"%s"}'
                     % (EQ_SLOT[it["slot"]], it["eid"], ARMOR_SOUND[mat]))
    return "give @s %s[%s]" % (it["base"], ",".join(comps))


def main():
    write = "--write" in sys.argv
    for it in ITEMS:
        d = os.path.join(BASE, it["key"])
        p = os.path.join(d, "give.mcfunction")
        body = "%s\n%s\n" % (it["note"], build(it))
        if not write:
            print("---- %s" % p)
            print(body)
            continue
        os.makedirs(d, exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(body)
        print("[写] %s" % p)


if __name__ == "__main__":
    main()

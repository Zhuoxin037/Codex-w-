# -*- coding: utf-8 -*-
"""扫全包装备，按稀有度与已有粒子语义给出形状接入建议。"""
import io
import re
from collections import Counter
from pathlib import Path

ROOT = Path(r'D:/数据包')
EQ = ROOT / 'fallendream/data/fallendream/function/equipment'
OUT = ROOT / 'outputs/坠梦_特效预览_20261130/接入建议表.md'
CATS = ('sword', 'axe', 'bow', 'staff', 'armor', 'tool')
PART = re.compile(r'(?m)^\s*(?:\$|execute[^\n]*?\brun\s+)?particle\s+([a-z0-9_:]+)')

# 已有粒子的语义 -> 形状
SEMANTIC = [
    (('note', 'sonic_boom', 'amethyst'), 'arc', '音波 / 震荡'),
    (('flame', 'lava', 'fire', 'smoke', 'campfire', 'torch'), 'burst', '火焰 / 爆燃'),
    (('soul', 'sculk', 'witch'), 'veil', '灵魂 / 咒蚀'),
    (('bubble', 'splash', 'water', 'dripping'), 'ripple', '水 / 潮汐'),
    (('snowflake', 'cloud', 'white_ash'), 'ripple', '霜 / 雾'),
    (('end_rod', 'enchant', 'enchanted_hit', 'dragon_breath'), 'ring', '奥术 / 星辉'),
    (('electric_spark', 'crit', 'flash', 'explosion'), 'burst', '雷 / 冲击'),
    (('heart', 'happy_villager', 'totem'), 'ripple', '生机 / 治疗'),
    (('dust',), 'orbit', '染色尘'),
]
# 没有粒子时的兜底
FALLBACK = {
    'bow': ('lance', '远程射击'),
    'armor': ('veil', '被动护体'),
    'staff': ('orbit', '法球环绕'),
    'sword': ('arc', '近战挥砍'),
    'axe': ('sweep', '范围横扫'),
    'tool': ('ring', '道具光环'),
}


def scan(d):
    files = list(d.rglob('*.mcfunction'))
    kinds = Counter()
    safe = 0
    for f in files:
        for line in io.open(f, encoding='utf-8', errors='replace').read().splitlines():
            ks = PART.findall(line)
            if not ks:
                continue
            for k in ks:
                kinds[k.split(':')[-1]] += 1
            s2 = line.strip().lstrip('$')
            if ' at @e' in s2 or ' at @s at' in s2:
                continue
            if 'at @s' in s2 or s2.startswith('particle'):
                safe += 1
    return kinds, sum(kinds.values()), (d / 'visual').is_dir(), safe


HEAL = ('heart', 'happy_villager', 'totem', 'instant')


def suggest(cat, kinds, has_heal=False):
    """先按装备类型定大类，再用粒子语义细分 —— 盔甲不该因为带火焰粒子就成爆发。"""
    if cat == 'armor':
        if has_heal:
            return 'ripple', '生机护甲'
        if any(k in kinds for k in ('enchant', 'end_rod', 'enchanted_hit')):
            return 'veil', '护甲 · 奥术壳'
        return 'veil', '护甲 · 贴身光壳'
    if cat == 'bow':
        return 'lance', '远程弹道'
    if cat == 'tool':
        if any(k in kinds for k in ('flame', 'lava', 'fire')):
            return 'orbit', '道具 · 火焰环'
        return 'ring', '道具光环'
    if cat == 'staff':
        for keys, shape, why in SEMANTIC:
            if any(k in kinds for k in keys):
                return shape, why
        return 'orbit', '法球环绕'
    if cat == 'sword':
        if any(k in kinds for k in ('note', 'sonic_boom')):
            return 'arc', '音波劈斩'
        if any(k in kinds for k in ('flame', 'lava', 'electric_spark')):
            return 'arc', '带元素的劈斩'
        return 'arc', '近战挥砍'
    if cat == 'axe':
        return 'sweep', '范围横扫'
    return 'arc', '近战'


SAFE = re.compile(r'(?m)^\s*(?:\$\s*)?(?:execute\s+at\s+@s\s+)?(?:run\s+)?particle\s')


def main():
    rows = []
    for cat in CATS:
        for d in sorted((EQ / cat).iterdir()):
            if not d.is_dir():
                continue
            g = d / 'give.mcfunction'
            if not g.is_file():
                continue
            s = io.open(g, encoding='utf-8', errors='replace').read()
            m = re.search(r'rarity:"(t\d)"', s)
            tier = m.group(1) if m else 't3'
            nm = re.search(r'item_name=\{"text":"([^"]+)"', s)
            name = nm.group(1) if nm else d.name
            kinds, total, has_vis, safe = scan(d)
            if has_vis:
                state, shape = '已有视觉层', '—'
            elif total >= 20:
                state, shape = '已有重特效', '—'
            else:
                heal = any(k in kinds for k in ('heart', 'totem'))
                shape, why = suggest(cat, kinds, heal)
                state = ('零粒子 → ' if total == 0 else f'仅 {total} 处 → ') + shape
            rows.append(dict(cat=cat, id=d.name, name=name, tier=tier,
                             total=total, state=state, shape=shape, safe=safe,
                             kinds=','.join(list(kinds)[:3])))

    need = [r for r in rows if r['shape'] != '—']
    done = [r for r in rows if r['shape'] == '—']
    lines = ['# 全包装备特效接入建议', '',
             f'- 总计 {len(rows)} 件',
             f'- 已有视觉层 / 重特效，无需改动：**{len(done)} 件**',
             f'- 建议接入形状：**{len(need)} 件**', '',
             '## 按形状汇总', '']
    agg = Counter(r['shape'] for r in need)
    for k, v in agg.most_common():
        lines.append(f'- `{k}` — {v} 件')
    lines += ['', '## 明细（仅列需接入的）', '']
    for tier in ('t5', 't4', 't3', 't2', 't1'):
        grp = [r for r in need if r['tier'] == tier]
        if not grp:
            continue
        lines += [f'### {tier} · {len(grp)} 件', '',
                  '| 装备 | 名称 | 现有粒子 | 可安全换 | 建议 | 原粒子类型 |',
                  '|---|---|---:|---:|---|---|']
        for r in sorted(grp, key=lambda x: (x['cat'], x['id'])):
            lines.append(f"| {r['cat']}/{r['id']} | {r['name']} | {r['total']} | "
                         f"{r['safe']} | `{r['shape']}` | {r['kinds'] or '—'} |")
        lines.append('')
    lines += ['## 已达标，不动', '',
              '| 装备 | 名称 | 档 | 粒子数 | 状态 |', '|---|---|---|---:|---|']
    for r in sorted(done, key=lambda x: (x['cat'], x['id'])):
        lines.append(f"| {r['cat']}/{r['id']} | {r['name']} | {r['tier']} | "
                     f"{r['total']} | {r['state']} |")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    io.open(OUT, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    print(f'总 {len(rows)} 件 / 需接入 {len(need)} / 已达标 {len(done)}')
    print('形状分布:', dict(agg.most_common()))
    print('->', OUT)


if __name__ == '__main__':
    main()

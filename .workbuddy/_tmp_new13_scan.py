# -*- coding: utf-8 -*-
import io, os, glob
base = 'fallendream/data/fallendream/function/equipment'
targets = [
    ('共鸣 chime', 'staff/chime', ['mark:"dream"', 'status.dream']),
    ('痛楚 agony', 'axe/agony', ['mark:"shixin"', 'status.shixin']),
    ('意识与本我 self_mind', 'staff/self_mind', ['mark:"dream"', 'status.dream', 'mark:"shixin"']),
    ('织星 star_weave', 'staff/star_weave', ['mark:"dream"', 'status.dream']),
    ('牺牲 sacrifice', 'sword/sacrifice', ['mark:"shixin"', 'status.shixin']),
    ('共感 empathy', 'sword/empathy', ['mark:"shixin"', 'status.shixin']),
    ('雷楔 thunder_wedge', 'sword/thunder_wedge', ['mark:"yuanhai"', 'status.yuanhai']),
    ('归途 way_back', 'sword/way_back', ['mark:"liuhuo"', 'status.liuhuo', 'unmark']),
    ('虚位 empty_seat', 'sword/empty_seat', ['mark:"dream"', 'status.dream']),
    ('天穹 skyvault', 'axe/skyvault', ['mark:"dream"', 'status.dream']),
    ('幽匿残响 sculk_echo', 'bow/sculk_echo', ['mark:"dream"', 'status.dream']),
    ('调色盘 palette', 'staff/palette', ['mark:"liuhuo"', 'status.liuhuo']),
    ('交响 symphony', 'staff/symphony', ['mark:"dream"', 'status.dream', 'cast']),
]
for label, rel, keys in targets:
    d = os.path.join(base, rel)
    files = sorted(set(glob.glob(d + '/**/*.mcfunction', recursive=True)))
    print('=== %s  (%d 文件: %s)' % (label, len(files), ' '.join(os.path.basename(f) for f in files[:10])))
    for k in keys:
        hit = [os.path.basename(f) for f in files if k in io.open(f, encoding='utf-8').read()]
        print('   %-18s %s' % (k, ','.join(hit[:6]) if hit else '——'))

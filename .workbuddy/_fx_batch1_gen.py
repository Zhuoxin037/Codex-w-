# -*- coding: utf-8 -*-
"""第一批 15 件特效：按机制选形状、按主题色定元素、高频触发走轻量档。
复用 equip_fx_gen2 的形状函数与 emit，配置独立，不碰已完成的 8 件。"""
import io, os, sys, importlib.util

# 复用现有生成器的形状/元素/emit
spec = importlib.util.spec_from_file_location('g2', r'D:/数据包/.workbuddy/equip_fx_gen2.py')
g2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g2)

# ---------------------------------------------------------------- 新增元素（按主题色）
# c=(亮,中,暗) 取自 MC 主题色；aux 按机制；snd 包内已验证
NEW_ELEM = {
    'teal':   dict(c=((0.42, 0.96, 0.96), (0.16, 0.72, 0.72), (0.03, 0.36, 0.38)),
                  aux=['minecraft:electric_spark', 'minecraft:end_rod'],
                  snd=('minecraft:item.trident.thunder', 0.45, 1.3)),
    'gold':   dict(c=((1.00, 0.96, 0.72), (1.00, 0.82, 0.25), (0.55, 0.40, 0.05)),
                  aux=['minecraft:electric_spark', 'minecraft:glow'],
                  snd=('minecraft:item.trident.thunder', 0.45, 1.2)),
    'amber':  dict(c=((1.00, 0.92, 0.62), (1.00, 0.72, 0.16), (0.48, 0.30, 0.03)),
                  aux=['minecraft:flame', 'minecraft:small_flame'],
                  snd=('minecraft:item.firecharge.use', 0.45, 1.0)),
    'night':  dict(c=((0.68, 0.52, 0.92), (0.38, 0.22, 0.62), (0.12, 0.06, 0.24)),
                  # 不用 soul_fire_flame/sculk_soul：原版是青蓝，串暗紫主题
                  aux=['minecraft:witch', 'minecraft:ash', 'minecraft:glow'],
                  snd=('minecraft:block.sculk_catalyst.bloom', 0.40, 0.9)),
    'jade':   dict(c=((0.66, 0.98, 0.58), (0.24, 0.72, 0.22), (0.06, 0.32, 0.08)),
                  # 不用 spore_blossom_air(粉紫)/witch(紫)：会串绿主题
                  aux=['minecraft:composter', 'minecraft:ash', 'minecraft:glow'],
                  snd=('minecraft:block.sweet_berry_bush.break', 0.35, 0.9)),
    'abyss':  dict(c=((0.42, 0.72, 1.00), (0.12, 0.36, 0.78), (0.03, 0.10, 0.36)),
                  aux=['minecraft:nautilus', 'minecraft:current_down'],
                  snd=('minecraft:entity.elder_guardian.curse', 0.40, 0.9)),
    'silver': dict(c=((0.98, 0.99, 1.00), (0.74, 0.80, 0.88), (0.30, 0.34, 0.44)),
                  aux=['minecraft:sweep_attack', 'minecraft:end_rod'],
                  snd=('minecraft:entity.player.attack.sweep', 0.35, 1.1)),
    'blood':  dict(c=((1.00, 0.58, 0.42), (0.72, 0.12, 0.10), (0.30, 0.03, 0.03)),
                  # 不用 crit：原版暴击粒子是淡蓝色十字星
                  aux=['minecraft:soul_fire_flame', 'minecraft:ash'],
                  snd=('minecraft:entity.generic.hurt', 0.30, 1.2)),
}
g2.ELEM.update(NEW_ELEM)

# ---------------------------------------------------------------- 第一批配置
# (装备id, 显示名, 稀有度, 形状, 元素, 触发函数列表, 轻量)
# 形状按机制：雷=lance/pillar, 火=ignite/veil, 领域=sigil(清晰三层圈),
#            暗=burst/orbit, 海=vortex/orbit, 斩=sweep/arc, 时停=cadence
VARIANTS = {
    'staff/begonia': 'vortex',
    'staff/long_night': 'night',
    'staff/apocalypse': 'reveal',
}
# 只做精器(t3)/秘器(t4)：常器/异器/禁器等超限后再考虑。
BATCH = [
    # 雷系：雷楔释放闪电
    ('sword/thunder_wedge','雷楔',       3, 'pillar', 'gold',   ['strike'],            True),
    # 火系：挨打点燃(轻量) / 平A范围点燃(轻量)
    ('armor/blaze_armor',  '焱',         3, 'veil',   'fire',   ['hurt'],              True),
    ('sword/tinder',       '火种',       4, 'ignite', 'amber',  ['hit'],               True),
    # 暗系领域 / 消耗回血 / 点杀
    ('staff/long_night',   '长夜',       4, 'sigil',  'night',  ['skill'],             False),
    ('armor/purge_fire',   '涤火',       3, 'ripple', 'holy',   ['hurt'],              True),
    ('staff/gu_poison',    '蛊毒',       4, 'fang',   'jade',   ['skill'],             False),
    ('armor/lethe_shore',  '沉溺忘川彼岸',4,'burst',  'night',  ['end_lethe'],         True),
    # 海系漩涡
    ('staff/begonia',      '海棠',       4, 'sigil',  'abyss',  ['skill'],             False),
    # 灾示 / 影矢
    ('staff/apocalypse',   '启示录',     4, 'sigil',  'holy',   ['reveal_go'],         False),
    ('bow/dark_sun',       '黯日',       4, 'lance',  'blood',  ['volley'],            True),
]

# 同一件装备的额外触发点：(函数, 形状, 轻量, 调用行模板)
# 蛊毒是点杀：施法吐毒牙，普攻命中/每秒发作在目标身上钉「噬心」。
# ball_hit 的执行者是法球，目标在 zx.ball_hit 标签上，必须 as 过去再 at。
EXTRA_WIRE = {
    'staff/gu_poison': [
        ('ball_hit', 'fang_mark', True,
         'execute as @e[tag=zx.ball_hit,distance=0..] at @s rotated ~ 0 '
         'run function fallendream:equip/fx/gu_poison/fang_mark'),
        ('gp_tick', 'fang_mark', True,
         'execute at @s rotated ~ 0 run function fallendream:equip/fx/gu_poison/fang_mark'),
    ],
}
MARK = '# [特效] 按机制接入（精器/秘器）'

# ---------------------------------------------------------------- 生成 + 接线
FN_ROOT = r'D:/数据包/fallendream/data/fallendream/function'


def wire(eq, fn, call):
    """把特效调用行插到触发函数末尾（幂等）。"""
    fp = os.path.join(FN_ROOT, 'equipment', *eq.split('/'), fn + '.mcfunction')
    if not os.path.isfile(fp):
        print('  !! 缺函数', fp)
        return
    t = io.open(fp, encoding='utf-8').read()
    if call in t:
        return
    lines = t.split('\n')
    idx = max(i for i, x in enumerate(lines) if x.strip() and not x.lstrip().startswith('#'))
    lines.insert(idx + 1, '\n' + MARK + '\n' + call)
    with io.open(fp, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines))


total_l = total_p = 0
manifest = []
for eq, cn, tier, shape, el, fns, light in BATCH:
    equip = eq.split('/')[1]
    l, p = g2.emit(equip, shape, el, tier, cn, light=light, quiet=True,
                   variant=VARIANTS.get(eq, ''))
    total_l += l; total_p += p
    manifest.append(dict(id=eq, name=cn, shape=shape, el=el, tier=tier,
                         light=light, lines=l, points=p, triggers=fns))
    for fn in fns:
        wire(eq, fn,
             'execute at @s rotated ~ 0 run function fallendream:equip/fx/%s/%s'
             % (equip, shape))
    extra = []
    for fn, eshape, elight, call in EXTRA_WIRE.get(eq, []):
        el2 = el if eshape == 'fang_mark' else el
        l2, p2 = g2.emit(equip, eshape, el2, tier, cn, light=elight, quiet=True)
        total_l += l2; total_p += p2
        wire(eq, fn, call)
        extra.append(dict(fn=fn, shape=eshape, lines=l2, points=p2))
    manifest[-1]['extra'] = extra
    print('  %-16s %-8s %-8s t%d  %2d条/%3d点 %s%s' %
          (equip, cn, shape, tier, l, p, '轻量' if light else '',
           (' + ' + ','.join(x['shape'] for x in extra)) if extra else ''))

with io.open(r'D:/数据包/.workbuddy/_fx_batch1_manifest.json', 'w', encoding='utf-8', newline='\n') as f:
    import json
    json.dump(manifest, f, ensure_ascii=False, indent=1)
print('\n共 %d 函数 %d 粒子点' % (len(BATCH), total_p))

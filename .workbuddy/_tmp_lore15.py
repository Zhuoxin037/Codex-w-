# -*- coding: utf-8 -*-
"""批量给 13 把武器的基础版 lore 补联动句 —— 逐个调 _lore_edit.py（成熟工具，自带合并+重排）"""
import subprocess, sys, io, re

BASE = 'fallendream/data/fallendream/function/equipment/'

EDITS = [
    ('axe/sunken_weight',
     '持续（层数）秒。',
     '持续（层数）秒。若受伤的生物附有「噬心」，则消耗其「噬心」。每消耗一个生物的「噬心」，自身恢复 1 层「砣」。'),
    ('axe/anion',
     '×0.1 的伤害。',
     '×0.1 的伤害。若目标附有「渊海」，且其 4 格内还有其他生物，则消耗其「渊海」，并对其中最近的一个再释放一道闪电，造成相同的伤害。'),
    ('axe/draught',
     '持续 10 秒。',
     '持续 10 秒。期间攻击生命比例高于自身的生物时，使其附加「噬心」。'),
    ('staff/magic_theory',
     '并施加 3 秒虚弱Ⅱ。',
     '并施加 3 秒虚弱Ⅱ。若第二发命中时该生物附有「白昼梦」，则消耗其「白昼梦」，将这次爆炸提前到第二发。'),
    ('bow/pierce',
     '×0.03 的伤害。',
     '×0.03 的伤害。箭矢命中第一个附有「噬心」的生物时，消耗其「噬心」，返还本次消耗的法球。'),
    ('axe/anchor',
     '并击飞 2 格。',
     '并击飞 2 格。被沉锚锁定的生物附加「渊海」。'),
    ('sword/mirrored_scene',
     '并额外附加两层侵蚀。',
     '并使其附加「白昼梦」与两层「侵蚀」。'),
    ('staff/late_court',
     '处于缓慢状态的生物',
     '处于缓慢状态或附有「渊海」的生物'),
    ('axe/grave_tablet',
     '该次伤害提高80%。',
     '该次伤害提高80%，并使其附加「噬心」。'),
    ('sword/crescent',
     '+基础攻击力 ×4 的伤害，',
     '+基础攻击力 ×4 的伤害，并使其附加「白昼梦」，'),
    ('staff/final_revelation',
     '×0.2 的伤害。',
     '×0.2 的伤害。若这次受击的生物附有「流火」，则将其转化为「夜火」。'),
    ('staff/indwell',
     '（X 为消耗层数）。',
     '（X 为消耗层数）。若宿主在寄宿开始时附有「白昼梦」，则消耗且寄宿时间延长 8 秒。'),
]


def main(apply=True):
    for d, old, new in EDITS:
        p = BASE + d + '/give.mcfunction'
        before = io.open(p, encoding='utf-8').read()
        txt = ''.join(re.findall(r'"text":"([^"]*)"', before))
        if new in txt:
            print('  = 已含  %s' % d)
            continue
        cmd = [sys.executable, '-u', '.workbuddy/_lore_edit.py', p, old + '=>' + new]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
        out = (r.stdout or '') + (r.stderr or '')
        print('  %-24s %s' % (d, out.strip().splitlines()[-1] if out.strip() else '(无输出)'))
        after = io.open(p, encoding='utf-8').read()
        txt2 = ''.join(re.findall(r'"text":"([^"]*)"', after))
        print('      -> 校验:', 'OK' if new in txt2 else '!! 未写入')


if __name__ == '__main__':
    main()

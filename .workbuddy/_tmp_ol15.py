# -*- coding: utf-8 -*-
"""6 把超限 lore 补联动句 —— 逐个调 _oldef_edit.py"""
import subprocess, sys, io

LOAD = 'fallendream/data/fallendream/function/overlimit/def/load.mcfunction'

EDITS = [
    ('pierce',
     '持续 5 秒。',
     '持续 5 秒。箭矢命中第一个附有「噬心」的生物时，消耗其「噬心」，返还本次消耗的法球。'),
    ('magic_theory',
     '保存 12 秒；每个目标在同一轮导轨中最多触发一次三发追加爆炸。',
     '保存 12 秒。'),
    ('magic_theory',
     '并施加 3 秒虚弱Ⅱ，之后补充一颗「导轨」。',
     '并施加 3 秒虚弱Ⅱ，随后补充一枚「导轨」。若第二发命中时该生物附有「白昼梦」，则消耗其「白昼梦」并提前触发爆炸。每次爆炸后重新计算该生物的命中次数。'),
    ('anion',
     '×0.12的伤害，1 秒后再释放闪电并对其相当于自身最大魔力值 ×0.08 的伤害。',
     '×0.12 的伤害。若目标附有「渊海」，且其 4 格内还有其他生物，则消耗其「渊海」，并对其中最近的一个再释放一道闪电，造成相同的伤害。1 秒后，对这些最初选中的生物再释放一次闪电，造成相当于自身最大魔力值 ×0.08 的伤害。'),
    ('pour_sack',
     '则再对其 5 格内的全部生物造成相等的固定伤害。',
     '则再对其 5 格内的全部生物造成相等的固定伤害，并使钉子命中的生物附加「噬心」。'),
    ('draught',
     '持续 10 秒且最多触发四次。',
     '持续 10 秒且最多触发四次。两种效果持续期间，攻击生命比例高于自身的生物时，使其附加「噬心」。'),
    ('anchor',
     '之后在 4秒内可以再次使用技能并回到原处。',
     '之后在 4秒内可以再次使用技能并回到原处。被沉锚锁定的生物附加「渊海」。'),
]


def main():
    for oid, old, new in EDITS:
        cmd = [sys.executable, '-u', '.workbuddy/_oldef_edit.py', LOAD, oid, old + '=>' + new]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
        out = ((r.stdout or '') + (r.stderr or '')).strip()
        print('  %-14s %s' % (oid, out.splitlines()[-1] if out else '(无输出)'))


if __name__ == '__main__':
    main()

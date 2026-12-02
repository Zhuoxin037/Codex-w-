# -*- coding: utf-8 -*-
"""_lore_write.py —— 用一份 spec 整段重写某个 lore 数组(并按 37 宽重排)

【为什么】
  _lore_edit.py 只能做「子串替换」，改不了**结构**（删一段、并段、加一段）。
  需要整段重写时用它：把新内容写成 JSON spec，交给 lore_fmt.rebuild 折行。

【用法】
  # ① 装备 give.mcfunction 里的第 1 个 lore 数组
  python .workbuddy/_lore_write.py <文件> <spec.json> [--idx 1]

  # ② overlimit/def/load.mcfunction 里 oldef."<id>" 那条
  python .workbuddy/_lore_write.py <文件> <spec.json> --oldef ballad

  # 只预览不写
  python .workbuddy/_lore_write.py <文件> <spec.json> --oldef ballad --dry

【spec.json 段落类型】
  {"k":"rarity","text":"精器 · 法杖 · 通用"}      -> 稀有度眉批(aqua/bold)
  {"k":"title","text":"✦ 主动技能"}                -> 小标题(gold/bold)
  {"k":"num","a":"魔力","av":"250","b":"冷却","bv":"30 秒"}  -> 拼色数值行
  {"k":"body","text":"……"}                          -> 灰色正文
  {"k":"blank"}                                     -> 空行(" ")
"""
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lore_fmt as L


def fab(item):
    k = item.get('k', 'body')
    if k == 'blank':
        return {"text": " ", "italic": False}
    if k == 'rarity':
        return {"text": item['text'], "color": item.get('color', 'aqua'), "bold": True, "italic": False}
    if k == 'title':
        return {"text": item['text'], "color": item.get('color', 'gold'), "bold": True, "italic": False}
    if k == 'num':
        return {"text": "", "italic": False, "extra": [
            {"text": item['a'] + " ", "color": "gray"},
            {"text": item['av'], "color": "aqua"},
            {"text": "   ·   ", "color": "dark_gray"},
            {"text": item['b'] + " ", "color": "gray"},
            {"text": item['bv'], "color": "yellow"},
        ]}
    if k == 'num1':
        # 只有一个数/一串数的数值行(例: 寒鸦「魔力 20 / 50 / 120 / 320」)
        return {"text": "", "italic": False, "extra": [
            {"text": item['a'] + " ", "color": "gray"},
            {"text": item['av'], "color": item.get('avc', 'aqua')},
        ]}
    if k == 'note':
        # 数值行下面那行小字注释(例: （按「冰凌」层数）)
        return {"text": "", "italic": False, "extra": [
            {"text": item['text'], "color": item.get('color', 'dark_gray')},
        ]}
    return {"text": item['text'], "color": item.get('color', 'gray'), "italic": False}


def find_array(text, argv):
    if '--oldef' in argv:
        oid = argv[argv.index('--oldef') + 1]
        i = text.find('oldef."%s"' % oid)
        if i < 0:
            raise SystemExit('找不到 oldef.%s' % oid)
        j = text.find('lore:', i)
        b = text.index('[', j)
        return b, L._find_array(text, b)
    idx = 1
    if '--idx' in argv:
        idx = int(argv[argv.index('--idx') + 1])
    pos = 0
    n = 0
    while True:
        m = L.LORE_RE.search(text, pos)
        if not m:
            raise SystemExit('文件里没有第 %d 个 lore 数组' % idx)
        b = text.index('[', m.start())
        e = L._find_array(text, b)
        n += 1
        if n == idx:
            return b, e
        pos = e + 1


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    path = argv[1]
    spec_path = argv[2]
    dry = '--dry' in argv
    spec = json.load(io.open(spec_path, encoding='utf-8'))
    text = io.open(path, encoding='utf-8').read()
    b, e = find_array(text, argv)
    lore = [fab(x) for x in spec]
    new = L.rebuild(lore, 37)
    out = text[:b] + L.json_to_snbt(new) + text[e + 1:]
    if dry:
        print('（预览）段落 %d 条，文件%s' % (len(spec), '有变化' if out != text else '无变化'))
        for x in new:
            t = x.get('text', '')
            for y in (x.get('extra') or []):
                t += y.get('text', '')
            print('  |', t)
        return 0
    if out != text:
        io.open(path, 'w', encoding='utf-8', newline='').write(out)
    print('✓ %s：写入 %d 段' % (os.path.basename(path), len(spec)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

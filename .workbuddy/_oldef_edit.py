# -*- coding: utf-8 -*-
"""_oldef_edit.py —— 对 overlimit/def/load.mcfunction 里 oldef."<id>" 的 lore 做子串替换

【为什么】_lore_edit.py 只认装备 give 里的 lore 数组，不认 oldef 条目；
  _lore_write.py 能写 oldef 但要整段 spec（改一句话不值当）。
  这里补中间那档：只改字，结构不动。

【用法】
  python .workbuddy/_oldef_edit.py <load.mcfunction> <id> "旧=>新" ["旧=>新" ...]
  python .workbuddy/_oldef_edit.py <load.mcfunction> <id> "旧=>新" --dry

【注意】和 _lore_edit.py 一样：`=>` 是分隔符，新旧串里都**不能**再出现 `=>`。
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lore_fmt as L
from _lore_edit import walk, merge_body


def main(argv):
    if len(argv) < 4:
        print(__doc__)
        return 2
    path = argv[1]
    oid = argv[2]
    subs = []
    dry = False
    for a in argv[3:]:
        if a == '--dry':
            dry = True
        elif '=>' in a:
            old, new = a.split('=>', 1)
            subs.append((old, new))
        else:
            print('参数看不懂: %r' % a)
            return 2
    if not subs:
        print('没有要做的事')
        return 2

    text = io.open(path, encoding='utf-8').read()
    i = text.find('oldef."%s"' % oid)
    if i < 0:
        raise SystemExit('找不到 oldef.%s' % oid)
    j = text.find('lore:', i)
    b = text.index('[', j)
    e = L._find_array(text, b)
    lore = L.snbt_to_json(text[b:e + 1])
    if isinstance(lore, list):
        lore = merge_body(lore)

    hit = [0]

    def fn(s):
        for old, new in subs:
            if old in s:
                hit[0] += s.count(old)
                s = s.replace(old, new)
        return s

    walk(lore, fn)
    if hit[0] == 0:
        print('✗ 一处都没替换上 —— 旧串和文件里的文字对不上')
        return 1
    new_lore = L.rebuild(lore, 37)
    out = text[:b] + L.json_to_snbt(new_lore) + text[e + 1:]
    if dry:
        print('（预览）替换 %d 处；文件%s' % (hit[0], '有变化' if out != text else '无变化'))
        return 0
    if out != text:
        io.open(path, 'w', encoding='utf-8', newline='').write(out)
    print('✓ oldef.%s：替换 %d 处' % (oid, hit[0]))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

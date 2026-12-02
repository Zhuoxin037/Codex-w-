# -*- coding: utf-8 -*-
"""_lore_dump.py —— 把 .mcfunction 里每个 lore 数组打印成纯文本(带序号与折行标记)

用法:
  python .workbuddy/_lore_dump.py <文件> [序号]
  不给序号 = 全部打印; 给序号 = 只打印第 N 个(1 起)。

只读，不改文件。给 20 多把武器逐条核对描述用。
"""
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lore_fmt as L


def plain(e):
    if not isinstance(e, dict):
        return str(e)
    s = e.get('text', '')
    for x in (e.get('extra') or []):
        s += plain(x)
    return s


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    path = argv[1]
    only = int(argv[2]) if len(argv) > 2 else 0
    text = io.open(path, encoding='utf-8').read()
    pos = 0
    n = 0
    while True:
        m = L.LORE_RE.search(text, pos)
        if not m:
            break
        b = text.index('[', m.start())
        e = L._find_array(text, b)
        n += 1
        if not only or only == n:
            lore = L.snbt_to_json(text[b:e + 1])
            line = b and text.count('\n', 0, b) + 1
            print('===== 数组 #%d  (行 %d) =====' % (n, line))
            if isinstance(lore, list):
                for i, ent in enumerate(lore, 1):
                    print('%2d| %s' % (i, plain(ent)))
            else:
                print(lore)
        pos = e + 1
    print('（共 %d 个 lore 数组）' % n)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

# -*- coding: utf-8 -*-
"""_oldef_dump.py —— 打印 overlimit/def/load.mcfunction 里某条 oldef 的 lore 纯文本

用法: python .workbuddy/_oldef_dump.py <id> [文件]
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lore_fmt as L

PATH = 'fallendream/data/fallendream/function/overlimit/def/load.mcfunction'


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
    oid = argv[1]
    path = argv[2] if len(argv) > 2 else PATH
    text = io.open(path, encoding='utf-8').read()
    key = 'oldef."%s"' % oid
    i = text.find(key)
    if i < 0:
        print('找不到 %s' % oid)
        return 1
    line_no = text.count('\n', 0, i) + 1
    j = text.find('lore:', i)
    if j < 0:
        print('%s 没有 lore' % oid)
        return 1
    b = text.index('[', j)
    e = L._find_array(text, b)
    lore = L.snbt_to_json(text[b:e + 1])
    print('===== oldef.%s (行 %d) =====' % (oid, line_no))
    for k, ent in enumerate(lore, 1):
        print('%2d| %s' % (k, plain(ent)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

# -*- coding: utf-8 -*-
"""_lore_edit.py —— 就地改写 .mcfunction 里的 lore 文本，并按 37 宽自动重排
==========================================================================
【为什么】改一句描述会让整段折行错位；手拼 {"text":...} 必然把行长写乱。
  本脚本只做三件事: 解析 lore 数组 -> 在 text 字段里做子串替换 -> 交
  lore_fmt.rebuild 重排 -> 原地写回。文件其余字节一个不动。

【用法】
  python .workbuddy/_lore_edit.py <文件> "旧=>新" ["旧=>新" ...]
  python .workbuddy/_lore_edit.py <文件> --reflow          # 只重排不改字
  python .workbuddy/_lore_edit.py <文件> "旧=>新" --dry     # 只打印 diff 计数

【注意】
  · 替换是**全 lore 数组内**的纯文本替换，不看哪一行，所以旧串要给够上下文。
  · 「=>」两边的引号/空格原样保留，别自己加空格。
"""
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lore_fmt as L


def walk(o, fn):
    """递归改 dict/list 里的 text 字段"""
    if isinstance(o, dict):
        if 'text' in o and isinstance(o['text'], str):
            o['text'] = fn(o['text'])
        for v in o.values():
            if isinstance(v, (dict, list)):
                walk(v, fn)
    elif isinstance(o, list):
        for v in o:
            walk(v, fn)


def merge_body(lore):
    """把连续的灰色正文条目合并成一条 —— 原文件是按旧宽度硬切的，
    不先合并就永远匹配不到跨行的整句。空行/小标题/拼色数值行各自独立。"""
    out = []
    buf = None

    def flush():
        nonlocal buf
        if buf is not None:
            out.append(buf)
            buf = None

    for e in lore:
        if not isinstance(e, dict):
            flush()
            out.append(e)
            continue
        t = e.get('text', '')
        plain = ('extra' not in e and not e.get('bold')
                 and t not in (' ', '') and not t.startswith('●'))
        if plain:
            if buf is None:
                buf = dict(e)
                buf['text'] = t
            else:
                buf['text'] += t
        else:
            flush()
            out.append(e)
    flush()
    return out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    path = argv[1]
    subs = []
    reflow = False
    dry = False
    for a in argv[2:]:
        if a == '--reflow':
            reflow = True
        elif a == '--dry':
            dry = True
        elif '=>' in a:
            old, new = a.split('=>', 1)
            subs.append((old, new))
        else:
            print('参数看不懂: %r' % a)
            return 2

    text = io.open(path, encoding='utf-8').read()
    if not reflow and not subs:
        print('没有要做的事')
        return 2

    hit = [0]
    out = []
    pos = 0
    n_arr = 0
    while True:
        m = L.LORE_RE.search(text, pos)
        if not m:
            out.append(text[pos:])
            break
        b = text.index('[', m.start())
        e = L._find_array(text, b)
        out.append(text[pos:b])
        raw = text[b:e + 1]
        lore = L.snbt_to_json(raw)

        def fn(s):
            for old, new in subs:
                if old in s:
                    hit[0] += s.count(old)
                    s = s.replace(old, new)
            return s

        if isinstance(lore, list):
            lore = merge_body(lore)
        walk(lore, fn)
        new_lore = L.rebuild(lore, 37)
        out.append(L.json_to_snbt(new_lore))
        n_arr += 1
        pos = e + 1

    if len(subs) and hit[0] == 0:
        print('✗ 一处都没替换上 —— 旧串和文件里的文字对不上')
        return 1

    new_text = ''.join(out)
    if dry:
        print('lore 数组 %d 个；替换 %d 处；文件%s' % (n_arr, hit[0], '有变化' if new_text != text else '无变化'))
        return 0

    if new_text != text:
        io.open(path, 'w', encoding='utf-8', newline='').write(new_text)
    print('✓ %s：数组 %d 个，替换 %d 处%s' % (os.path.basename(path), n_arr, hit[0], '' if new_text != text else '（无实际变化）'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

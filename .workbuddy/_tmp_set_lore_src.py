# -*- coding: utf-8 -*-
"""临时: 把生成器里某个 lore 段落整块替换成新的单段调用
用法: python .workbuddy/_tmp_set_lore_src.py <文件> <特征词> <新文本>
      （原调用必须是 P(...)/B(...)/L(...) 之一，整块替换为 <同函数>('新文本')）
"""
import io
import sys


def find_block(text, needle):
    j = text.find(needle)
    if j < 0:
        return None
    k = -1
    fn = ''
    for cand in ('P(', 'B(', 'L(', 'T(', 'S(', 'C('):
        p = text.rfind(cand, 0, j)
        if p > k:
            k, fn = p, cand
    if k < 0:
        return None
    depth = 0
    p = k + 1
    while p < len(text):
        c = text[p]
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
            if depth == 0:
                break
        p += 1
    return k, p + 1, fn


def main(argv):
    path, needle, new = argv[1], argv[2], argv[3]
    if "'" in new:
        raise SystemExit('新文本里不能有 ASCII 单引号')
    t = io.open(path, encoding='utf-8').read()
    r = find_block(t, needle)
    if not r:
        raise SystemExit('找不到: %s' % needle)
    k, e, fn = r
    old = t[k:e]
    t = t[:k] + "%s('%s')" % (fn, new) + t[e:]
    io.open(path, 'w', encoding='utf-8', newline='').write(t)
    print('✓ %s  %s 块已替换（原 %d 字符）' % (path.split('/')[-1], fn.strip('('), len(old)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

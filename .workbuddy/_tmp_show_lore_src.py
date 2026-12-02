# -*- coding: utf-8 -*-
"""临时: 打印生成器里某个 lore 段落调用的完整源码块(便于精确替换)
用法: python .workbuddy/_tmp_show_lore_src.py <文件> <特征词> [特征词2 ...]
"""
import io
import sys


def blocks(text, needle):
    out = []
    i = 0
    while True:
        j = text.find(needle, i)
        if j < 0:
            break
        # 往前找最近的 P( 或 B( 或 L(
        k = max(text.rfind('P(', 0, j), text.rfind('B(', 0, j),
                text.rfind('L(', 0, j), text.rfind('T(', 0, j))
        if k < 0:
            i = j + 1
            continue
        # 从 k 开始做括号平衡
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
        out.append((k, text[k:p + 1]))
        i = p + 1
    return out


def main(argv):
    path = argv[1]
    t = io.open(path, encoding='utf-8').read()
    for needle in argv[2:]:
        bs = blocks(t, needle)
        print('##### %s  (%d 处)' % (needle, len(bs)))
        for k, b in bs:
            line = t.count('\n', 0, k) + 1
            print('--- 行 %d ---' % line)
            print(b)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

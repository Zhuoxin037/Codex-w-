# -*- coding: utf-8 -*-
"""对比两份文档：审阅稿(已落地 30 把) vs 合稿(59 把)，找出同一武器正文的差异。"""
import io, re, sys

A = '地图设计/甜梦回廊_密林_20261119/坠梦_武器五大标签_技能文本审阅_2026-11-27.md'
B = '地图设计/甜梦回廊_密林_20261119/坠梦_武器五大标签_技能合稿_2026-11-27.md'


def split(path):
    s = io.open(path, encoding='utf-8').read()
    lines = s.split('\n')
    out = {}
    cur = None
    buf = []
    for ln in lines:
        m = re.match(r'^### (\S+)\s*$', ln)
        if m:
            if cur:
                out[cur] = '\n'.join(buf).strip()
            cur = m.group(1)
            buf = []
        elif re.match(r'^## ', ln):
            if cur:
                out[cur] = '\n'.join(buf).strip()
            cur = None
            buf = []
        elif cur:
            buf.append(ln)
    if cur:
        out[cur] = '\n'.join(buf).strip()
    return out


def norm(t):
    t = re.sub(r'[\s]+', '', t)
    t = t.replace('“', '"').replace('”', '"').replace('，', ',')
    return t


a = split(A)
b = split(B)
print('审阅稿 %d 节, 合稿 %d 节' % (len(a), len(b)))
print('审阅稿有而合稿无:', [k for k in a if k not in b])
print()
for k in a:
    if k not in b:
        continue
    if norm(a[k]) != norm(b[k]):
        print('#### 差异: %s' % k)
        # 找第一处不同
        na, nb = norm(a[k]), norm(b[k])
        i = 0
        while i < min(len(na), len(nb)) and na[i] == nb[i]:
            i += 1
        print('  审阅稿: ...%s' % na[max(0, i - 30):i + 60])
        print('  合  稿: ...%s' % nb[max(0, i - 30):i + 60])
        print()

# -*- coding: utf-8 -*-
"""临时: 按真实流程把 give 重生成到**磁盘**
(生成器 8 个 -> _gen_rarity 后处理 -> lore_fmt 折行迭代到不动点)。
用法: python .workbuddy/_tmp_regen_disk.py
"""
import importlib.util, io, os, sys

ROOT = r'D:\数据包'
DISK = os.path.join(ROOT, 'fallendream', 'data', 'fallendream', 'function', 'equipment')
GENERATORS = ('_gen_batch5.py', '_gen_batch6.py', '_gen_batch7.py', '_gen_new42.py',
              '_gen_batch17.py', '_gen_batch18.py', '_gen_batch13_give.py', '_gen_batch20.py',
              '_gen_rarity.py')


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


lf = _load(os.path.join(ROOT, '.workbuddy', 'lore_fmt.py'), 'lf_regen')
for gf in GENERATORS:
    gen = _load(os.path.join(ROOT, '.workbuddy', gf), gf[:-3] + '_rg')
    gen.BASE = DISK
    _argv = sys.argv[:]
    sys.argv = [gf, '--write']
    try:
        gen.main()
    finally:
        sys.argv = _argv

n = 0
for dp, _d, fs in os.walk(DISK):
    for f in fs:
        if not f.endswith('.mcfunction'):
            continue
        p = os.path.join(dp, f)
        for _ in range(20):
            src = io.open(p, encoding='utf-8').read()
            new, _nn = lf.patch_text(src, 37)
            if new == src:
                break
            io.open(p, 'w', encoding='utf-8', newline='\n').write(new)
        else:
            raise SystemExit('[错误] lore_fmt 20 遍未收敛: %s' % p)
        n += 1
print('lore_fmt 规范化 %d 个文件' % n)

# -*- coding: utf-8 -*-
"""按用户裁决把特效范围收窄到精器(t3)/秘器(t4)。

做三件事（全部幂等、可回滚）：
  1. 删掉旧的「批量第一批」标记块及其调用行（稍后由 _fx_batch1_gen.py 重插新版）。
  2. 删掉指向 t1/t2/t5 装备的裸调用行（旧批次接的）。
  3. 备份并移除 t1/t2/t5 的特效函数文件（只撤接入，备份留着随时恢复）。
"""
import io
import os
import shutil

ROOT = r'D:/数据包'
FN = os.path.join(ROOT, 'fallendream/data/fallendream/function')
FX = os.path.join(FN, 'equip/fx')
BAK = os.path.join(ROOT, '.workbuddy/_fx_retired_20261130')

OLD_MARK = '# [特效] 按机制接入（批量第一批）'
# 常器/异器/禁器：等超限版再做
RETIRED = ['thunderrod', 'rebound', 'fissure', 'aurora_dream',
           'air_step', 'gather_energy', 'pyre', 'thunderclap']

changed = []
eqroot = os.path.join(FN, 'equipment')
for base, _dirs, files in os.walk(eqroot):
    for name in files:
        if not name.endswith('.mcfunction'):
            continue
        fp = os.path.join(base, name)
        lines = io.open(fp, encoding='utf-8').read().split('\n')
        out = []
        skip_call = False
        hit = False
        for ln in lines:
            if ln.strip() == OLD_MARK:
                hit = True
                skip_call = True
                continue
            if skip_call:
                skip_call = False
                if 'run function fallendream:equip/fx/' in ln:
                    if out and not out[-1].strip():
                        out.pop()
                    hit = True
                    continue
            if ('run function fallendream:equip/fx/' in ln
                    and any(('/fx/%s/' % e) in ln for e in RETIRED)):
                if out and not out[-1].strip():
                    out.pop()
                hit = True
                continue
            out.append(ln)
        if hit:
            # 收尾去掉连续两个空行
            while len(out) >= 2 and not out[-1].strip() and not out[-2].strip():
                out.pop()
            with io.open(fp, 'w', encoding='utf-8', newline='\n') as f:
                f.write('\n'.join(out))
            changed.append(os.path.relpath(fp, FN).replace('\\', '/'))

print('接线清理 %d 个函数' % len(changed))
for p in changed:
    print('  -', p)

# 备份并移除特效函数文件
os.makedirs(BAK, exist_ok=True)
moved = 0
for equip in RETIRED:
    src = os.path.join(FX, equip)
    if not os.path.isdir(src):
        continue
    for name in sorted(os.listdir(src)):
        if not name.endswith('.mcfunction'):
            continue
        dst_dir = os.path.join(BAK, equip)
        os.makedirs(dst_dir, exist_ok=True)
        src_f = os.path.join(src, name)
        dst_f = os.path.join(dst_dir, name)
        shutil.copy2(src_f, dst_f)
        os.remove(src_f)
        moved += 1
        print('  fx -> 备份:', equip + '/' + name)
    if not os.listdir(src):
        os.rmdir(src)

print('特效函数移出 %d 个（备份在 %s）' % (moved, BAK))

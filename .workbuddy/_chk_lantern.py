"""扫描地图数据包里所有「挂着的灯笼」，检查上方是否有真正的支撑方块。

判定：
  · hanging=true 的灯笼：上方必须是完整方块（不能是 air / 上半砖 / 树叶 / 锁链 / 玻璃板 等）
  · 站立的灯笼：下方必须是完整方块
只解析同一个 .mcfunction 里的 setblock / fill，够覆盖「房间自己建的结构」。
"""
import io, os, re, sys
from itertools import product

FULL_OK = re.compile(r'^(?!.*(?:slab|stairs|leaves|chain|pane|bars|wall|fence|carpet|'
                     r'lantern|torch|pot|flower|grass|fern|vine|candle|sign|banner|'
                     r'pressure_plate|button|tripwire|rail|door|trapdoor|scaffolding))')
BAD_ABOVE = ('air', 'cave_air', 'void_air', 'light', 'barrier', 'chain')


def parse_block(token):
    name = token.split('[')[0].replace('minecraft:', '')
    return name, token


def coords(line):
    m = re.match(r'(?:setblock|fill)\s+(~?-?\d*)\s+(~?-?\d*)\s+(~?-?\d*)\s+(~?-?\d*)?\s*(~?-?\d*)?\s*(~?-?\d*)?\s+(\S+)', line)
    if not m:
        return None
    return m


def num(tok):
    if tok is None:
        return None
    if '~' in tok:
        return 0 if tok.strip('~') == '' else int(tok.strip('~'))
    return int(tok)


def load(files):
    world = {}
    lamps = []
    for path in files:
        world.clear()
        lamps.clear()
        for raw in io.open(path, encoding='utf-8', errors='ignore'):
            line = raw.strip()
            if not line or line.startswith('#'):
                continue
            m = coords(line)
            if not m:
                continue
            a = [num(m.group(i)) for i in (1, 2, 3)]
            b = [num(m.group(i)) for i in (4, 5, 6)]
            token = m.group(7)
            name, full = parse_block(token)
            if b[0] is None:
                world[tuple(a)] = full
                if 'lantern' in name:
                    lamps.append((tuple(a), full, path))
                continue
            for pos in product(range(min(a[0], b[0]), max(a[0], b[0]) + 1),
                               range(min(a[1], b[1]), max(a[1], b[1]) + 1),
                               range(min(a[2], b[2]), max(a[2], b[2]) + 1)):
                world[pos] = full
                if 'lantern' in name:
                    lamps.append((pos, full, path))
        for (x, y, z), full, p in lamps:
            hanging = 'hanging=true' in full
            nb = world.get((x, y + 1 if hanging else y - 1, z), 'air')
            nname = nb.split('[')[0].replace('minecraft:', '')
            if hanging:
                ok = nname not in BAD_ABOVE and FULL_OK.match(nb) and '[type=top]' not in nb
            else:
                ok = nname not in BAD_ABOVE and FULL_OK.match(nb) and '[type=bottom]' not in nb
            if not ok:
                yield (os.path.relpath(p, sys.argv[1]), (x, y, z), full if False else full , nb)


if __name__ == '__main__':
    root = sys.argv[1]
    files = [os.path.join(dp, fn) for dp, _, fs in os.walk(root) for fn in fs
             if fn.endswith('.mcfunction')]
    bad = list(load(files))
    print('扫描', len(files), '个函数，可疑灯笼', len(bad))
    for p, pos, _, nb in bad[:60]:
        print('  %-70s %s  上方/下方=%s' % (p[-70:], pos, nb[:40]))

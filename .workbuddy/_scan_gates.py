"""扫描存档里的门板实体与 barrier，核对木门是否完整盖住门洞。"""
import io, os, sys, zlib, struct, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _nbtread import R

def parse(raw):
    r = R(raw)
    t = r.u1()
    r.st()
    return r.payload(t)

def chunks(path):
    data = open(path, 'rb').read()
    if len(data) < 8192:
        return
    for i in range(1024):
        off = struct.unpack_from('>I', data, i * 4)[0] >> 8
        if off == 0:
            continue
        pos = off * 4096
        if pos + 5 > len(data):
            continue
        ln, comp = struct.unpack_from('>IB', data, pos)
        if comp == 0 or ln == 0:
            continue
        blob = data[pos + 5:pos + 4 + ln]
        try:
            raw = zlib.decompress(blob)
        except Exception:
            continue
        try:
            yield i % 32, i // 32, parse(raw)
        except Exception:
            continue

def walk_display(node, out):
    if isinstance(node, dict):
        if node.get('id') == 'minecraft:block_display':
            tags = node.get('Tags') or []
            if any('sd.floor_gate' in t for t in tags):
                out.append(node)
            return
        for v in node.values():
            walk_display(v, out)
    elif isinstance(node, list):
        for v in node:
            walk_display(v, out)

base = sys.argv[1]
edir = os.path.join(base, 'entities')
panels = []
for fn in os.listdir(edir):
    if not fn.endswith('.mca'):
        continue
    for cx, cz, nbt in chunks(os.path.join(edir, fn)):
        walk_display(nbt, panels)
print('门板实体数', len(panels))
groups = {}
info = []
for e in panels:
    p = e['Pos']
    tr = ((e.get('transformation') or {}).get('translation') or [0, 0, 0])
    bs = (e.get('block_state') or {}).get('Name', '?')
    tags = [t for t in (e.get('Tags') or []) if t.startswith('sd.floor_gate_row')]
    info.append((p, tr, bs, tags))
    key = (round(p[0]), round(p[1]), round(p[2]))
    groups.setdefault(key, []).append((p, tr, tags))

print('不同 summon 点', len(groups))
for k, v in sorted(groups.items())[:8]:
    xs = [round(p[0] + t[0], 2) for p, t, _ in v]
    ys = [round(p[1] + t[1], 2) for p, t, _ in v]
    zs = [round(p[2] + t[2], 2) for p, t, _ in v]
    print(' 点', k, '面板', len(v), 'x', (min(xs), max(xs)), 'y', (min(ys), max(ys)), 'z', (min(zs), max(zs)))
json.dump([{'pos': p, 'tr': t, 'block': b, 'rows': r} for p, t, b, r in info],
          io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '_gates.json'), 'w', encoding='utf-8'),
          ensure_ascii=False)
for p, t, b, r in info[:6]:
    print('  面板', [round(x, 2) for x in p], 'tr', [round(x, 2) for x in t], b, r)

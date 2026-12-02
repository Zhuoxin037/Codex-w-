import os, sys, zlib, struct, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _nbtread import R

SAVE = "D:/PCL 正式版 2.10.0/.minecraft/versions/1.21.5-Fabric 0.16.10/saves/甜梦回廊·密林"

def parse(raw):
    r = R(raw); t = r.u1(); r.st(); return r.payload(t)

def chunks(region_dir, rx, rz):
    path = os.path.join(region_dir, f'r.{rx}.{rz}.mca')
    if not os.path.exists(path): return
    data = open(path,'rb').read()
    for idx in range(1024):
        ent = struct.unpack_from('>I', data, idx*4)[0]
        off = ent >> 8
        if not off: continue
        pos = off*4096
        ln, comp = struct.unpack_from('>IB', data, pos)
        blob = data[pos+5:pos+4+ln]
        for fn in (zlib.decompress, lambda b: __import__('gzip').decompress(b)):
            try:
                yield parse(fn(blob)); break
            except Exception: continue

def num(v):
    return v['value'] if isinstance(v, dict) else v

def walk(root):
    for e in root.get('Entities') or []:
        yield e
        for p in e.get('Passengers') or []: yield p

cnt = collections.Counter()
d = os.path.join(SAVE, "entities")
print("region files:", [f for f in os.listdir(d)][:10])
for rx in range(-2,1):
    for rz in range(-1,2):
        for ch in chunks(d, rx, rz):
            for e in walk(ch):
                try:
                    x,y,z = num(e['Pos'][0]),num(e['Pos'][1]),num(e['Pos'][2])
                except Exception:
                    continue
                cnt[e.get('id')] += 1
                if -62<=x<=-44 and 85<=y<=102 and 30<=z<=64:
                    print(f"{e.get('id')} ({x:.2f},{y:.2f},{z:.2f}) tags={e.get('Tags')}")
                    for k in ('text','Text','Item','BlockState','TileEntityData'):
                        if k in e: print("    ",k,"=",str(e[k])[:400])
print(cnt.most_common(15))

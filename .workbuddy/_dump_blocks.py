"""读取存档区块方块，打印指定区域的方块图。"""
import os, sys, zlib, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _nbtread import R

def parse(raw):
    r = R(raw)
    t = r.u1(); r.st()
    return r.payload(t)

def read_chunk(region_dir, cx, cz):
    rx, rz = cx >> 5, cz >> 5
    path = os.path.join(region_dir, f'r.{rx}.{rz}.mca')
    if not os.path.exists(path):
        return None
    data = open(path, 'rb').read()
    idx = (cx & 31) + (cz & 31) * 32
    ent = struct.unpack_from('>I', data, idx * 4)[0]
    off = ent >> 8
    if not off:
        return None
    pos = off * 4096
    ln, comp = struct.unpack_from('>IB', data, pos)
    blob = data[pos + 5:pos + 4 + ln]
    for fn in (zlib.decompress, lambda b: __import__('gzip').decompress(b)):
        try:
            return parse(fn(blob))
        except Exception:
            continue
    return None

def block_at(chunk, x, y, z):
    lx, ly, lz = x & 15, y & 15, z & 15
    for sec in chunk.get('sections', []):
        if sec.get('Y') != (y >> 4):
            continue
        st = sec.get('block_states')
        if not st:
            return 'air'
        pal = [p.get('Name', '?').replace('minecraft:', '') for p in st.get('palette', [])]
        if len(pal) == 1:
            return pal[0]
        bits = max(4, (len(pal) - 1).bit_length())
        longs = st.get('data') or []
        per = 64 // bits
        i = (ly * 256 + lz * 16 + lx)
        li = i // per
        if li >= len(longs):
            return '?'
        v = (longs[li] >> ((i % per) * bits)) & ((1 << bits) - 1)
        return pal[v] if v < len(pal) else '?'
    return 'air'

if __name__ == '__main__':
    base = sys.argv[1]
    x0, y0, z0, x1, y1, z1 = map(int, sys.argv[2:8])
    cache = {}
    for y in range(y1, y0 - 1, -1):
        print(f'--- y={y}')
        for z in range(z0, z1 + 1):
            row = []
            for x in range(x0, x1 + 1):
                key = (x >> 4, z >> 4)
                if key not in cache:
                    cache[key] = read_chunk(base, x >> 4, z >> 4)
                ch = cache[key]
                row.append(('??' if ch is None else block_at(ch, x, y, z))[:12].ljust(12))
            print(f'z={z:4d} ' + ' '.join(row))

"""第二轮：静默失效类检查（宏占位符、维度、setblock 参数顺序、孤儿函数、tick 重复）。"""
import io
import json
import re
from collections import defaultdict
from pathlib import Path

SAVE = Path(r"D:/PCL 正式版 2.10.0/.minecraft/versions/1.21.5-Fabric 0.16.10/saves/甜梦回廊·密林")
PACKS = SAVE / "datapacks"
FUNC_DEF = re.compile(r"^data/([a-z0-9_.\-]+)/function/(.+)\.mcfunction$")
CALL = re.compile(r"\bfunction\s+(#?[a-z0-9_.\-]+:[a-z0-9_./\-()$]+)")
SCHED = re.compile(r"\bschedule\s+function\s+(#?[a-z0-9_.\-]+:[a-z0-9_./\-()$]+)")
DIM = re.compile(r"\bexecute\s+in\s+([a-z0-9_.\-]+:[a-z0-9_./\-]+)")
# setblock <x> <y> <z> replace <block>  —— 少写了方块，replace 被当成方块名
BAD_SETBLOCK = re.compile(r"\bsetblock\s+\S+\s+\S+\s+\S+\s+(replace|destroy|keep)\b")
DOLLAR_PARAM = re.compile(r"\$\(")

pack_dirs = [d for d in sorted(PACKS.iterdir()) if d.is_dir()]
order = {d.name: i for i, d in enumerate(pack_dirs)}

files = []
defined = defaultdict(list)
for d in pack_dirs:
    root = d / "data"
    if not root.is_dir():
        continue
    for p in root.rglob("*.mcfunction"):
        m = FUNC_DEF.match(p.relative_to(d).as_posix())
        if not m:
            continue
        full = f"{m.group(1)}:{m.group(2)}"
        files.append((d.name, p, full))
        defined[full].append((d.name, p))

# 生效定义 = 最高优先级的包
live = {k: max(v, key=lambda nv: order[nv[0]]) for k, v in defined.items()}

tagged = set()
tick_entries = []
for d in pack_dirs:
    for p in (d / "data").rglob("tags/function/**/*.json"):
        try:
            vals = json.loads(p.read_text(encoding="utf-8")).get("values", [])
        except Exception:
            continue
        ids = [v if isinstance(v, str) else v.get("id", "") for v in vals]
        tagged.update(x for x in ids if isinstance(x, str))
        if p.name == "tick.json":
            tick_entries.extend((d.name, x) for x in ids)

dims = set()
for d in pack_dirs:
    for p in (d / "data").rglob("dimension/**/*.json"):
        rel = p.relative_to(d / "data").as_posix()
        m = re.match(r"^([a-z0-9_.\-]+)/dimension/(.+)\.json$", rel)
        if m:
            dims.add(f"{m.group(1)}:{m.group(2)}")

called = set()
issues = defaultdict(list)

for name, p, full in files:
    text = io.open(p, encoding="utf-8", errors="replace").read()
    for no, line in enumerate(text.split("\n"), 1):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        for rx in (CALL, SCHED):
            for t in rx.findall(s):
                called.add(t.lstrip("#"))
        if DOLLAR_PARAM.search(s) and not s.startswith("$"):
            issues["宏占位符但行首没有 $（会原样显示/丢参数）"].append((name, full, no, s[:100]))
        for dim in DIM.findall(s):
            if dim not in dims and dim not in ("minecraft:overworld", "minecraft:the_nether",
                                               "minecraft:the_end"):
                issues["execute in 了不存在的维度"].append((name, full, no, s[:100]))
        if BAD_SETBLOCK.search(s):
            issues["setblock 少了方块名（replace 被当成方块）"].append((name, full, no, s[:100]))

# tick 重复
dup_tick = [x for x, n in defaultdict(int, {k: 0 for k in set(x for _p, x in tick_entries)}).items()]
cnt = defaultdict(list)
for pk, x in tick_entries:
    cnt[x].append(pk)
dups = {k: v for k, v in cnt.items() if len(v) > 1}

# 宏调用按前缀展开（function ns:x/$(cell) 会命中所有 ns:x/ 开头的函数）
prefixes = [c.split("$")[0] for c in called if "$" in c]
# 标签展开
for t in list(tagged):
    if t in live:
        called.add(t)
prefixed = [k for k in live if any(k.startswith(x) for x in prefixes)]

orphan = []
for k, (pk, p) in live.items():
    if k in called or k in tagged or k in prefixed:
        continue
    orphan.append((pk, k))

print("== 维度定义 ==")
for d in sorted(dims):
    print("  ", d)

print("\n== tick 里被列了不止一次的 ==")
if dups:
    for k, v in dups.items():
        print("   ", k, "←", v)
else:
    print("    无")

for title, rows in issues.items():
    print(f"\n== {title}：{len(rows)} 处 ==")
    for name, full, no, text in rows[:12]:
        print(f"   {name}/{full}:{no}\n        {text}")

print(f"\n== 孤儿函数（生效定义，但没人调用也不在标签里）：{len(orphan)} 个 ==")
by_pack = defaultdict(list)
for pk, k in orphan:
    by_pack[pk].append(k)
for pk in sorted(by_pack, key=lambda x: order.get(x, 0)):
    ks = by_pack[pk]
    print(f"   {pk}: {len(ks)}")
    for k in ks[:8]:
        print("      ", k)
    if len(ks) > 8:
        print(f"       … 其余 {len(ks)-8} 个")

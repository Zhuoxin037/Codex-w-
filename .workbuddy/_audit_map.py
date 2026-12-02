"""对存档内全部数据包做静态审查：语法、函数引用、tick/load 入口、跨包覆盖、计分项。"""
import io
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, r"D:/数据包/.workbuddy")
from _chk_mcf_syntax import scan as syntax_scan  # noqa: E402

SAVE = Path(r"D:/PCL 正式版 2.10.0/.minecraft/versions/1.21.5-Fabric 0.16.10/saves/甜梦回廊·密林")
PACKS_DIR = SAVE / "datapacks"

CALL = re.compile(r"\bfunction\s+(#?[a-z0-9_.\-]+:[a-z0-9_./\-()$]+)")
SCHED = re.compile(r"\bschedule\s+function\s+(#?[a-z0-9_.\-]+:[a-z0-9_./\-()$]+)")
FUNC_DEF = re.compile(r"^data/([a-z0-9_.\-]+)/function/(.+)\.mcfunction$")
OBJ_ADD = re.compile(r"scoreboard\s+objectives\s+add\s+([a-z0-9_.\-]+)")
OBJ_USE = re.compile(r"scoreboard\s+players\s+(?:set|add|remove|reset|enable|get|operation|display)\s+"
                     r"(?:@[a-z]|#?[a-z0-9_.\-]+)\s+([a-z0-9_.\-]+)")

def packs():
    out = []
    for d in sorted(PACKS_DIR.iterdir()):
        if d.is_dir():
            meta = d / "pack.mcmeta"
            fmt = None
            if meta.is_file():
                try:
                    fmt = json.loads(meta.read_text(encoding="utf-8"))["pack"].get("pack_format")
                except Exception:
                    fmt = "?"
            out.append((d.name, d, fmt))
    return out


def main():
    plist = packs()
    print("== 数据包（目录序 = 覆盖优先级，后者压前者）==")
    for name, d, fmt in plist:
        n = sum(1 for _ in (d / "data").rglob("*.mcfunction")) if (d / "data").is_dir() else 0
        print(f"  {name:46s} pack_format={fmt}  functions={n}")

    # 定义表：函数全名 -> 有哪些包定义
    defined = {}
    files = []
    for name, d, _ in plist:
        root = d / "data"
        if not root.is_dir():
            continue
        for p in root.rglob("*.mcfunction"):
            rel = p.relative_to(d).as_posix()
            m = FUNC_DEF.match(rel)
            if not m:
                continue
            full = f"{m.group(1)}:{m.group(2)}"
            defined.setdefault(full, []).append((name, p))
            files.append((name, p, full))

    tags = {}
    for name, d, _ in plist:
        for p in ((d / "data").rglob("tags/function/**/*.json") if (d / "data").is_dir() else []):
            rel = p.relative_to(d).as_posix()
            m = re.match(r"^data/([a-z0-9_.\-]+)/tags/function/(.+)\.json$", rel)
            if not m:
                continue
            try:
                vals = json.loads(p.read_text(encoding="utf-8")).get("values", [])
            except Exception as exc:
                print(f"[错] 标签解析失败 {name}:{rel} {exc}")
                continue
            tags.setdefault(f"{m.group(1)}:{m.group(2)}", []).extend(
                v if isinstance(v, str) else v.get("id", "") for v in vals)

    problems = []

    # 1) 语法
    syn = 0
    for name, p, full in files:
        for no, why, text in syntax_scan(str(p)):
            problems.append(("语法", name, f"{p.relative_to(PACKS_DIR / name)}:{no}", why, text))
            syn += 1

    # 2) 调用完整性
    missing = {}
    for name, p, full in files:
        try:
            text = io.open(p, encoding="utf-8", errors="replace").read()
        except Exception:
            continue
        for line in text.split("\n"):
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            for rx in (CALL, SCHED):
                for target in rx.findall(s):
                    if target.startswith("#"):
                        if target[1:] not in tags:
                            missing.setdefault(target, []).append((name, full))
                    elif "$" in target:
                        prefix = target.split("$")[0]
                        if not any(k.startswith(prefix) for k in defined) and not any(
                                t.startswith(prefix) for t in tags):
                            missing.setdefault(target, []).append((name, full))
                    elif target not in defined:
                        missing.setdefault(target, []).append((name, full))

    # 3) tick / load 入口
    entry = {}
    for tag in ("minecraft:tick", "minecraft:load"):
        vals = tags.get(tag, [])
        bad = [v for v in vals if v not in defined and not v.startswith("#")]
        entry[tag] = (len(vals), bad)

    # 4) 跨包同名覆盖
    over = {k: v for k, v in defined.items() if len(v) > 1}

    # 5) 计分项：被用但从未 add
    added = set()
    for name, p, full in files:
        for line in io.open(p, encoding="utf-8", errors="replace").read().split("\n"):
            m = OBJ_ADD.search(line)
            if m:
                added.add(m.group(1))
    used = {}
    for name, p, full in files:
        for no, line in enumerate(io.open(p, encoding="utf-8", errors="replace").read().split("\n"), 1):
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            m = OBJ_USE.search(s)
            if m and m.group(1) not in added:
                used.setdefault(m.group(1), []).append((name, full, no, s[:80]))

    print()
    print("== 汇总 ==")
    print(f"  函数总数 {len(files)}，唯一名 {len(defined)}，被多个包定义 {len(over)}")
    print(f"  语法问题 {syn}")
    print(f"  缺失引用 {len(missing)} 种")
    print(f"  tick 入口 {entry['minecraft:tick'][0]} 条，坏 {len(entry['minecraft:tick'][1])}")
    print(f"  load 入口 {entry['minecraft:load'][0]} 条，坏 {len(entry['minecraft:load'][1])}")
    print(f"  未声明的计分项 {len(used)} 种")

    if entry["minecraft:tick"][1]:
        print("\n-- tick 入口指向不存在的函数 --")
        for v in entry["minecraft:tick"][1]:
            print("   ", v)
    if entry["minecraft:load"][1]:
        print("\n-- load 入口指向不存在的函数 --")
        for v in entry["minecraft:load"][1]:
            print("   ", v)

    if missing:
        print("\n-- 调用了不存在的函数（运行时静默失败）--")
        for target, callers in sorted(missing.items(), key=lambda kv: -len(kv[1]))[:40]:
            print(f"   {target}   ← {len(callers)} 处, 例: {callers[0][0]}:{callers[0][1]}")
    if used:
        print("\n-- 计分项被用但没有任何 add --")
        for obj, rows in sorted(used.items(), key=lambda kv: -len(kv[1]))[:30]:
            print(f"   {obj}  ← {len(rows)} 处, 例: {rows[0][0]}:{rows[0][1]}:{rows[0][2]}")
    if over:
        import hashlib
        clash = {}
        for k, v in over.items():
            sig = {hashlib.md5(p.read_bytes()).hexdigest() for _n, p in v}
            if len(sig) > 1:
                clash[k] = v
        print(f"\n-- 同名函数内容不同（后者覆盖前者，共 {len(clash)} 个）--")
        for k, v in sorted(clash.items())[:25]:
            print("   " + k + "  ← " + ", ".join(
                f"{n.split('_fallendream')[0]}({p.stat().st_size}B)" for n, p in v))

    if problems:
        print("\n-- 语法问题明细 --")
        for kind, pack, loc, why, text in problems[:60]:
            print(f"   [{kind}] {pack}/{loc}  {why}\n        {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

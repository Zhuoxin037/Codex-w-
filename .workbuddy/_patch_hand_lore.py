"""把 live 存档里两份塔罗手牌的 lore 从「只有塔罗」改成「塔罗 + 这一面的效果」。"""
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, r"D:/数据包/地图设计/甜梦回廊_密林_20261119")
from tarot_floor import hand_lore, snbt  # noqa: E402

PACKS = Path(r"D:/PCL 正式版 2.10.0/.minecraft/versions/1.21.5-Fabric 0.16.10/saves/"
             r"甜梦回廊·密林/datapacks")
NAMES = ("zzzzzzzz_fallendream_tarot", "zzzzzzzzzz_fallendream_feedback")

detail_re = re.compile(r'detail:"((?:[^"\\]|\\.)*)"')
color_re = re.compile(r'color:"(#[0-9a-fA-F]{6})"')


def unescape(text):
    return text.replace('\\"', '"').replace('\\\\', '\\')


def patch(path):
    lines = io.open(path, encoding="utf-8").read().split("\n")
    changed = 0
    for i, line in enumerate(lines):
        if "lore:" not in line or "card merge value" not in line:
            continue
        cut = line.index(',lore:"')
        head = line[:cut]
        detail = detail_re.search(head)
        color = color_re.search(head)
        if not detail or not color:
            continue
        new = head + ",lore:" + snbt(snbt(hand_lore(unescape(detail.group(1)), color.group(1)))) + "}"
        if new != line:
            lines[i] = new
            changed += 1
    if changed:
        io.open(path, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    return changed


total = 0
for name in NAMES:
    folder = PACKS / name / "data/fallentarot/function/card"
    files = sorted(p for p in folder.glob("*.mcfunction") if p.name != "hand.mcfunction")
    n = sum(patch(p) for p in files)
    print(f"{name}: {len(files)} 张牌, 改写 {n} 行")
    total += n
print("total", total)

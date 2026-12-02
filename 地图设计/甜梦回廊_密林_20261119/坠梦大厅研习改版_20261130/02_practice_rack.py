"""Rebuild the training equipment rack: job -> rarity -> list, plus an overlimit wing."""
import json
import re
from collections import defaultdict
from pathlib import Path

BUILD = Path(__file__).resolve().parents[2] / ".workbuddy/rogue_dream_lobby_20261123/build"
PACKS = BUILD / "datapacks"
FLOOR = PACKS / "zz_sweetdream_floor/data/sweetdream_floor/function"
BASE = PACKS / "sweetdream/data/sweetdream/function"
LOBBY = "sweetdream_floor:lobby/"
PREVIEW = "sweetdream_floor:training_preview"
JOBS = {0: "通用", 1: "魔导士", 2: "狂徒", 3: "歌者", 4: "同生"}
TIERS = {1: "常器", 2: "异器", 3: "精器", 4: "秘器", 5: "禁器"}
TCOLOR = {1: "white", 2: "gray", 3: "aqua", 4: "gold", 5: "dark_red"}
PER_PAGE = 8


def write(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def literal(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def button(label, code, color="gold"):
    return {"text": f"[{label}]", "color": color,
            "click_event": {"action": "run_command",
                            "command": f"/trigger sd.floor_cmd set {code}"}}


def say(text, color="gray"):
    return "tellraw @s " + literal({"text": text, "color": color})


def load_entries():
    rows = []
    for line in (FLOOR / "pool/load.mcfunction").read_text(encoding="utf-8").splitlines():
        if " entries append value " not in line:
            continue
        e = json.loads(line.split(" entries append value ", 1)[1])
        if not e.get("name"):
            continue
        rows.append(e)
    return rows


def give_line(entry):
    path = BASE / f"equipment/{entry['category']}/{entry['id']}/give.mcfunction"
    body = [r for r in path.read_text(encoding="utf-8").splitlines() if r.startswith("give @s ")]
    assert len(body) == 1, path
    return body[0]


def make_training(line, item_id, overlimit=False):
    out = line.replace("custom_data={", "custom_data={sd_training:1b,", 1)
    if overlimit:
        out = out.replace('custom_data={sd_training:1b,',
                          f'custom_data={{sd_training:1b,ol:"{item_id}",', 1)
        out = re.sub(r'(item_name=\{"?text"?:")', r'\1超限·', out, count=1)
    return out


def build():
    entries = load_entries()
    ol_ids = {p.stem for p in (BASE / "overlimit/apply").glob("*.mcfunction")}
    for e in entries:
        e["give"] = give_line(e)
        e["ol"] = e["id"] in ol_ids
    by_job = defaultdict(list)
    for e in entries:
        by_job[e.get("job", 0)].append(e)
    for key in by_job:
        by_job[key].sort(key=lambda r: (r["tier"], r["name"]))

    grants = []          # (code, command)
    pages = []           # (code, title, items, page, total, back, ol)
    menus = []           # (code, rows)
    code = 5000

    def add_page(group, job_key, tier, chunk, index, total, back, ol):
        nonlocal code
        page_code = (2000 if ol else 1000) + job_key * 100 + tier * 10 + index
        items = []
        for e in chunk:
            items.append((e, code))
            source = make_training(e["give"], e["id"], ol)
            grants.append((code, source))
            code += 1
        pages.append((page_code, group, items, index, total, back, ol))
        return page_code

    # 每个职业（含通用）按档分页，页编号固定回主页/档菜单。
    for job_key, items in sorted(by_job.items()):
        for tier in range(1, 6):
            group = [e for e in items if e["tier"] == tier]
            if not group:
                continue
            total = (len(group) + PER_PAGE - 1) // PER_PAGE
            for index in range(total):
                add_page(f"{JOBS[job_key]} · {TIERS[tier]}", job_key, tier,
                         group[index * PER_PAGE:(index + 1) * PER_PAGE], index, total,
                         200 + job_key if job_key else 100, False)
    # 超限专区：按当前职业筛，页编号 2000 段。
    ol_pages = defaultdict(int)
    for job_key, items in sorted(by_job.items()):
        group = [e for e in items if e["ol"]]
        if not group:
            continue
        total = (len(group) + PER_PAGE - 1) // PER_PAGE
        for index in range(total):
            add_page(f"超限 · {JOBS[job_key]}", job_key, 1,
                     group[index * PER_PAGE:(index + 1) * PER_PAGE], index, total, 220, True)
        ol_pages[job_key] = total

    # 档菜单
    for job_key, items in sorted(by_job.items()):
        rows = [say(f"{JOBS[job_key]} · 选择稀有度", "aqua")]
        cells = []
        for tier in range(1, 6):
            count = sum(1 for e in items if e["tier"] == tier)
            if not count:
                continue
            tier_code = 1000 + job_key * 100 + tier * 10
            cells.append(button(f"{TIERS[tier]} {count}", tier_code, TCOLOR[tier]))
            cells.append({"text": "  "})
        rows.append("tellraw @s " + literal(cells))
        rows.append("tellraw @s " + literal([button("返回装备架", 100, "gray")]))
        menus.append((200 + job_key, rows))

    # 超限档菜单
    ol_rows = [say("超限装备 · 选择来源", "light_purple")]
    cells = []
    for job_key in sorted(ol_pages):
        cells.append(button(f"{JOBS[job_key]}", 2000 + job_key * 100, "light_purple"))
        cells.append({"text": "  "})
    ol_rows.append("tellraw @s " + literal(cells))
    ol_rows.append(say("训练场内的超限装备只用于试招，退回大厅即清空。"))
    ol_rows.append("tellraw @s " + literal([button("返回装备架", 100, "gray")]))
    menus.append((220, ol_rows))

    # 主页
    main = [say("训练场 · 装备架", "aqua"),
            say("按 T 打开聊天栏，悬停装备名查看详情，点击领取。"),
            "tellraw @s " + literal([p for j in sorted(by_job)
                                     for p in (button(f"{JOBS[j]} {len(by_job[j])}", 200 + j if j else 200, "gold"),
                                               {"text": "  "})]),
            "tellraw @s " + literal([button("超限装备", 220, "light_purple")]),
            say("下面五个按钮只用于切换自身职业，不改变装备清单。"),
            "tellraw @s " + literal([p for i, name in enumerate(JOBS.values(), 180)
                                     for p in (button(name, i, "gray"), {"text": "  "})]),
            "tellraw @s " + literal([button("补充生命与魔力", 101, "green"), {"text": "  "},
                                     button("清空训练装备", 102, "gray")])]
    menus.append((100, main))

    # 写入
    for menu_code, rows in menus:
        write(FLOOR / f"lobby/practice/menus/{menu_code}.mcfunction", rows)
    for page_code, title, items, index, total, back, ol in pages:
        rows = [say(f"{title}  {index + 1}/{total}", "aqua")]
        for start in range(0, len(items), 4):
            chunk = items[start:start + 4]
            if ol:
                cells = []
                for entry, grant in chunk:
                    cells.append({"text": f"[超限·{entry['name']}]", "color": "light_purple",
                                  "click_event": {"action": "run_command",
                                                  "command": f"/trigger sd.floor_cmd set {grant}"}})
                    cells.append({"text": "    "})
                rows.append("tellraw @s " + literal(cells))
                continue
            rows.append(f"data modify storage {PREVIEW} row set value []")
            for entry, grant in chunk:
                rows.append(f"data modify storage {PREVIEW} label set value "
                            + literal(button(entry["name"], grant,
                                             TCOLOR[entry["tier"]])))
                rows.append(f"function {LOBBY}practice/preview/add {{id:{literal(entry['id'])}}}")
            rows.append(f"function {LOBBY}practice/preview/show with storage {PREVIEW}")
        nav = [button("返回", back, "gray")]
        if index:
            nav += [{"text": "  "}, button("上一页", page_code - 1, "aqua")]
        if index + 1 < total:
            nav += [{"text": "  "}, button("下一页", page_code + 1, "aqua")]
        rows.append("tellraw @s " + literal(nav))
        write(FLOOR / f"lobby/practice/pages/{page_code}.mcfunction", rows)

    route = [f"execute unless dimension sweetdream:training run return 0",
             "tag @s add sd.lobby_practice",
             "execute if score #input sd.floor matches 100 run return run function "
             f"{LOBBY}practice/menus/100",
             "execute if score #input sd.floor matches 101 run return run function "
             "sweetdream_floor:run/refill",
             "execute if score #input sd.floor matches 102 run return run clear @s "
             "*[minecraft:custom_data~{sd_training:1b}]",
             "execute if score #input sd.floor matches 180..184 run return run function "
             f"{LOBBY}practice/job",
             "execute if score #input sd.floor matches 200..204 run return run "
             f"function {LOBBY}practice/pick_job",
             "execute if score #input sd.floor matches 220 run return run function "
             f"{LOBBY}practice/menus/220",
             "execute if score #input sd.floor matches 1000..1999 run return run function "
             f"{LOBBY}practice/page_route",
             "execute if score #input sd.floor matches 2000..2999 run return run function "
             f"{LOBBY}practice/ol_route",
             "execute if score #input sd.floor matches 5000..9999 run return run function "
             f"{LOBBY}practice/grant_route"]
    write(FLOOR / "lobby/practice/route.mcfunction", route)

    pick = ["scoreboard players operation @s sd.pjob = #input sd.floor",
            "scoreboard players remove @s sd.pjob 200"]
    pick += [f"execute if score @s sd.pjob matches {j} run return run function "
             f"{LOBBY}practice/menus/{200 + j}" for j in range(5)]
    write(FLOOR / "lobby/practice/pick_job.mcfunction", pick)

    # 路由表
    page_lines = [f"execute if score #input sd.floor matches {code} run return run function "
                  f"{LOBBY}practice/pages/{code}" for code, *_ in pages]
    write(FLOOR / "lobby/practice/page_route.mcfunction", page_lines)
    ol_lines = [f"execute if score #input sd.floor matches {code} run return run function "
                f"{LOBBY}practice/pages/{code}" for code, *_ in pages if _[-1]]
    write(FLOOR / "lobby/practice/ol_route.mcfunction", ol_lines)
    grant_lines = [f"execute if score #input sd.floor matches {code} run return run {cmd}"
                   for code, cmd in grants]
    write(FLOOR / "lobby/practice/grant_route.mcfunction", grant_lines)

    (BUILD.parent / "practice_summary.json").write_text(json.dumps({
        "entries": len(entries), "overlimit": len(ol_ids),
        "pages": len(pages), "grants": len(grants), "menus": len(menus),
    }, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    build()
    print((BUILD.parent / "practice_summary.json").read_text(encoding="utf-8"))

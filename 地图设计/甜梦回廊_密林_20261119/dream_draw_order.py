"""Offer tags from the whole eligible category, then roll rarity for the chosen tag."""
from dream_items import F, RUN


N = "fallenservice:draw/"
SCORE = "sd.floor"
SOURCES = {
    "normal": (1, 4, "roll_normal"),
    "elite": (1, 4, "roll_elite"),
    "shop": (2, 4, "roll_shop"),
    "blackmarket": (3, 5, "roll_black"),
}


def draw_order(p):
    # Capped draws and other fixed pools still use their own limit.
    p.mc(N+"range",
         f"scoreboard players set #draw_min {SCORE} 1",
         f"scoreboard players set #draw_max {SCORE} 0",
         f"execute if score #tier {SCORE} matches 1.. run "
         f"scoreboard players operation #draw_max {SCORE} = #tier {SCORE}",
         *(f'execute if data storage {RUN} {{draw_source:"{source}"}} run '
           f"scoreboard players set #{edge} {SCORE} {tier}"
           for source, (low, high, _) in SOURCES.items()
           for edge, tier in (("draw_min", low), ("draw_max", high))))

    def in_range(tier):
        return f"if score #draw_min {SCORE} matches ..{tier} if score #draw_max {SCORE} matches {tier}.."

    path = F+"pool/filter_selected"
    rows = p.read(path)
    p.mc(path, f"execute unless data storage {RUN} exact_tier run function {N}range", *rows)
    path = F+"pool/query_selected"
    rows = p.read(path)
    assert sum("unless data" in row for row in rows) == 5
    for tier in range(1, 6):
        rows = [row.replace(f"if score #tier {SCORE} matches {tier}..", in_range(tier)) for row in rows]
    p.mc(path, *rows)

    path = F+"reward/category"
    rows = p.read(path)
    start = next(i for i,row in enumerate(rows) if "draw_category set" in row)
    end = next(i for i,row in enumerate(rows) if "choosing_category" in row and "remove" in row)
    p.mc(path, *rows[:start],
         f"function {N}range",
         f"scoreboard players set #quality_total {SCORE} 0",
         *(f"execute {in_range(tier)} if data storage {RUN} eligible.t{tier} run "
           f"scoreboard players set #quality_total {SCORE} 1" for tier in range(1, 6)),
         *[row for row in rows[start:end] if "这类装备暂无可抽候选" in row],
         rows[start],
         *rows[end:])

    p.mc(N+"rarity",
         f"data modify storage {RUN} eligible set value {{}}",
         *(f"execute if data storage {RUN} pool[{{tier:{tier}}}] run data modify storage "
           f"{RUN} eligible.t{tier} set value 1b" for tier in range(1, 6)),
         *(f'execute if data storage {RUN} {{draw_source:"{source}"}} run function {F}reward/{roller}'
           for source, (_, _, roller) in SOURCES.items()),
         f"execute if entity @s[tag=sd.astro.starlight] if data storage {RUN} exact_tier "
         f"run function {F}astrology/reroll")

    path = F+"reward/pick_go"
    rows = p.read(path)
    at = next(i for i,row in enumerate(rows) if "pool/filter " in row)
    rows[at] = rows[at].replace(F+"pool/filter", N+"pick_pool")
    p.mc(path, *rows)
    p.mc(N+"pick_pool",
         f'$function {F}pool/filter {{tag:"$(tag)"}}',
         f"execute unless data storage {RUN} pool[0] run return 0",
         f"execute unless data storage {RUN} draw_category run return 0",
         f"execute if data storage {RUN} exact_tier run return 0",
         f"function {N}rarity",
         f'$execute if data storage {RUN} exact_tier run function {F}pool/filter {{tag:"$(tag)"}}')

    # A deferred ticket has no exact rarity. Clear scratch state from a previous draw.
    path = F+"bank/reopen"
    rows = p.read(path)
    at = next(i for i,row in enumerate(rows) if "bank_ticket.category" in row)
    rows[at:at] = [f"data remove storage {RUN} draw_category", f"data remove storage {RUN} exact_tier"]
    p.mc(path, *rows)

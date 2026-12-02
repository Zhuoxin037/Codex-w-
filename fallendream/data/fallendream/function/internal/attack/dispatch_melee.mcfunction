scoreboard players operation @s zx.pa_lt = #now manacore.meta
function fallendream:internal/attack/dispatch
# 侧锋(2026-12-02): 背后一刀。放在最后, 不参与其他钩子的账本。
function fallendream:equipment/armor/side_edge/on_hit with storage zx:combat events[-1].event
# 超限·极光与幻梦(2026-12-02): 每次命中给"本武器时停中的目标"记一次
function fallendream:equipment/sword/aurora_dream/on_hit with storage zx:combat events[-1].event

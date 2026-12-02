# -*- coding: utf-8 -*-
"""生成 fallendream:debug/ol_clean —— 清掉玩家背包里"幽灵超限"物品的函数。

【为什么会有幽灵】zx:config 是存档级持久化的命令存储。overlimit/def/load 删掉
某条 oldef 之后，存档里的旧键不会自己消失（见该文件 2026-11-29 的注释）。
被删掉的超限在游戏里仍能通过 overlimit/api/fit 的"存在性"判断，于是能被敲出来；
物品一旦生成，名字/描述写在自己的 NBT 上，跟数据包还有没有定义无关。

【清哪些】"曾经有过、现在定义表里没有"的 id（= 11-20 裁掉的 99 条提案）。
【怎么清】/clear 只扫主背包 + 盔甲 + 副手，不碰末影箱。要清末影箱得另写。
【跑法】python .workbuddy/_gen_ol_clean.py --write
"""
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WB = os.path.join(ROOT, '.workbuddy')
LOAD = os.path.join(ROOT, 'fallendream/data/fallendream/function/overlimit/def/load.mcfunction')
OUT = os.path.join(ROOT, 'fallendream/data/fallendream/function/debug/ol_clean.mcfunction')
OLD_TABLE = os.path.join(WB, 'backups/purge_redone99_20261120/overlimit_all_20261118/table.json')

HEAD = '''# ============================================================
# fallendream:debug/ol_clean —— 清掉背包里的"幽灵超限"物品
# ------------------------------------------------------------
# 【背景】zx:config 是存档级持久化的命令存储。overlimit/def/load 删掉的 oldef
#   条目不会从存档里消失(2026-11-29 已在那边加了 data remove 自愈), 但**之前已经
#   敲出来**的物品还在背包里, 名字/描述写在自己的 NBT 上, 数据包管不到。
#   这批 id = 11-20 裁掉的 99 条 AI 提案(苍蓝星 / 绵长无尽的祝福 / 迟暮 ...)。
# 【用法】/function fallendream:debug/ol_clean   (一次性清理, 不上调试菜单)
# 【范围】/clear 扫主背包 + 盔甲 + 副手, **不含末影箱**。末影箱里若有, 请手动丢。
# 【安全】只按 custom_data.ol 精确匹配这 %d 个 id, 不会误删正常装备。
# ============================================================

scoreboard players set #olc_n zx.meta 0
scoreboard players set #olc_t zx.meta 0
'''

TAIL = '''
tellraw @s [{"text":"已清除 ","color":"green"},{"text":"","color":"white","extra":[{"text":"幽灵超限物品","color":"gold"}]}]
execute if score #olc_n zx.meta matches 1.. run tellraw @s [{"text":"共 ","color":"gray"},{"text":"","color":"yellow","extra":[{"text":"0","color":"yellow"}]}]
'''


def stale_ids():
    defined = set(re.findall(r'oldef\."([a-z_0-9]+)"',
                             io.open(LOAD, encoding='utf-8').read()))
    old = set(json.load(io.open(OLD_TABLE, encoding='utf-8')))
    return sorted(old - defined)


def build():
    ids = stale_ids()
    out = [HEAD % len(ids)]
    for uid in ids:
        pred = '*[minecraft:custom_data~{ol:"%s"}]' % uid
        out.append('execute store result score #olc_t zx.meta run clear @s %s 0\n' % pred)
        out.append('scoreboard players operation #olc_n zx.meta += #olc_t zx.meta\n')
        out.append('execute if score #olc_t zx.meta matches 1.. run clear @s %s\n' % pred)
        out.append('\n')
    out.append(
        'execute if score #olc_n zx.meta matches 0 run tellraw @s '
        '[{"text":"背包里没有幽灵超限物品。","color":"gray"}]\n')
    out.append(
        'execute if score #olc_n zx.meta matches 1.. run tellraw @s '
        '[{"text":"已清除 ","color":"green"},{"text":"幽灵超限物品 ×","color":"gray"},'
        '{"score":{"name":"#olc_n","objective":"zx.meta"},"color":"yellow"}]\n')
    return ''.join(out), ids


if __name__ == '__main__':
    txt, ids = build()
    print('待清 id 数', len(ids))
    if '--write' in sys.argv:
        with io.open(OUT, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(txt)
        print('已写入', OUT)

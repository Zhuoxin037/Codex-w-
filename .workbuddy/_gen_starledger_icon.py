# -*- coding: utf-8 -*-
"""生成「星格」16x16 图标（原版回响碎片轮廓 + 紫青色阶），直接写进资源包。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_vanilla_icons import build, region_shard, RAMP_STAR, ACC_STAR

OUT = r"D:/数据包/fallendream_rp_完整版/assets/fallendream/textures/item/vanilla"
im = build('echo_shard', region_shard, RAMP_STAR, ACC_STAR, None)
os.makedirs(OUT, exist_ok=True)
path = os.path.join(OUT, "starledger.png")
im.save(path)
print("saved", path, im.size, os.path.getsize(path), "bytes")

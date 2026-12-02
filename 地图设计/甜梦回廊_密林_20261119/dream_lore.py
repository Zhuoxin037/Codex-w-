"""Use the pack's normal equipment typography for floor items."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".workbuddy"))
from lore_fmt import wrap


def blank():
    return {"text": " ", "italic": False}


def gray(text):
    return {"text": text, "color": "gray", "italic": False}


def heading(text):
    return {"text": text, "color": "gold", "bold": True, "italic": False}


def body(text):
    return [gray(line) for line in wrap(text)]


def item_lore(key, tier, color, charge, passive, active):
    rows = [{"text": f"{tier} · 道具", "color": color, "bold": True, "italic": False}]
    if passive:
        rows.extend([blank(), heading("✦ 被动技能"), *body(passive)])
    if active:
        cooldown = "12秒" if key == "crystal_ball" else "1–12场战斗" if key == "abyss" else f"{charge}场战斗"
        rows.extend([blank(), heading("✦ 主动技能"),
                     {"text": "", "italic": False, "extra": [
                         {"text": "冷却 ", "color": "gray"}, {"text": cooldown, "color": "yellow"}]},
                     *body(active)])
    return rows

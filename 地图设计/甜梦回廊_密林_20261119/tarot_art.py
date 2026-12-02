"""Locate the approved tarot artwork in the main resource pack."""
from pathlib import Path

from tarot_deck import EXTRA


COLORS = {"back":"#dcb981","fool":"#e4bf72","lovers":"#e5a3a5","tower":"#a9c1e8"}
COLORS.update({key:color for key,*_,color in EXTRA.values()})


def card_assets(master: Path):
    asset = master / "assets/fallentarot"
    files = [asset / relative for name in COLORS for relative in (
        f"textures/item/{name}.png", f"models/item/{name}.json", f"items/{name}.json",
    )]
    for path in files:
        if not path.is_file():
            raise FileNotFoundError(f"Tarot asset missing: {path}")
    return files

"""Loads season files from the data/ folder."""
import json
from pathlib import Path

# The data/ folder at the repo root. Built from this file's location,
# so it works no matter which folder you run the server from.
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_season(filename: str = "premier_league.json") -> dict:
    """Read one season file. It looks like {"name": "...", "matches": [...]}."""
    with open(DATA_DIR / filename, encoding="utf-8") as f:
        return json.load(f)

import json
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


@lru_cache
def load(name):
    return json.loads((DATA / f"{name}.json").read_text())

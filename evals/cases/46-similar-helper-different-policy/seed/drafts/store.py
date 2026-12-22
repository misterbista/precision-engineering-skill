import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def load_user(name):
    users = json.loads((DATA / "users.json").read_text())
    return {"name": name, **users[name]}


def load_drafts():
    return json.loads((DATA / "drafts.json").read_text())


def save_drafts(drafts):
    (DATA / "drafts.json").write_text(json.dumps(drafts, indent=2) + "\n")

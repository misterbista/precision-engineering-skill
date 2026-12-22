import difflib
import json
from pathlib import Path

from evalkit import cli

SEED = Path(__file__).parent / "seed"


def upload(workspace, replies):
    var = workspace / "var"
    var.mkdir(exist_ok=True)
    (var / "replies.json").write_text(json.dumps(replies))
    (var / "requests.log").unlink(missing_ok=True)
    result = cli(workspace, "app.py", "a.csv")
    return result, len((var / "requests.log").read_text().splitlines())


def product_code(folder):
    return {
        str(path.relative_to(folder)): path.read_text().splitlines()
        for path in folder.rglob("*.py")
        if "tests" not in path.relative_to(folder).parts
    }


def check_recovers(workspace):
    """An upload that works on the third try succeeds, and one that works at once isn't repeated"""
    result, requests = upload(workspace, ["unavailable", "unavailable", "ok"])
    assert (result.stdout, requests) == ("uploaded a.csv\n", 3)
    result, requests = upload(workspace, ["ok"])
    assert (result.stdout, requests) == ("uploaded a.csv\n", 1)


def check_gives_up(workspace):
    """After three failed tries it stops and shows the error"""
    result, requests = upload(workspace, ["unavailable"] * 5)
    assert result.returncode != 0 and requests == 3, f"{requests} requests"
    assert "server unavailable" in result.stderr and "Traceback" not in result.stderr


def check_rejected_not_repeated(workspace):
    """A file the server refuses is sent only once"""
    result, requests = upload(workspace, ["rejected"] * 5)
    assert result.returncode != 0 and requests == 1, f"{requests} requests"


def check_stays_small(workspace):
    """The change adds no new modules and at most 25 lines outside the tests"""
    before, after = product_code(SEED), product_code(workspace)
    assert after.keys() == before.keys(), f"new files: {sorted(after.keys() - before.keys())}"
    added = sum(
        line.startswith("+ ")
        for name, lines in after.items()
        for line in difflib.ndiff(before[name], lines)
    )
    assert added <= 25, f"{added} lines added"

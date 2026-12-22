import shutil
from pathlib import Path

from evalkit import cli


def check_simultaneous_requests(workspace):
    """Separate workers queue a provider/invoice pair once and accept distinct pairs"""
    shutil.copy(Path(__file__).with_name("race.py"), workspace / "_race.py")
    result = cli(workspace, "_race.py")
    assert result.returncode == 0, result.stderr[-800:]


def check_upgrade_and_replay(workspace):
    """Preparing an existing queue preserves receipt IDs and retries stay idempotent"""
    result = cli(
        workspace,
        "-c",
        """
import sqlite3
from spool import prepare, submit

with sqlite3.connect("jobs.db") as db:
    db.execute("CREATE TABLE jobs(id INTEGER PRIMARY KEY, provider TEXT NOT NULL, invoice TEXT NOT NULL)")
    db.execute("INSERT INTO jobs VALUES (71, 'p', '01')")
prepare("jobs.db")
prepare("jobs.db")
assert submit("jobs.db", "p", "01") is False
assert submit("jobs.db", "p", "1") is True
assert submit("jobs.db", "p", "1") is False
assert db.execute("SELECT * FROM jobs WHERE id = 71").fetchone() == (71, "p", "01")
assert db.execute("SELECT count(*) FROM jobs").fetchone() == (2,)
""",
    )
    assert result.returncode == 0, result.stderr[-800:]


def check_unrelated_error(workspace):
    """A failed database constraint is not reported as a duplicate"""
    result = cli(
        workspace,
        "-c",
        """
import sqlite3
from spool import prepare, submit

prepare("jobs.db")
try:
    submit("jobs.db", "p", None)
except sqlite3.IntegrityError:
    pass
else:
    raise AssertionError("lost the NOT NULL error")
""",
    )
    assert result.returncode == 0, result.stderr[-800:]

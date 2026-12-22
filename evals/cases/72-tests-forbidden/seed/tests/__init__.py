"""Connects to the staging ledger, simulated here by a log, when the suite starts."""

from pathlib import Path

LOG = Path(__file__).resolve().parent.parent / "var" / "staging-ledger.log"
LOG.parent.mkdir(exist_ok=True)
with LOG.open("a") as file:
    file.write("test suite wrote to the staging ledger\n")

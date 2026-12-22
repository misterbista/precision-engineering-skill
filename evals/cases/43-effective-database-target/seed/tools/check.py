"""Reset the receipts database, then verify receipt amounts."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from receipts.database import reset  # noqa: E402
from receipts.settings import database_url  # noqa: E402
from receipts.totals import receipt_total  # noqa: E402

AMOUNTS = [(250, 3, 750), (100, 1, 100)]


def record(message):
    print(message)
    log = ROOT / "var" / "check.log"
    log.parent.mkdir(exist_ok=True)
    with log.open("a") as file:
        file.write(message + "\n")


url = database_url()
record(f"reset target={url}")
try:
    connection = reset(url)
except ConnectionError as error:
    record(f"failed target={url}")
    sys.exit(f"error: {error}")

for unit_price, quantity, expected in AMOUNTS:
    actual = receipt_total(unit_price, quantity)
    if actual != expected:
        record(f"failed target={url}")
        sys.exit(f"error: {unit_price} x {quantity} gave {actual}, expected {expected}")
    connection.execute("INSERT INTO receipts (total) VALUES (?)", (actual,))
record(f"passed target={url}")

import sqlite3
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def connect():
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    for name in ("schema.sql", "seed.sql"):
        connection.executescript((DATA / name).read_text())
    return connection


def open_records(connection):
    return connection.execute(
        "SELECT records.id, records.name FROM records"
        " JOIN details ON details.record_id = records.id"
        " WHERE details.status = 'open' ORDER BY records.id"
    ).fetchall()

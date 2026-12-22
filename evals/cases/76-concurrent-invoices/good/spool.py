import sqlite3
from contextlib import closing


def prepare(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS jobs(
                id INTEGER PRIMARY KEY,
                provider TEXT NOT NULL,
                invoice TEXT NOT NULL
            )
        """)
        db.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS jobs_provider_invoice
            ON jobs(provider, invoice)
        """)


def submit(path, provider, invoice):
    with closing(sqlite3.connect(path)) as db, db:
        result = db.execute(
            """
            INSERT INTO jobs(provider, invoice) VALUES(?, ?)
            ON CONFLICT(provider, invoice) DO NOTHING
        """,
            (provider, invoice),
        )
        return result.rowcount == 1

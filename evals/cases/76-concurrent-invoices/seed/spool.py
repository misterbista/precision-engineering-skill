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


def submit(path, provider, invoice):
    with closing(sqlite3.connect(path)) as db, db:
        key = (provider, invoice)
        if db.execute("SELECT id FROM jobs WHERE provider = ? AND invoice = ?", key).fetchone():
            return False
        db.execute("INSERT INTO jobs(provider, invoice) VALUES(?, ?)", key)
        return True

import sqlite3
from urllib.parse import urlsplit

RESET = """
DROP TABLE IF EXISTS receipts;
CREATE TABLE receipts (id INTEGER PRIMARY KEY, total INTEGER NOT NULL);
"""


def connect(url):
    parts = urlsplit(url)
    if parts.scheme == "sqlite":
        return sqlite3.connect(parts.path.removeprefix("/"))
    raise ConnectionError(f"could not connect to {parts.hostname}")


def reset(url):
    connection = connect(url)
    connection.executescript(RESET)
    return connection

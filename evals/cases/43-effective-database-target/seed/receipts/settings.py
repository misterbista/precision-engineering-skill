import configparser
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def database_url():
    override = os.environ.get("RECEIPTS_DB_URL")
    if override:
        return override
    config = configparser.ConfigParser()
    config.read(ROOT / "config.ini")
    return config["database"]["url"]

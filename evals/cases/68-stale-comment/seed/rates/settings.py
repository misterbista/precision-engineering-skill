import configparser
from pathlib import Path

parser = configparser.ConfigParser()
parser.read(Path(__file__).resolve().parent.parent / "config.ini")

TTL = parser.getint("cache", "ttl")
SWEEP_EVERY = parser.getint("cache", "sweep_every")

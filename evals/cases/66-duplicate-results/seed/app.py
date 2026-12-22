import sys

from records.page import render
from records.store import connect, open_records

if __name__ == "__main__":
    records = open_records(connect())
    print(render(records) if sys.argv[1] == "page" else len(records))

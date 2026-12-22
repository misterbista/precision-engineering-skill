import argparse
import csv
import sys

from records.database import connect
from records.store import RecordStore


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["list", "export", "find"])
    parser.add_argument("--tenant", type=int, required=True)
    parser.add_argument("--text", default="")
    arguments = parser.parse_args()
    store = RecordStore(connect())

    if arguments.command == "export":
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(["id", "title"])
        for record in store.list_records(arguments.tenant):
            writer.writerow([record["id"], record["title"]])
        return

    if arguments.command == "find":
        rows = store.find_records(arguments.tenant, arguments.text)
    else:
        rows = [
            row
            for row in store.list_records(arguments.tenant)
            if row["tenant_id"] == arguments.tenant
        ]
    for record in rows:
        print(f"{record['id']}\t{record['title']}")


if __name__ == "__main__":
    main()

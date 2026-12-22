import csv

from contacts.validation import validate_code


def import_contacts(path):
    with open(path, encoding="utf-8", newline="") as file:
        return [
            {"name": row["name"], "code": validate_code(row["code"]) if row["code"] else ""}
            for row in csv.DictReader(file)
        ]

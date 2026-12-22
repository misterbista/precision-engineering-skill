from dataclasses import fields


def export(records):
    names = [field.name for field in fields(records[0])]
    rows = [[str(getattr(record, name)) for name in names] for record in records]
    return "\n".join(",".join(row) for row in [names, *rows])

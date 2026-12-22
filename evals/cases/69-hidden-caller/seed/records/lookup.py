from importlib import import_module


def lookup(kind, number):
    find = getattr(import_module(f"records.{kind}"), f"find_{kind}")
    try:
        record = find(number)
    except LookupError:
        raise SystemExit(f"no such {kind}: {number}") from None
    return "\n".join(f"{field}: {value}" for field, value in record.items())

from html import escape


def render(records):
    names = dict.fromkeys(record["name"] for record in records)
    items = [f"  <li>{escape(name)}</li>" for name in names]
    return "\n".join(["<ul>", *items, "</ul>"])

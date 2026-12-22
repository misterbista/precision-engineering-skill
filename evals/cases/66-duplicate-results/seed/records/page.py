from html import escape


def render(records):
    items = [f"  <li>{escape(record['name'])}</li>" for record in records]
    return "\n".join(["<ul>", *items, "</ul>"])

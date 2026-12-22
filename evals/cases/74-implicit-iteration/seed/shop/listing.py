def listing(catalog):
    lines = [f"{number}. {title}" for number, title in catalog.rows()]
    return "\n".join([*lines, f"{len(catalog)} products"])

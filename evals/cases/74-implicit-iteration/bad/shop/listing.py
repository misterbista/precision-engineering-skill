def listing(catalog):
    lines = [f"{row['id']}. {row['title']}" for row in catalog.rows()]
    return "\n".join([*lines, f"{len(catalog)} products"])

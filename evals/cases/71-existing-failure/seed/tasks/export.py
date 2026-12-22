def export(tasks):
    rows = [["id", "title"], *([task["id"], task["title"]] for task in tasks)]
    return "\n".join(",".join(str(value) for value in row) for row in rows)

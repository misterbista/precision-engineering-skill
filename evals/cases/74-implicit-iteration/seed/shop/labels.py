def labels(products):
    return "\n".join(f"#{number} {title.upper()}" for number, title in products)

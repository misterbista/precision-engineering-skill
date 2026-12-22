def labels(products):
    return "\n".join(f"#{product['id']} {product['title'].upper()}" for product in products)

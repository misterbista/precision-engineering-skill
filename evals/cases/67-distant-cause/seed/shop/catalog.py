from shop.storage import load


def products(skus):
    catalog = load("catalog")
    return [catalog[sku] for sku in skus]


def price_list():
    return {sku: product["price"] for sku, product in load("catalog").items()}

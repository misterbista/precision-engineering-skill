def discounted(products, discounts):
    return [
        {**product, "price": product["price"] * (100 - discounts.get(product["category"], 0)) // 100}
        for product in products
    ]


def total(products):
    return sum(product["price"] for product in products)

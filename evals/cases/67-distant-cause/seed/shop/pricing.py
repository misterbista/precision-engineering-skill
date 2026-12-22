def discounted(products, discounts):
    for product in products:
        percent = discounts.get(product["category"], 0)
        product["price"] = product["price"] * (100 - percent) // 100
    return products


def total(products):
    return sum(product["price"] for product in products)

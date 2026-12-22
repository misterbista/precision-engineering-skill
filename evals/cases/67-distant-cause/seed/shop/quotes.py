from shop.catalog import products
from shop.customers import customer
from shop.pricing import discounted, total


def quote(name):
    buyer = customer(name)
    items = discounted(products(buyer["basket"]), buyer["discounts"])
    return {"items": len(items), "total": total(items)}

from copy import deepcopy

from shop.catalog import products
from shop.customers import customer, names
from shop.pricing import discounted, total


def invoice_total(name):
    buyer = customer(name)
    return total(discounted(deepcopy(products(buyer["basket"])), buyer["discounts"]))


def monthly_batch():
    return {name: invoice_total(name) for name in names()}

from shop.storage import load


def names():
    return list(load("customers"))


def customer(name):
    return load("customers")[name]

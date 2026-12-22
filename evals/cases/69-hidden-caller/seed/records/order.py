ORDERS = {7: {"customer": 1, "total": "12.50"}}


def find_order(number):
    if number not in ORDERS:
        raise LookupError(number)
    return ORDERS[number]

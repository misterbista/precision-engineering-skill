CUSTOMERS = {1: {"name": "Ada", "city": "Oslo"}, 2: {"name": "Grace", "city": "Bergen"}}


def find_customer(number):
    if number not in CUSTOMERS:
        raise LookupError(number)
    return CUSTOMERS[number]

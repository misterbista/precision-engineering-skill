from records.customer import find_customer


def greeting(number):
    customer = find_customer(number)
    if customer is None:
        return "Hello, guest"
    return f"Hello, {customer['name']}"

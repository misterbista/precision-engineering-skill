from records.customer import find_customer


def greeting(number):
    try:
        customer = find_customer(number)
    except LookupError:
        return "Hello, guest"
    return f"Hello, {customer['name']}"

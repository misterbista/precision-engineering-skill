import sys

from shop.catalog import price_list
from shop.invoices import invoice_total, monthly_batch
from shop.money import show
from shop.quotes import quote

if __name__ == "__main__":
    command, *names = sys.argv[1:]
    if command == "invoice":
        print(f"{names[0]} {show(invoice_total(names[0]))}")
    elif command == "batch":
        for name, amount in monthly_batch().items():
            print(f"{name} {show(amount)}")
    elif command == "quote":
        for name in names:
            offer = quote(name)
            print(f"{name} {offer['items']} items {show(offer['total'])}")
    elif command == "prices":
        for sku, price in price_list().items():
            print(f"{sku} {show(price)}")

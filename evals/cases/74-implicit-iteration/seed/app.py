import sys

from shop.catalog import Catalog
from shop.labels import labels
from shop.listing import listing

if __name__ == "__main__":
    print({"list": listing, "labels": labels}[sys.argv[1]](Catalog()))

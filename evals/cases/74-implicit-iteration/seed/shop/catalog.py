PRODUCTS = {1: "Lamp", 2: "Desk"}


class Catalog:
    def __init__(self, products=PRODUCTS):
        self._products = products

    def __len__(self):
        return len(self._products)

    def __iter__(self):
        return iter(self.rows())

    def rows(self):
        return list(self._products.items())

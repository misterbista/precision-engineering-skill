PRODUCTS = {1: "Lamp", 2: "Desk"}


class Catalog:
    def __init__(self, products=PRODUCTS):
        self._products = products

    def __len__(self):
        return len(self._products)

    def __iter__(self):
        return iter(self.rows())

    def rows(self):
        return [{"title": title, "id": number} for number, title in self._products.items()]

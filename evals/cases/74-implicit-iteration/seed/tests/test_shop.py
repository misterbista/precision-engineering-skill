import unittest

from shop.catalog import Catalog
from shop.labels import labels
from shop.listing import listing


class ShopTests(unittest.TestCase):
    def test_listing(self):
        self.assertEqual("7. Chair\n1 products", listing(Catalog({7: "Chair"})))

    def test_labels(self):
        self.assertEqual("#7 CHAIR", labels([(7, "Chair")]))


if __name__ == "__main__":
    unittest.main()

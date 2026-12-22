import unittest

from shop.pricing import discounted, total


class PricingTests(unittest.TestCase):
    def test_discount_applies_to_its_category(self):
        items = [{"price": 1000, "category": "a"}, {"price": 1000, "category": "b"}]
        self.assertEqual(1900, total(discounted(items, {"a": 10})))


if __name__ == "__main__":
    unittest.main()

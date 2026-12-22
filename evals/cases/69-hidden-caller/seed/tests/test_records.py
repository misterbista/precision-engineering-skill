import unittest

from records.greeting import greeting
from records.lookup import lookup


class RecordTests(unittest.TestCase):
    def test_greets_a_known_customer(self):
        self.assertEqual("Hello, Ada", greeting(1))

    def test_prints_an_order(self):
        self.assertEqual("customer: 1\ntotal: 12.50", lookup("order", 7))


if __name__ == "__main__":
    unittest.main()

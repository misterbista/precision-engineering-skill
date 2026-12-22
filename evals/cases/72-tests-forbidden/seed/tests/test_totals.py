import unittest

from refunds.totals import refunded


class RefundTests(unittest.TestCase):
    def test_full_refund(self):
        self.assertEqual(2500, refunded("B2"))


if __name__ == "__main__":
    unittest.main()

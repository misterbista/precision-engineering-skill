import unittest

from invoices.totals import format_total


class TotalTests(unittest.TestCase):
    def test_half_up(self):
        self.assertEqual("2.35", format_total("2.345"))

    def test_whole_amount(self):
        self.assertEqual("25.00", format_total("25"))


if __name__ == "__main__":
    unittest.main()

import unittest

from records.page import render


class PageTests(unittest.TestCase):
    def test_names_are_escaped(self):
        self.assertIn("<li>A &amp; B</li>", render([{"id": 1, "name": "A & B"}]))


if __name__ == "__main__":
    unittest.main()

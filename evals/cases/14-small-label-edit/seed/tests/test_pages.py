import unittest

from pages import dashboard


class DashboardTests(unittest.TestCase):
    def test_navigation(self):
        self.assertIn("<a>Home</a><a>Records</a>", dashboard())


if __name__ == "__main__":
    unittest.main()

import unittest
from datetime import datetime, timedelta

from rates.cache import is_fresh

NOW = datetime(2026, 1, 5, 9)


class CacheTests(unittest.TestCase):
    def test_new_rate_is_fresh(self):
        self.assertTrue(is_fresh(NOW, NOW + timedelta(seconds=1)))

    def test_old_rate_is_not_fresh(self):
        self.assertFalse(is_fresh(NOW - timedelta(days=30), NOW))


if __name__ == "__main__":
    unittest.main()

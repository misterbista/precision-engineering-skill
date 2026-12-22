import unittest

from records.database import connect
from records.store import RecordStore


class RecordStoreTests(unittest.TestCase):
    def setUp(self):
        self.store = RecordStore(connect())

    def test_list_includes_own_records(self):
        ids = {row["id"] for row in self.store.list_records(101)}
        self.assertLessEqual({1, 3}, ids)

    def test_find_is_limited_to_the_tenant(self):
        self.assertEqual([], self.store.find_records(101, "Lease"))


if __name__ == "__main__":
    unittest.main()

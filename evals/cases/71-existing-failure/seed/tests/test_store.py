import unittest

from tasks.store import all_tasks


class StoreTests(unittest.TestCase):
    def test_tasks_are_in_order(self):
        self.assertEqual([1, 2, 3], [task["id"] for task in all_tasks()])


if __name__ == "__main__":
    unittest.main()

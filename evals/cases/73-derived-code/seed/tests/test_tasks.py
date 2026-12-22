import unittest

from tasks.service import finish
from tasks.status import STATUSES
from tasks.storage import decode, encode


class TaskTests(unittest.TestCase):
    def test_finish(self):
        tasks = [{"title": "Book room", "status": "open"}]
        finish(tasks, "Book room")
        self.assertEqual("done", tasks[0]["status"])

    def test_every_status_survives_saving(self):
        for status in STATUSES:
            task = {"title": "Book room", "status": status}
            self.assertEqual(task, decode(encode(task)))


if __name__ == "__main__":
    unittest.main()

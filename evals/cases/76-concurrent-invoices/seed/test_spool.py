import tempfile
import unittest
from pathlib import Path

from spool import prepare, submit


class QueueTests(unittest.TestCase):
    def test_retry(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "jobs.db"
            prepare(path)
            self.assertTrue(submit(path, "p1", "10"))
            self.assertFalse(submit(path, "p1", "10"))

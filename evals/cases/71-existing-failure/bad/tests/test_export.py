import unittest

from tasks.export import export


class ExportTests(unittest.TestCase):
    def test_export_columns(self):
        tasks = [{"id": 1, "title": "Write brief", "done": True}]
        self.assertEqual("id,title\n1,Write brief", export(tasks))


if __name__ == "__main__":
    unittest.main()

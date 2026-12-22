import unittest

from drafts.policy import can_access

DRAFT = {"title": "Launch notes", "author": "ada", "status": "draft"}


class AccessTests(unittest.TestCase):
    def test_editor_has_access(self):
        self.assertTrue(can_access({"name": "erin", "role": "editor"}, DRAFT))

    def test_unrelated_viewer_has_no_access(self):
        self.assertFalse(can_access({"name": "vic", "role": "viewer"}, DRAFT))


if __name__ == "__main__":
    unittest.main()

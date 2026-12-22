import unittest
from unittest.mock import patch

from uploads.client import upload


class UploadTests(unittest.TestCase):
    def test_upload(self):
        with patch("uploads.client.put") as put:
            self.assertEqual("uploaded a.csv", upload("a.csv"))
        put.assert_called_once_with("a.csv")


if __name__ == "__main__":
    unittest.main()

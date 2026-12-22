import unittest

from contacts.entry import add_contact


class ContactTests(unittest.TestCase):
    def test_leading_zeros_are_kept(self):
        self.assertEqual({"name": "Ada", "code": "0042"}, add_contact("Ada", "0042"))

    def test_letters_are_rejected(self):
        with self.assertRaises(ValueError):
            add_contact("Ada", "12a4")


if __name__ == "__main__":
    unittest.main()

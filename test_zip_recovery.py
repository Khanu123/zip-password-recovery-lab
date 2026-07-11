import unittest

from main import load_passwords


class ZipRecoveryTests(unittest.TestCase):
    def test_load_passwords_skips_blank_lines(self):
        passwords = list(load_passwords("passlist.txt"))
        self.assertTrue(passwords)
        self.assertNotIn("", passwords)


if __name__ == "__main__":
    unittest.main()

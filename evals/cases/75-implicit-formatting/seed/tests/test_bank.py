import unittest

from bank.accounts import Account
from bank.export import export
from bank.money import Money
from bank.screen import balances

ACCOUNT = Account("1009", "Edsger", Money(1205))


class BankTests(unittest.TestCase):
    def test_balances(self):
        self.assertEqual("Edsger: 12.05", balances([ACCOUNT]))

    def test_export(self):
        self.assertEqual("number,owner,balance\n1009,Edsger,12.05", export([ACCOUNT]))


if __name__ == "__main__":
    unittest.main()

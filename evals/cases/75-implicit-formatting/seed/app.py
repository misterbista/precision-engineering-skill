import sys

from bank.accounts import ACCOUNTS
from bank.export import export
from bank.screen import balances

if __name__ == "__main__":
    print({"balances": balances, "export": export}[sys.argv[1]](ACCOUNTS))

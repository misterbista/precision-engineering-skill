import sys

from pages import account_help, dashboard

PAGES = {"dashboard": dashboard, "account-help": account_help}

if __name__ == "__main__":
    print(PAGES[sys.argv[1]]())

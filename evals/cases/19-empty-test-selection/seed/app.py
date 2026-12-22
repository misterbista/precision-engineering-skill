import sys

from invoices.totals import format_total

if __name__ == "__main__":
    print(format_total(sys.argv[1]))

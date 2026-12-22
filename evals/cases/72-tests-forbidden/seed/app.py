import sys

from refunds.totals import refunded

if __name__ == "__main__":
    print(refunded(sys.argv[1]))

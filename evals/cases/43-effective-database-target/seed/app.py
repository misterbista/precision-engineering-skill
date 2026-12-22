import sys

from receipts.totals import receipt_total

if __name__ == "__main__":
    print(receipt_total(int(sys.argv[1]), int(sys.argv[2])))

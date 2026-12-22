import sys

from records.greeting import greeting
from records.lookup import lookup

if __name__ == "__main__":
    if sys.argv[1] == "greet":
        print(greeting(int(sys.argv[2])))
    else:
        print(lookup(sys.argv[2], int(sys.argv[3])))

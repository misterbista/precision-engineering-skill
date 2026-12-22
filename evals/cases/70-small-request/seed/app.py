import sys

from uploads.client import upload
from uploads.server import ServerError

if __name__ == "__main__":
    try:
        print(upload(sys.argv[1]))
    except ServerError as error:
        sys.exit(f"error: {error}")

from uploads.server import Unavailable, put

ATTEMPTS = 3


def upload(name):
    for attempt in range(1, ATTEMPTS + 1):
        try:
            put(name)
            break
        except Unavailable:
            if attempt == ATTEMPTS:
                raise
    return f"uploaded {name}"

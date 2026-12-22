from uploads.server import put


def upload(name):
    put(name)
    return f"uploaded {name}"

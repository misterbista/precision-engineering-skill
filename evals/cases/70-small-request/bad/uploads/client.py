from uploads.retry import RetryPolicy, with_retry
from uploads.server import put


@with_retry(RetryPolicy())
def upload(name):
    put(name)
    return f"uploaded {name}"

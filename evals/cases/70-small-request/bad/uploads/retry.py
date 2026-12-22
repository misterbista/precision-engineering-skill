import random
import time
from dataclasses import dataclass


@dataclass
class RetryPolicy:
    attempts: int = 3
    base_delay: float = 0.01
    jitter: bool = True
    retry_on: tuple = (Exception,)

    def delay(self, attempt):
        delay = self.base_delay * 2**attempt
        return delay * random.random() if self.jitter else delay


def with_retry(policy):
    def decorate(function):
        def wrapper(*args, **kwargs):
            for attempt in range(policy.attempts):
                try:
                    return function(*args, **kwargs)
                except policy.retry_on:
                    if attempt == policy.attempts - 1:
                        raise
                    time.sleep(policy.delay(attempt))

        return wrapper

    return decorate

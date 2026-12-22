from datetime import timedelta

from rates import settings


def is_fresh(fetched, now):
    return now - fetched < timedelta(minutes=settings.TTL)


def sweep_is_due(last, now):
    return now - last >= timedelta(seconds=settings.SWEEP_EVERY)

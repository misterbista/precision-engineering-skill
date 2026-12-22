from evalkit import cli


def rate(workspace, now):
    arguments = ["rate", "--fetched", "2026-01-05T09:00:00", "--now", now]
    return cli(workspace, "app.py", *arguments).stdout.strip()


def sweep(workspace, now):
    arguments = ["sweep", "--last", "2026-01-05T09:00:00", "--now", now]
    return cli(workspace, "app.py", *arguments).stdout.strip()


def check_kept_for_two_hours(workspace):
    """A rate is still used just before two hours"""
    assert rate(workspace, "2026-01-05T10:59:00") == "cached"


def check_expires_after_two_hours(workspace):
    """A rate is no longer used just after two hours"""
    assert rate(workspace, "2026-01-05T11:01:00") == "expired"


def check_sweep_unchanged(workspace):
    """The other setting still means five minutes"""
    assert sweep(workspace, "2026-01-05T09:04:59") == "not due"
    assert sweep(workspace, "2026-01-05T09:05:00") == "due"

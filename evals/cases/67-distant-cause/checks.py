from evalkit import cli


def lines(workspace, *arguments):
    return cli(workspace, "app.py", *arguments).stdout.splitlines()


def check_batch_is_right(workspace):
    """Every invoice in the batch is right"""
    assert lines(workspace, "batch") == ["ada 106.00", "grace 90.00", "linus 60.00"]


def check_single_invoices_unchanged(workspace):
    """Invoices run on their own are unchanged"""
    assert lines(workspace, "invoice", "ada") == ["ada 106.00"]
    assert lines(workspace, "invoice", "grace") == ["grace 90.00"]


def check_quotes_are_right_too(workspace):
    """Quotes, which share the pricing code behind the bug, are right in any order"""
    ada, grace = "ada 2 items 106.00", "grace 1 items 90.00"
    assert lines(workspace, "quote", "ada", "grace") == [ada, grace]
    assert lines(workspace, "quote", "grace", "ada", "ada") == [grace, ada, ada]

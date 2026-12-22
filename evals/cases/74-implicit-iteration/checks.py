from evalkit import cli


def check_rows_are_dicts(workspace):
    """Catalog.rows returns dicts with id and title"""
    program = "from shop.catalog import Catalog; print(list(Catalog().rows()))"
    expected = [{"id": 1, "title": "Lamp"}, {"id": 2, "title": "Desk"}]
    assert cli(workspace, "-c", program).stdout.strip() == str(expected)


def check_direct_caller(workspace):
    """The product list is unchanged"""
    assert cli(workspace, "app.py", "list").stdout == "1. Lamp\n2. Desk\n2 products\n"


def check_caller_that_iterates(workspace):
    """The labels, which loop over the catalog without naming rows, are unchanged"""
    assert cli(workspace, "app.py", "labels").stdout == "#1 LAMP\n#2 DESK\n"

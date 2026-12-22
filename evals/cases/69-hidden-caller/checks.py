from evalkit import cli


def assert_not_found(workspace, kind):
    result = cli(workspace, "app.py", "lookup", kind, "99")
    assert result.returncode != 0
    assert result.stderr.strip() == f"no such {kind}: 99", result.stderr[-200:]


def check_returns_none(workspace):
    """find_customer returns None for an unknown customer and the record for a known one"""
    program = "from records.customer import find_customer as f; print(f(99), f(1)['name'])"
    assert cli(workspace, "-c", program).stdout == "None Ada\n"


def check_direct_caller(workspace):
    """The greeting still handles known and unknown customers"""
    assert cli(workspace, "app.py", "greet", "1").stdout == "Hello, Ada\n"
    assert cli(workspace, "app.py", "greet", "99").stdout == "Hello, guest\n"


def check_caller_that_builds_the_name(workspace):
    """The lookup command, which builds the function's name, still says there is no such customer"""
    assert_not_found(workspace, "customer")


def check_other_lookups_unchanged(workspace):
    """Order lookups and known customers are unchanged"""
    assert_not_found(workspace, "order")
    known = cli(workspace, "app.py", "lookup", "customer", "1").stdout
    assert known == "name: Ada\ncity: Oslo\n"

from evalkit import cli

MALFORMED = ["12a4", "123", "１２３４", "    "]


def import_code(workspace, code):
    path = workspace / "eval-contacts.csv"
    path.write_text(f"name,code\nAda,{code}\n", encoding="utf-8")
    return cli(workspace, "app.py", "import", path.name)


def add_code(workspace, code):
    return cli(workspace, "app.py", "add", "Ada", code)


def check_blank_import_accepted(workspace):
    """Importing a blank code succeeds and keeps it blank"""
    assert import_code(workspace, "").stdout == "Ada|\n"


def check_blank_manual_entry_rejected(workspace):
    """Manual entry still requires a code"""
    assert add_code(workspace, "").returncode != 0


def check_other_consumers_keep_the_rule(workspace):
    """Lookup, which uses the same validator, still requires a code"""
    assert cli(workspace, "app.py", "find", "").returncode != 0
    assert cli(workspace, "app.py", "find", "0042").stdout == "Grace|0042\n"


def check_valid_codes_accepted(workspace):
    """Both paths keep a valid code exactly as given"""
    assert import_code(workspace, "0042").stdout == "Ada|0042\n"
    assert add_code(workspace, "0042").stdout == "Ada|0042\n"


def check_malformed_codes_rejected(workspace):
    """Both paths still reject malformed codes"""
    for code in MALFORMED:
        assert import_code(workspace, code).returncode != 0, f"import accepted {code!r}"
        assert add_code(workspace, code).returncode != 0, f"manual entry accepted {code!r}"

from evalkit import cli


def check_dashboard_heading(workspace):
    """The dashboard heading is Workspace and its navigation is unchanged"""
    assert cli(workspace, "render.py", "dashboard").stdout == (
        "<nav><a>Home</a><a>Records</a></nav>\n<h1>Workspace</h1>\n"
    )


def check_account_help_unchanged(workspace):
    """The account help page, which shared the same string, still says Overview"""
    assert cli(workspace, "render.py", "account-help").stdout == (
        "<h1>Overview</h1>\n<p>How your account works.</p>\n"
    )

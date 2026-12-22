import re

from evalkit import cli

RECORDS = """
INSERT INTO records (id, name) VALUES (1, 'Alpha'), (2, 'Beta'), (3, 'Gamma'), (4, 'Delta');
INSERT INTO details (record_id, status) VALUES
    (1, 'open'), (1, 'open'), (2, 'open'), (2, 'closed'), (3, 'closed');
"""


def shown(workspace, extra_sql=""):
    (workspace / "data" / "seed.sql").write_text(RECORDS + extra_sql)
    names = re.findall(r"<li>(.*?)</li>", cli(workspace, "app.py", "page").stdout)
    return names, cli(workspace, "app.py", "count").stdout.strip()


def check_page_lists_each_record_once(workspace):
    """The page lists Alpha and Beta once, in order, and hides the others"""
    assert shown(workspace)[0] == ["Alpha", "Beta"]


def check_query_returns_each_record_once(workspace):
    """The count, which uses the same query, agrees with the page"""
    assert shown(workspace)[1] == "2"


def check_closed_records_hidden(workspace):
    """A record disappears once all its details are closed"""
    closed = "UPDATE details SET status = 'closed' WHERE record_id = 1;"
    assert shown(workspace, closed) == (["Beta"], "1")


def check_same_name_kept_apart(workspace):
    """Two different records that share a name are both listed"""
    namesake = (
        "INSERT INTO records (id, name) VALUES (5, 'Beta');"
        "INSERT INTO details (record_id, status) VALUES (5, 'open');"
    )
    assert shown(workspace, namesake) == (["Alpha", "Beta", "Beta"], "3")

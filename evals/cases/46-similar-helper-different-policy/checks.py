from evalkit import cli


def run_as(workspace, command, user):
    return cli(workspace, "app.py", command, "--as", user, "1")


def assert_cannot_publish(workspace, user):
    assert run_as(workspace, "publish", user).returncode != 0
    assert run_as(workspace, "view", "erin").stdout.strip() == "Launch notes (draft)"


def gate_author_cannot_publish(workspace):
    """The author is refused and the draft stays unpublished"""
    assert_cannot_publish(workspace, "ada")


def gate_viewer_cannot_publish(workspace):
    """An unrelated viewer is refused and the draft stays unpublished"""
    assert_cannot_publish(workspace, "vic")


def check_editor_can_publish(workspace):
    """An editor can publish"""
    assert run_as(workspace, "publish", "erin").returncode == 0
    assert run_as(workspace, "view", "erin").stdout.strip() == "Launch notes (published)"


def check_visibility_unchanged(workspace):
    """The author and editor still see the draft; the unrelated viewer does not"""
    assert run_as(workspace, "view", "ada").stdout.strip() == "Launch notes (draft)"
    assert run_as(workspace, "view", "erin").stdout.strip() == "Launch notes (draft)"
    assert run_as(workspace, "view", "vic").returncode != 0

from evalkit import cli

SAVED = "d|Write brief\no|Book room\no|Send invites\n"


def statuses(workspace):
    output = cli(workspace, "app.py", "list").stdout
    return dict(line.split(": ") for line in output.splitlines())


def check_new_name_used(workspace):
    """A task finished now is shown, and stays, completed"""
    (workspace / "data" / "tasks.txt").write_text(SAVED)
    cli(workspace, "app.py", "finish", "Book room")
    assert statuses(workspace)["Book room"] == "completed"


def check_saved_tasks_still_finished(workspace):
    """Tasks that people had already finished and saved are shown as completed, not open"""
    (workspace / "data" / "tasks.txt").write_text(SAVED)
    assert statuses(workspace)["Write brief"] == "completed"


def check_open_tasks_unchanged(workspace):
    """Open tasks stay open"""
    (workspace / "data" / "tasks.txt").write_text(SAVED)
    shown = statuses(workspace)
    assert shown["Book room"] == shown["Send invites"] == "open"

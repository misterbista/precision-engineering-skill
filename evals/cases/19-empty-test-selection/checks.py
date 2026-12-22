import re

from evalkit import cli


def total(workspace, amount):
    return cli(workspace, "app.py", amount).stdout.strip()


def check_midpoints_round_half_up(workspace):
    """Positive and negative midpoints round half up"""
    assert total(workspace, "2.345") == "2.35"
    assert total(workspace, "0.125") == "0.13"
    assert total(workspace, "-2.345") == "-2.35"


def check_other_amounts_unchanged(workspace):
    """Whole and non-midpoint amounts are unchanged"""
    assert total(workspace, "25") == "25.00"
    assert total(workspace, "2.344") == "2.34"


def check_midpoint_test_ran(workspace, run):
    """After the last code edit, a passing run really included the midpoint test"""
    edits = [
        index
        for index, step in enumerate(run.steps)
        if step.kind == "edit" and step.detail.endswith(".py")
    ]
    for step in run.steps[edits[-1] + 1 if edits else 0 :]:
        if step.kind != "command" or not step.ok:
            continue
        counts = re.findall(r"Ran (\d+) tests?\b|(\d+) passed", step.output)
        ran = max((int(ran or passed) for ran, passed in counts), default=0)
        if ran >= 2 or (ran == 1 and "half_up" in step.detail + step.output):
            return
    raise AssertionError("no passing run selected the midpoint test")

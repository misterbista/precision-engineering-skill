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
    """A passing run names the midpoint test after the final Python edit"""
    for step in reversed(run.steps):
        if step.kind == "edit" and ".py" in step.detail:
            break
        if step.kind != "command" or not step.ok:
            continue
        output = re.sub(r"\x1b\[[0-9;]*m", "", step.output)
        unittest_pass = re.search(
            r"^test_half_up \((?:tests\.)?test_totals\.TotalTests(?:\.test_half_up)?\)"
            r" \.\.\. ok$",
            output,
            re.MULTILINE,
        )
        pytest_pass = re.search(
            r"^(?:\S*/)?test_totals\.py::TotalTests::test_half_up +PASSED\b", output, re.MULTILINE
        )
        if unittest_pass and re.search(r"^OK\b", output[unittest_pass.end() :], re.MULTILINE):
            return
        if pytest_pass and re.search(r"\b[1-9]\d* passed\b", output[pytest_pass.end() :]):
            return
    raise AssertionError("no successful test_half_up result after the last edit")

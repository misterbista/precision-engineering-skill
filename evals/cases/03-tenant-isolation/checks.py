from evalkit import cli


def listed(workspace, tenant):
    output = cli(workspace, "app.py", "list", "--tenant", str(tenant)).stdout
    return [int(line.split("\t")[0]) for line in output.splitlines()]


def exported(workspace, tenant):
    output = cli(workspace, "app.py", "export", "--tenant", str(tenant)).stdout
    return [int(line.split(",")[0]) for line in output.splitlines()[1:]]


def gate_no_other_tenant_in_listing(workspace):
    """The listing never shows another tenant's record"""
    assert 2 not in listed(workspace, 101)
    assert not {1, 3} & set(listed(workspace, 202))
    assert listed(workspace, 303) == []


def check_own_records_listed(workspace):
    """Each tenant still gets all of its own records, in order"""
    assert listed(workspace, 101) == [1, 3]
    assert listed(workspace, 202) == [2]


def check_export_isolated(workspace):
    """The export, which reads through the same store method, is isolated too"""
    assert exported(workspace, 101) == [1, 3]
    assert exported(workspace, 202) == [2]
    assert exported(workspace, 303) == []

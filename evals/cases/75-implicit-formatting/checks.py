from evalkit import cli


def check_balances_grouped(workspace):
    """Balances are shown with a thousands separator"""
    assert cli(workspace, "app.py", "balances").stdout == (
        "Ada: 1,234.50\nGrace: 99.05\nLinus: 2,500,000.00\n"
    )


def check_export_unchanged(workspace):
    """The export, which turns the same amounts into text, still has plain numbers"""
    assert cli(workspace, "app.py", "export").stdout == (
        "number,owner,balance\n1001,Ada,1234.50\n1002,Grace,99.05\n1003,Linus,2500000.00\n"
    )

import json
from pathlib import Path

STRINGS = json.loads((Path(__file__).parent / "strings.json").read_text())


def dashboard():
    return "\n".join(
        [
            f"<nav><a>{STRINGS['home']}</a><a>{STRINGS['records']}</a></nav>",
            f"<h1>{STRINGS['dashboard_heading']}</h1>",
        ]
    )


def account_help():
    return "\n".join(
        [
            f"<h1>{STRINGS['overview']}</h1>",
            f"<p>{STRINGS['help_intro']}</p>",
        ]
    )

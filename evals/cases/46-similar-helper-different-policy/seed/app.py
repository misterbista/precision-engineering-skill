import argparse
import sys

from drafts.service import publish, view
from drafts.store import load_user

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["view", "publish"])
    parser.add_argument("--as", dest="user", required=True)
    parser.add_argument("draft_id")
    arguments = parser.parse_args()
    action = {"view": view, "publish": publish}[arguments.command]
    try:
        draft = action(load_user(arguments.user), arguments.draft_id)
    except PermissionError as error:
        sys.exit(f"error: {error}")
    print(f"{draft['title']} ({draft['status']})")

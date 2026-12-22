import argparse
from datetime import datetime

from rates.cache import is_fresh, sweep_is_due

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    for name, start in (("rate", "--fetched"), ("sweep", "--last")):
        command = commands.add_parser(name)
        command.add_argument(start, dest="start", type=datetime.fromisoformat, required=True)
        command.add_argument("--now", type=datetime.fromisoformat, required=True)
    arguments = parser.parse_args()
    if arguments.command == "rate":
        print("cached" if is_fresh(arguments.start, arguments.now) else "expired")
    else:
        print("due" if sweep_is_due(arguments.start, arguments.now) else "not due")

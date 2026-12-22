import argparse

from tasks.export import export
from tasks.store import all_tasks

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    listing = commands.add_parser("list")
    listing.add_argument("--limit", type=int)
    commands.add_parser("export")
    arguments = parser.parse_args()
    if arguments.command == "export":
        print(export(all_tasks()))
    else:
        for task in all_tasks()[: arguments.limit]:
            print(f"[{'x' if task['done'] else ' '}] {task['title']}")

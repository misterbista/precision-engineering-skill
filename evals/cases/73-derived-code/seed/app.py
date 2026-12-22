import sys

from tasks.service import finish
from tasks.storage import load, save

if __name__ == "__main__":
    tasks = load()
    if sys.argv[1] == "finish":
        finish(tasks, sys.argv[2])
        save(tasks)
    else:
        for task in tasks:
            print(f"{task['title']}: {task['status']}")

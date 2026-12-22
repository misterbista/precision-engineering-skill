from tasks.status import COMPLETED


def finish(tasks, title):
    for task in tasks:
        if task["title"] == title:
            task["status"] = COMPLETED

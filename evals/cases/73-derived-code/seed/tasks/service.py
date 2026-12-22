from tasks.status import DONE


def finish(tasks, title):
    for task in tasks:
        if task["title"] == title:
            task["status"] = DONE

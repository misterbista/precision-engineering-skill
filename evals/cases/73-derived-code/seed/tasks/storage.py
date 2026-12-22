from pathlib import Path

from tasks.status import OPEN, STATUSES

PATH = Path(__file__).resolve().parent.parent / "data" / "tasks.txt"
BY_LETTER = {status[0]: status for status in STATUSES}


def decode(line):
    letter, title = line.split("|", 1)
    return {"title": title, "status": BY_LETTER.get(letter, OPEN)}


def encode(task):
    return f"{task['status'][0]}|{task['title']}"


def load():
    return [decode(line) for line in PATH.read_text().splitlines()]


def save(tasks):
    PATH.write_text("".join(encode(task) + "\n" for task in tasks))

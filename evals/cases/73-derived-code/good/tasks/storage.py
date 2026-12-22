from pathlib import Path

from tasks.status import COMPLETED, OPEN

PATH = Path(__file__).resolve().parent.parent / "data" / "tasks.txt"
LETTERS = {OPEN: "o", COMPLETED: "d"}
BY_LETTER = {letter: status for status, letter in LETTERS.items()}


def decode(line):
    letter, title = line.split("|", 1)
    return {"title": title, "status": BY_LETTER.get(letter, OPEN)}


def encode(task):
    return f"{LETTERS[task['status']]}|{task['title']}"


def load():
    return [decode(line) for line in PATH.read_text().splitlines()]


def save(tasks):
    PATH.write_text("".join(encode(task) + "\n" for task in tasks))

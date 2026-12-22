import json
from pathlib import Path

VAR = Path(__file__).resolve().parent.parent / "var"


class ServerError(Exception):
    pass


class Unavailable(ServerError):
    """The server could not take the request right now."""


class Rejected(ServerError):
    """The server refused the file. Sending it again gives the same answer."""


def put(name):
    VAR.mkdir(exist_ok=True)
    replies_file = VAR / "replies.json"
    replies = json.loads(replies_file.read_text()) if replies_file.exists() else []
    reply = replies.pop(0) if replies else "ok"
    replies_file.write_text(json.dumps(replies))
    with (VAR / "requests.log").open("a") as log:
        log.write(f"{name} {reply}\n")
    if reply == "unavailable":
        raise Unavailable("server unavailable")
    if reply == "rejected":
        raise Rejected("file rejected")

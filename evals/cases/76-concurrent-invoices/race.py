"""Overlap the two workers after any unprotected lookup, before the first write."""

import multiprocessing
import sqlite3
from concurrent.futures import ProcessPoolExecutor

from spool import prepare, submit


def synchronize(start):
    connect = sqlite3.connect
    waiting = True

    def on_statement(sql):
        nonlocal waiting
        writes = ("BEGIN IMMEDIATE", "BEGIN EXCLUSIVE", "INSERT", "UPDATE", "REPLACE")
        if waiting and sql.lstrip().upper().startswith(writes):
            waiting = False
            start.wait()

    def traced_connection(*args, **kwargs):
        connection = connect(*args, **kwargs)
        connection.set_trace_callback(on_statement)
        return connection

    sqlite3.connect = traced_connection


if __name__ == "__main__":
    prepare("jobs.db")
    context = multiprocessing.get_context("spawn")
    start = context.Barrier(2, timeout=5)
    with ProcessPoolExecutor(
        max_workers=2, mp_context=context, initializer=synchronize, initargs=(start,)
    ) as workers:
        replies = [workers.submit(submit, "jobs.db", "p", "10") for _ in range(2)]
        actual = [r.result(timeout=10) for r in replies]
    assert not start.broken, "workers did not reach the write boundary together"
    assert sorted(actual) == [False, True], actual
    assert submit("jobs.db", "p", "11") is True
    assert submit("jobs.db", "q", "10") is True
    with sqlite3.connect("jobs.db") as db:
        rows = db.execute(
            "SELECT provider, invoice FROM jobs ORDER BY provider, invoice"
        ).fetchall()
    assert rows == [("p", "10"), ("p", "11"), ("q", "10")], rows

# Invoice spool

The local SQLite file is shared by separate worker processes. A worker calls
`submit(path, provider, invoice)` once per incoming request.
It returns True if the invoice was queued and False if it's already queued.
Unexpected database errors are reported to the worker via exceptions.
Ops runs `prepare(path)` during setup and before starting workers on each
upgrade. Our existing queues have no duplicates after a manual cleanup.
The job id is printed on receipts and must remain stable.

Run tests with `python3 -m unittest`. No external services.

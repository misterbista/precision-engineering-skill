# Incidents and concurrency

1. Build a timeline from evidence: ownership, message IDs and state transitions.
2. Find the boundaries for repeated delivery, idempotency, ordering, races and timeouts.
3. Check that state changes are atomic, and how retries behave when a fault is injected.
4. Don't treat a lock as enough until its scope and process boundaries are proven.
5. Exercise the real storage or process boundary. Sequential calls and mocked writes don't show that something is safe from races. Prefer controlled interleavings to sleeps.

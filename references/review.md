# Code review

Make no edits unless asked. Read the requirements, the actual diff, the affected callers and the tests.

## What to look for

Use what applies, in this order. Don't produce a finding for every category.

1. Behaviour that differs from the request, or a missing negative or edge case.
2. Authorization, tenant isolation, secrets, injection and insecure defaults.
3. Data consistency: transactions, partial writes, retries, idempotency and data loss.
4. Races, cancellation, resource lifetimes and timeouts.
5. Compatibility with dependent callers, resolved dependency versions, APIs, schemas and messages.
6. Duplicate implementations, reuse forced across ownership boundaries, and extraction with no purpose.
7. Tests that check mocks and not observable behaviour, or that miss the failure.
8. Unrelated edits.

## Findings

`[P0|P1|P2|P3] path:line — issue; concrete trigger; consequence; minimal fix or missing proof`

- P0: immediate security or data-loss problem, or a critical flow that is always broken.
- P1: significant wrong behaviour in production, or a likely regression.
- P2: a bounded defect, or a maintainability hazard with demonstrated impact.
- P3: a concrete defect with low impact.

Trace each finding to an affected caller or reachable state. Keep unproven risks and style preferences apart from defects. If there are no findings, say what was checked and what wasn't.

Ask another agent for an independent review only when that is allowed and worth the cost. Verify its findings before acting on them. If you review your own work, say so.

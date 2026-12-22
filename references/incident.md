# Incidents and concurrency

For an incident, reconstruct the timeline from request IDs, ownership and state transitions. Locate the first divergence from the expected state. Keep reproduction and fault injection isolated from live systems.

For concurrent work, identify which operations compete, what makes two requests the same and which operations must remain independent. Trace the gap between checking state and changing it. Verify that the lock, transaction or constraint covers every worker that can act on that state.

Exercise the real storage or process boundary in a disposable environment. Use a barrier or a held transaction to force the conflicting operations to overlap. Check the result each caller sees and the final stored state. Include a distinct request that must still succeed.

When delivery can repeat, simulate a failure after the effect commits but before acknowledgement. Verify that retrying preserves the intended effect and that unrelated failures still surface.

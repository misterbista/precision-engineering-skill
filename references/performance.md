# Performance

1. Choose the metric that represents the problem. Capture a repeatable workload, and enough baseline runs to see how much they vary.
2. Measure where the time or resources go before choosing a fix. See whether a change to the algorithm, query, data layout or I/O solves it directly. If a cache fits, account for invalidation, consistency and memory limits.
3. Compare before and after under the same conditions, and check that behaviour is unchanged. Measure costs that may have moved, such as memory or the first uncached request.
4. Report the workload, environment, change and tradeoffs. A difference within normal variation is inconclusive. Don't extend a claim to production beyond what was measured.

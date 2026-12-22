# Weather board

Run tests with `node --test`. No dependencies or external services.
Each station sends a burst of updates after reconnecting. Our dashboard
process receives them via several channels. A channel's refresh request must
resolve to the display text for the selected station, date and units.
Station IDs are three uppercase letters. Day strings are ISO calendar dates.
The data source works in Celsius. Only pending reads may be shared.
Once a request settles the next refresh must read the source again.

The source returns a promise. Concurrent calls for the same station and day
must share one source request, including across separate refreshes. A
rejection should reach every waiting caller without an unhandled rejection.

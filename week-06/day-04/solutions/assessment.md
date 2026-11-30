# Assessment guidance
1. Retries can amplify outages or duplicate writes. Retry only explicitly transient failures and safe operations. Bound attempts, inject sleep for tests, and honor server Retry-After in production. A timeout bounds each individual request, not necessarily the entire retry sequence.
2. Retry HTTP 429 and 503 with bounded exponential delay; return other responses immediately.
3. Trace the example through reference.py.
4. Simulate failure with a local fixture and inspect the traceback.
5. Compare reliability, security and compatibility.

# Assessment guidance
1. An SDK wraps transport details behind a stable interface. Explicit timeouts prevent indefinite waits. Inject a transport so tests need no network. Treat status and payload validation separately.
2. Call an injected HTTP transport with a five-second timeout and return a successful payload.
3. Trace the example through reference.py.
4. Simulate failure with a local fixture and inspect the traceback.
5. Compare reliability, security and compatibility.

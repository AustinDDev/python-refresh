# Assessment guidance
1. Mocks replace dependencies, not the behavior under test. Assert meaningful interactions and outcomes. Inject dependencies to avoid real network calls. Excessive mocking can couple tests to implementation details.
2. Invoke an injected probe and return its boolean result.
3. Trace the example through reference.py.
4. Reproduce a failure with a minimal fixture and inspect the traceback.
5. Compare reliability, readability and maintainability.

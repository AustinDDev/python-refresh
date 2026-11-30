# Assessment guidance
1. Integration tests verify components cooperate. Inject external effects and assert that dry-run performs no writes. Test failure propagation and repeat execution. Use synthetic fixtures and avoid production credentials.
2. Invoke an injected writer only when dry_run is false; return whether publishing occurred.
3. Trace the example through reference.py.
4. Reproduce failure with a minimal synthetic fixture.
5. Compare maintainability, security and reliability.

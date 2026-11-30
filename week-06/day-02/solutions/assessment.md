# Assessment guidance
1. Bearer tokens grant access to whoever possesses them. Read secrets from environment variables or a secret manager in real applications; never log or commit them. Use only synthetic tokens in tests. HTTPS is essential for real transport.
2. Return bearer authorization headers; reject blank tokens.
3. Trace the example through reference.py.
4. Simulate failure with a local fixture and inspect the traceback.
5. Compare reliability, security and compatibility.

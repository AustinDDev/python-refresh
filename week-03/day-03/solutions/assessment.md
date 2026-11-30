# Assessment guidance
1. Logging levels distinguish routine events from problems. Parameterized logging defers formatting and makes messages consistent. Libraries should accept or obtain a logger rather than configure the root logger; avoid credentials and personal data.
2. Log an INFO result on success and WARNING on failure, without sensitive data.
3. Trace the example through reference.py.
4. Reproduce a failure using a minimal fixture and inspect the traceback.
5. Compare maintainability, side effects and error handling.

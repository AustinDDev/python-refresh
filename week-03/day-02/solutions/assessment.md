# Assessment guidance
1. Separate configuration from code. Define precedence explicitly: defaults, file, then overrides. Reject unknown or invalid settings rather than silently accepting typos. Never commit real credentials.
2. Load JSON settings, apply explicit overrides, validate positive integer timeout.
3. Trace the example through reference.py.
4. Reproduce a failure using a minimal fixture and inspect the traceback.
5. Compare maintainability, side effects and error handling.

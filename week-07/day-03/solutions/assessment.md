# Assessment guidance
1. Read tracebacks from the failing frame, reproduce with minimal input and inspect values with breakpoints. Catch specific conversion errors and preserve their cause using raise from. Avoid silently substituting defaults for invalid configuration.
2. Convert a value to a positive integer timeout or raise ValueError with a clear message.
3. Trace the example through reference.py.
4. Reproduce a failure with a minimal fixture and inspect the traceback.
5. Compare reliability, readability and maintainability.

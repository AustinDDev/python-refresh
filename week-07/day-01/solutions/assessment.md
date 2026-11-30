# Assessment guidance
1. Unit tests specify observable behavior. Test boundaries immediately below, at and above valid limits. Python bool subclasses int, so explicit type checks can matter. Parameterized pytest cases reduce repetition.
2. Accept integer ports from 1 through 65535, excluding booleans.
3. Trace the example through reference.py.
4. Reproduce a failure with a minimal fixture and inspect the traceback.
5. Compare reliability, readability and maintainability.

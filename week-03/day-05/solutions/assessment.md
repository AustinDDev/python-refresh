# Assessment guidance
1. Aggregation converts operational records into decision-ready metrics. Counter is concise for categorical counts; explicit loops are useful for additional validation. Sort keys for stable output and distinguish zero records from missing data.
2. Count records by status and return a deterministic dictionary.
3. Trace the example through reference.py.
4. Reproduce a failure using a minimal fixture and inspect the traceback.
5. Compare maintainability, side effects and error handling.

# Assessment guidance
1. Batch operations should isolate expected record-level errors. Do not catch every exception: programming defects should surface. Retain identifiers for retry and make side effects idempotent when possible.
2. Apply an injected operation to each asset and return successes and failures without stopping on ValueError.
3. Trace the example through reference.py.
4. Reproduce a failure using a minimal fixture and inspect the traceback.
5. Compare maintainability, side effects and error handling.

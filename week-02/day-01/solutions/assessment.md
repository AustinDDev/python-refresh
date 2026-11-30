# Assessment guidance
1. Classes combine state and behavior. A dataclass generates initialization and equality methods; use frozen=True when identity should not change. Normalize input before storing it; do not use mutable class attributes for per-instance state.
2. Represent an asset with an immutable identifier and normalized hostname.
3. Trace the example through reference.py.
4. Reproduce an invalid input and inspect its traceback or return value.
5. Compare clarity, coupling and error handling; justify your choice.

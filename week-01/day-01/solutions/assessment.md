# Assessment guidance
1. CPU utilization is a percentage, not a string. Convert at the input boundary; float accepts numeric strings but also NaN, so check finiteness before comparing. Booleans are integers in Python, which can surprise validation.
2. `cpu_percent(value)`: Convert a CPU reading to a percentage and reject out-of-range values.
3. The contract is verified by `cpu_percent('42.5') == 42.5`. Trace the input through `reference.py`.
4. Use the edge case `cpu_percent(101) is None` and inspect the return value with a breakpoint.
5. A valid alternative preserves the same contract; compare readability, dependencies, and failure handling. Answers may vary.

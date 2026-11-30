# Assessment guidance
1. Use explicit thresholds and ordered branches: a critical reading must be checked before a warning. A loop can aggregate many readings without duplicating logic. Empty input needs an explicit policy.
2. Classify readings as critical at 90, warning at 75, otherwise healthy.
3. Trace classify([74,75,90]) == ['healthy','warning','critical'] through reference.py.
4. Inspect classify([]) == [] with a breakpoint.
5. Compare readability, dependencies and failure handling. Answers may vary.

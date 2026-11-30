# Assessment guidance
1. Compose small functions behind stable interfaces. Changing a return shape can break callers even when internal tests pass. Document empty-input behavior and preserve compatibility; introduce new interfaces for incompatible changes. Keep presentation outside the library.
2. Return count and average of readings, with None average for empty input.
3. Trace the example through reference.py.
4. Reproduce the smallest failing input and inspect the traceback.
5. Compare readability, compatibility and dependencies.

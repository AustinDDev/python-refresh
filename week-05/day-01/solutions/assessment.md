# Assessment guidance
1. A module is an importable Python file. Keep reusable transformations free of I/O so callers can test them independently. Imports execute top-level statements; put demonstrations behind an if __name__ == '__main__' guard.
2. Normalize a nonempty hostname; reject blank values.
3. Trace the example through reference.py.
4. Reproduce the smallest failing input and inspect the traceback.
5. Compare readability, compatibility and dependencies.

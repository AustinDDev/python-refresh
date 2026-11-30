# Assessment guidance
1. CSV fields are strings. DictReader uses headers as keys and handles quoted commas correctly; splitting lines manually does not. Check headers and missing values before importing. StringIO provides an in-memory file for deterministic tests.
2. Read CSV text into dictionaries with id and hostname columns.
3. Trace the example through reference.py.
4. Reproduce an invalid input and inspect its traceback or return value.
5. Compare clarity, coupling and error handling; justify your choice.

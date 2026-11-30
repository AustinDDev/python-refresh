# Assessment guidance
1. Path objects avoid platform-specific separator assumptions. Specify UTF-8 explicitly and use context managers or Path.write_text to close handles. Writing directly can leave a partial file on failure; production systems often write a temporary file then replace the target.
2. Write an inventory as UTF-8 JSON using pathlib.
3. Trace the example through reference.py.
4. Reproduce an invalid input and inspect its traceback or return value.
5. Compare clarity, coupling and error handling; justify your choice.

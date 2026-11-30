# Assessment guidance
1. JSON is a wire format, not a Python object. json.loads decodes text; json.load reads a stream. Validate the root and each record before using it. Invalid syntax raises JSONDecodeError, a subclass of ValueError.
2. Decode a JSON array of asset dictionaries; reject other root types.
3. Trace the example through reference.py.
4. Reproduce an invalid input and inspect its traceback or return value.
5. Compare clarity, coupling and error handling; justify your choice.

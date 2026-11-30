# Assessment guidance
1. HTTP separates transport status from payload. A successful status does not guarantee a valid schema. Injecting a transport allows tests to simulate errors without credentials or network access. Real clients also need timeouts, covered in Week 6.
2. Call an injected transport for /assets; return records on status 200 and raise on other statuses.
3. Trace the example through reference.py.
4. Reproduce an invalid input and inspect its traceback or return value.
5. Compare clarity, coupling and error handling; justify your choice.

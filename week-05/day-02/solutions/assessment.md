# Assessment guidance
1. Packages organize related modules. __init__.py can expose a stable public interface, while implementation modules remain internal. __all__ documents intended wildcard exports but is not an access-control mechanism. Avoid circular imports by keeping dependency direction consistent.
2. Return sorted public names, excluding names starting with an underscore.
3. Trace the example through reference.py.
4. Reproduce the smallest failing input and inspect the traceback.
5. Compare readability, compatibility and dependencies.

# Assessment guidance
1. pyproject.toml declares build backend, project metadata and dependencies. Runtime dependencies differ from optional development tools. Python 3.11 includes tomllib for reading TOML. Avoid adding dependencies for simple standard-library tasks; use a virtual environment to isolate installations.
2. Parse TOML project dependencies and return them as a list.
3. Trace the example through reference.py.
4. Reproduce the smallest failing input and inspect the traceback.
5. Compare readability, compatibility and dependencies.

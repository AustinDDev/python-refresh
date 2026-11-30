# Assessment guidance
1. Build wheels and source distributions from pyproject.toml. Semantic versioning communicates compatibility: major for breaking changes, minor for compatible features and patch for fixes. CI should install dependencies in a clean environment and run tests before release. This exercise handles simple numeric versions only.
2. Validate a three-component numeric version and return a v-prefixed tag.
3. Trace the example through reference.py.
4. Reproduce a failure with a minimal fixture and inspect the traceback.
5. Compare reliability, readability and maintainability.

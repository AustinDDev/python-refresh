# Professional Release Pipeline

Improve the Week 6 SDK with parameterized tests, mock transport tests, typed interfaces and clear errors. Run Ruff and mypy on completed SDK modules. Build a wheel and source distribution with python -m build, then check them with python -m twine check dist/*. Install the wheel in a fresh environment and run a smoke test. Create a CI workflow with read-only repository permissions; do not publish to PyPI. Rubric: tests 3, code quality 2, packaging 2, CI 2, documentation 1. Target 8/10.

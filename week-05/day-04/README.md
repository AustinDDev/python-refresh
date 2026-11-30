# Week 5, Day 4: Dependency management and pyproject.toml

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Explain dependency management and pyproject.toml, implement a reusable public interface and verify compatibility with callers.

## Technical explanation
pyproject.toml declares build backend, project metadata and dependencies. Runtime dependencies differ from optional development tools. Python 3.11 includes tomllib for reading TOML. Avoid adding dependencies for simple standard-library tasks; use a virtual environment to isolate installations.

Professional context: a library serves other developers rather than directly controlling a user interface. Parse TOML project dependencies and return them as a list. Keep imports predictable and avoid hidden network or filesystem side effects.

## Example contract
```python
from starter import read_dependencies
assert read_dependencies('[project]\ndependencies=["httpx>=0.27"]') == ['httpx>=0.27']
```
Trace the example and identify the public contract. This assertion specifies behavior without revealing implementation.

## Guided exercise
1. Document accepted inputs, output type and failure behavior before coding.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-05/day-04 -q`.
3. Implement the starter: Parse TOML project dependencies and return them as a list.
4. Add a docstring and type hints where appropriate; inspect failures with a breakpoint.
5. Run tests again and import the module from a separate script.

## Independent exercise
Design a negative or boundary test. Write a second caller that uses your interface without relying on internal implementation details. Compare two implementation approaches and explain which better preserves compatibility.

## Practical assignment
Integrate the capability into the Reusable Python Utility Library. Document its public interface and demonstrate its use from a separate synthetic IT script.

## Common mistakes and debugging
pyproject.toml declares build backend, project metadata and dependencies. Runtime dependencies differ from optional development tools. Python 3.11 includes tomllib for reading TOML. Avoid adding dependencies for simple standard-library tasks; use a virtual environment to isolate installations. Inspect import paths and tracebacks. Avoid naming local modules after standard-library packages. Do not change public return types merely to satisfy one caller.

## Knowledge assessment
1. Why is dependency management and pyproject.toml important for library development?
2. Describe the public contract.
3. Explain the worked example result.
4. Identify a compatibility or input failure and a debugging technique.
5. Compare an alternative design and its tradeoffs.

## Completion criteria
- [ ] Implement independently and document the interface.
- [ ] Pass tests and add an edge-case test.
- [ ] Demonstrate use from a separate caller.
- [ ] Answer all five questions before opening solutions.

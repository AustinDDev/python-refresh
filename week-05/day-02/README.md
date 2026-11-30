# Week 5, Day 2: Packages and public interfaces

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Explain packages and public interfaces, implement a reusable public interface and verify compatibility with callers.

## Technical explanation
Packages organize related modules. __init__.py can expose a stable public interface, while implementation modules remain internal. __all__ documents intended wildcard exports but is not an access-control mechanism. Avoid circular imports by keeping dependency direction consistent.

Professional context: a library serves other developers rather than directly controlling a user interface. Return sorted public names, excluding names starting with an underscore. Keep imports predictable and avoid hidden network or filesystem side effects.

## Example contract
```python
from starter import public_names
assert public_names(['parse','_helper','format']) == ['format','parse']
```
Trace the example and identify the public contract. This assertion specifies behavior without revealing implementation.

## Guided exercise
1. Document accepted inputs, output type and failure behavior before coding.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-05/day-02 -q`.
3. Implement the starter: Return sorted public names, excluding names starting with an underscore.
4. Add a docstring and type hints where appropriate; inspect failures with a breakpoint.
5. Run tests again and import the module from a separate script.

## Independent exercise
Design a negative or boundary test. Write a second caller that uses your interface without relying on internal implementation details. Compare two implementation approaches and explain which better preserves compatibility.

## Practical assignment
Integrate the capability into the Reusable Python Utility Library. Document its public interface and demonstrate its use from a separate synthetic IT script.

## Common mistakes and debugging
Packages organize related modules. __init__.py can expose a stable public interface, while implementation modules remain internal. __all__ documents intended wildcard exports but is not an access-control mechanism. Avoid circular imports by keeping dependency direction consistent. Inspect import paths and tracebacks. Avoid naming local modules after standard-library packages. Do not change public return types merely to satisfy one caller.

## Knowledge assessment
1. Why is packages and public interfaces important for library development?
2. Describe the public contract.
3. Explain the worked example result.
4. Identify a compatibility or input failure and a debugging technique.
5. Compare an alternative design and its tradeoffs.

## Completion criteria
- [ ] Implement independently and document the interface.
- [ ] Pass tests and add an edge-case test.
- [ ] Demonstrate use from a separate caller.
- [ ] Answer all five questions before opening solutions.

# Week 5, Day 1: Modules and pure functions

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Explain modules and pure functions, implement a reusable public interface and verify compatibility with callers.

## Technical explanation
A module is an importable Python file. Keep reusable transformations free of I/O so callers can test them independently. Imports execute top-level statements; put demonstrations behind an if __name__ == '__main__' guard.

Professional context: a library serves other developers rather than directly controlling a user interface. Normalize a nonempty hostname; reject blank values. Keep imports predictable and avoid hidden network or filesystem side effects.

## Example contract
```python
from starter import normalize_hostname
assert normalize_hostname(' PC-01 ') == 'pc-01'
```
Trace the example and identify the public contract. This assertion specifies behavior without revealing implementation.

## Guided exercise
1. Document accepted inputs, output type and failure behavior before coding.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-05/day-01 -q`.
3. Implement the starter: Normalize a nonempty hostname; reject blank values.
4. Add a docstring and type hints where appropriate; inspect failures with a breakpoint.
5. Run tests again and import the module from a separate script.

## Independent exercise
Design a negative or boundary test. Write a second caller that uses your interface without relying on internal implementation details. Compare two implementation approaches and explain which better preserves compatibility.

## Practical assignment
Integrate the capability into the Reusable Python Utility Library. Document its public interface and demonstrate its use from a separate synthetic IT script.

## Common mistakes and debugging
A module is an importable Python file. Keep reusable transformations free of I/O so callers can test them independently. Imports execute top-level statements; put demonstrations behind an if __name__ == '__main__' guard. Inspect import paths and tracebacks. Avoid naming local modules after standard-library packages. Do not change public return types merely to satisfy one caller.

## Knowledge assessment
1. Why is modules and pure functions important for library development?
2. Describe the public contract.
3. Explain the worked example result.
4. Identify a compatibility or input failure and a debugging technique.
5. Compare an alternative design and its tradeoffs.

## Completion criteria
- [ ] Implement independently and document the interface.
- [ ] Pass tests and add an edge-case test.
- [ ] Demonstrate use from a separate caller.
- [ ] Answer all five questions before opening solutions.

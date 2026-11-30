# Week 5, Day 5: Library composition and compatibility

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Explain library composition and compatibility, implement a reusable public interface and verify compatibility with callers.

## Technical explanation
Compose small functions behind stable interfaces. Changing a return shape can break callers even when internal tests pass. Document empty-input behavior and preserve compatibility; introduce new interfaces for incompatible changes. Keep presentation outside the library.

Professional context: a library serves other developers rather than directly controlling a user interface. Return count and average of readings, with None average for empty input. Keep imports predictable and avoid hidden network or filesystem side effects.

## Example contract
```python
from starter import health_summary
assert health_summary([10,30]) == {'count':2,'average':20}
```
Trace the example and identify the public contract. This assertion specifies behavior without revealing implementation.

## Guided exercise
1. Document accepted inputs, output type and failure behavior before coding.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-05/day-05 -q`.
3. Implement the starter: Return count and average of readings, with None average for empty input.
4. Add a docstring and type hints where appropriate; inspect failures with a breakpoint.
5. Run tests again and import the module from a separate script.

## Independent exercise
Design a negative or boundary test. Write a second caller that uses your interface without relying on internal implementation details. Compare two implementation approaches and explain which better preserves compatibility.

## Practical assignment
Integrate the capability into the Reusable Python Utility Library. Document its public interface and demonstrate its use from a separate synthetic IT script.

## Common mistakes and debugging
Compose small functions behind stable interfaces. Changing a return shape can break callers even when internal tests pass. Document empty-input behavior and preserve compatibility; introduce new interfaces for incompatible changes. Keep presentation outside the library. Inspect import paths and tracebacks. Avoid naming local modules after standard-library packages. Do not change public return types merely to satisfy one caller.

## Knowledge assessment
1. Why is library composition and compatibility important for library development?
2. Describe the public contract.
3. Explain the worked example result.
4. Identify a compatibility or input failure and a debugging technique.
5. Compare an alternative design and its tradeoffs.

## Completion criteria
- [ ] Implement independently and document the interface.
- [ ] Pass tests and add an edge-case test.
- [ ] Demonstrate use from a separate caller.
- [ ] Answer all five questions before opening solutions.

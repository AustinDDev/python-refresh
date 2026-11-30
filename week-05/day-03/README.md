# Week 5, Day 3: Documentation and typed contracts

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Explain documentation and typed contracts, implement a reusable public interface and verify compatibility with callers.

## Technical explanation
A public API is a contract: specify accepted values, return type, exceptions and examples. Type hints help static tools but do not validate input. Docstrings should describe behavior rather than repeat the function name.

Professional context: a library serves other developers rather than directly controlling a user interface. Return an asset label in the form ID: hostname. Keep imports predictable and avoid hidden network or filesystem side effects.

## Example contract
```python
from starter import format_asset
assert format_asset('A1','pc1') == 'A1: pc1'
```
Trace the example and identify the public contract. This assertion specifies behavior without revealing implementation.

## Guided exercise
1. Document accepted inputs, output type and failure behavior before coding.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-05/day-03 -q`.
3. Implement the starter: Return an asset label in the form ID: hostname.
4. Add a docstring and type hints where appropriate; inspect failures with a breakpoint.
5. Run tests again and import the module from a separate script.

## Independent exercise
Design a negative or boundary test. Write a second caller that uses your interface without relying on internal implementation details. Compare two implementation approaches and explain which better preserves compatibility.

## Practical assignment
Integrate the capability into the Reusable Python Utility Library. Document its public interface and demonstrate its use from a separate synthetic IT script.

## Common mistakes and debugging
A public API is a contract: specify accepted values, return type, exceptions and examples. Type hints help static tools but do not validate input. Docstrings should describe behavior rather than repeat the function name. Inspect import paths and tracebacks. Avoid naming local modules after standard-library packages. Do not change public return types merely to satisfy one caller.

## Knowledge assessment
1. Why is documentation and typed contracts important for library development?
2. Describe the public contract.
3. Explain the worked example result.
4. Identify a compatibility or input failure and a debugging technique.
5. Compare an alternative design and its tradeoffs.

## Completion criteria
- [ ] Implement independently and document the interface.
- [ ] Pass tests and add an edge-case test.
- [ ] Demonstrate use from a separate caller.
- [ ] Answer all five questions before opening solutions.

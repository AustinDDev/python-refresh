# Week 7, Day 4: Code quality and static analysis

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Explain code quality and static analysis, implement a reliable component and demonstrate professional quality practices.

## Technical explanation
Linting catches common defects and inconsistent style; type checking finds incompatible interfaces before execution. Neither replaces tests. Prefer readable names and small functions. Use Ruff and mypy on completed modules, not intentionally unfinished exercises.

Professional context: maintainable software must be understandable by other developers and verifiable in a clean environment. Return sorted hostnames of active records using a typed interface. Use synthetic inputs and local tests only.

## Example contract
```python
from starter import active_hosts
assert active_hosts([{'hostname':'b','active':True},{'hostname':'a','active':False}]) == ['b']
```
Trace the example before implementing the function.

## Guided exercise
1. Document input, output and failure behavior.
2. Set `$env:ACADEMY_STUDENT='1'` in PowerShell and run `python -m pytest week-07/day-04 -q`.
3. Implement the contract: Return sorted hostnames of active records using a typed interface.
4. Add an edge-case test and inspect failures with a breakpoint.
5. Run `python -m ruff check week-07/day-04/starter.py` and review findings; rerun tests.

## Independent exercise
Add a negative test or a mock interaction test as appropriate. Review your code as if approving a pull request. Explain one design tradeoff and document how to reproduce the result in a clean environment.

## Practical assignment
Apply this technique to the Week 6 SDK and the Professional Release Pipeline project. Record evidence of the checks performed.

## Common mistakes and debugging
Linting catches common defects and inconsistent style; type checking finds incompatible interfaces before execution. Neither replaces tests. Prefer readable names and small functions. Use Ruff and mypy on completed modules, not intentionally unfinished exercises. Start with the smallest failing input. Do not weaken tests merely to make them pass.

## Knowledge assessment
1. Why does code quality and static analysis matter in professional development?
2. Describe the public contract.
3. Explain the example result.
4. Identify a failure and how to reproduce it.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Implement independently.
- [ ] Pass supplied tests and add a meaningful test.
- [ ] Review code quality and document evidence.
- [ ] Answer all five questions before opening solutions.

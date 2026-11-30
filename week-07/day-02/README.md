# Week 7, Day 2: Mocking and dependency injection

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Explain mocking and dependency injection, implement a reliable component and demonstrate professional quality practices.

## Technical explanation
Mocks replace dependencies, not the behavior under test. Assert meaningful interactions and outcomes. Inject dependencies to avoid real network calls. Excessive mocking can couple tests to implementation details.

Professional context: maintainable software must be understandable by other developers and verifiable in a clean environment. Invoke an injected probe and return its boolean result. Use synthetic inputs and local tests only.

## Example contract
```python
from starter import check_service
assert check_service(lambda h:h=='pc1','pc1') is True
```
Trace the example before implementing the function.

## Guided exercise
1. Document input, output and failure behavior.
2. Set `$env:ACADEMY_STUDENT='1'` in PowerShell and run `python -m pytest week-07/day-02 -q`.
3. Implement the contract: Invoke an injected probe and return its boolean result.
4. Add an edge-case test and inspect failures with a breakpoint.
5. Run `python -m ruff check week-07/day-02/starter.py` and review findings; rerun tests.

## Independent exercise
Add a negative test or a mock interaction test as appropriate. Review your code as if approving a pull request. Explain one design tradeoff and document how to reproduce the result in a clean environment.

## Practical assignment
Apply this technique to the Week 6 SDK and the Professional Release Pipeline project. Record evidence of the checks performed.

## Common mistakes and debugging
Mocks replace dependencies, not the behavior under test. Assert meaningful interactions and outcomes. Inject dependencies to avoid real network calls. Excessive mocking can couple tests to implementation details. Start with the smallest failing input. Do not weaken tests merely to make them pass.

## Knowledge assessment
1. Why does mocking and dependency injection matter in professional development?
2. Describe the public contract.
3. Explain the example result.
4. Identify a failure and how to reproduce it.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Implement independently.
- [ ] Pass supplied tests and add a meaningful test.
- [ ] Review code quality and document evidence.
- [ ] Answer all five questions before opening solutions.

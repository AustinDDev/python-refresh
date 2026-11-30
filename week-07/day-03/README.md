# Week 7, Day 3: Debugging and exception design

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Explain debugging and exception design, implement a reliable component and demonstrate professional quality practices.

## Technical explanation
Read tracebacks from the failing frame, reproduce with minimal input and inspect values with breakpoints. Catch specific conversion errors and preserve their cause using raise from. Avoid silently substituting defaults for invalid configuration.

Professional context: maintainable software must be understandable by other developers and verifiable in a clean environment. Convert a value to a positive integer timeout or raise ValueError with a clear message. Use synthetic inputs and local tests only.

## Example contract
```python
from starter import parse_timeout
assert parse_timeout('10') == 10
```
Trace the example before implementing the function.

## Guided exercise
1. Document input, output and failure behavior.
2. Set `$env:ACADEMY_STUDENT='1'` in PowerShell and run `python -m pytest week-07/day-03 -q`.
3. Implement the contract: Convert a value to a positive integer timeout or raise ValueError with a clear message.
4. Add an edge-case test and inspect failures with a breakpoint.
5. Run `python -m ruff check week-07/day-03/starter.py` and review findings; rerun tests.

## Independent exercise
Add a negative test or a mock interaction test as appropriate. Review your code as if approving a pull request. Explain one design tradeoff and document how to reproduce the result in a clean environment.

## Practical assignment
Apply this technique to the Week 6 SDK and the Professional Release Pipeline project. Record evidence of the checks performed.

## Common mistakes and debugging
Read tracebacks from the failing frame, reproduce with minimal input and inspect values with breakpoints. Catch specific conversion errors and preserve their cause using raise from. Avoid silently substituting defaults for invalid configuration. Start with the smallest failing input. Do not weaken tests merely to make them pass.

## Knowledge assessment
1. Why does debugging and exception design matter in professional development?
2. Describe the public contract.
3. Explain the example result.
4. Identify a failure and how to reproduce it.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Implement independently.
- [ ] Pass supplied tests and add a meaningful test.
- [ ] Review code quality and document evidence.
- [ ] Answer all five questions before opening solutions.

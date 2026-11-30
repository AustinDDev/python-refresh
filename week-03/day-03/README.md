# Week 3, Day 3: Logging and observability

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Explain logging and observability, implement a testable automation component, and diagnose failures without production access.

## Technical explanation
Logging levels distinguish routine events from problems. Parameterized logging defers formatting and makes messages consistent. Libraries should accept or obtain a logger rather than configure the root logger; avoid credentials and personal data.

Enterprise context: an unattended script must communicate its inputs, outcomes and failures clearly. Log an INFO result on success and WARNING on failure, without sensitive data. Use synthetic inputs and separate business logic from external effects.

## Example contract
```python
from starter import record_result
from unittest.mock import Mock
logger = Mock()
assert record_result(logger,'A1',True) is None
```
Trace the input and expected result. This assertion specifies behavior without revealing implementation.

## Guided exercise
1. Read the starter signature and document inputs, outputs and failure behavior.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-03/day-03 -q`. Initial failure is expected.
3. Implement the contract: Log an INFO result on success and WARNING on failure, without sensitive data.
4. Inspect intermediate values with a breakpoint; rerun tests.
5. Remove debug prints and document any assumptions.

## Independent exercise
Add a negative test and an edge-case test. Compare your approach with an alternative standard-library design. Explain how the component behaves when run twice.

## Practical assignment
Integrate this component into the Automated IT Reporting Engine. Demonstrate a successful run and a failure using synthetic data. Document the expected exit behavior and verify no production systems are contacted.

## Common mistakes and debugging
Logging levels distinguish routine events from problems. Parameterized logging defers formatting and makes messages consistent. Libraries should accept or obtain a logger rather than configure the root logger; avoid credentials and personal data. Reproduce failures with the smallest input. Inspect the traceback and avoid suppressing unexpected errors.

## Knowledge assessment
1. Why does logging and observability matter for unattended IT automation?
2. Describe the component contract.
3. Explain the example result.
4. Describe one failure and a debugging technique.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Starter implemented independently.
- [ ] Supplied tests and new edge-case tests pass.
- [ ] Synthetic demonstration completed.
- [ ] All five questions answered before reading solutions.
